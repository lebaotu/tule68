# -*- coding: utf-8 -*-
"""
Đợt 10b: 28 bài gốc mới cho ngân hàng Tin học trẻ Bảng A (Python)
Gồm 4 chuyên đề (7 bài/chuyên đề):
- day-so: DS053..DS059
- chu-ky: CK053..CK059
- thoi-gian: TG053..TG059
- dem-to-hop: DT053..DT059
"""

PROBLEMS = [
    # =========================================================================
    # NHÓM 1: DÃY SỐ (DS053 .. DS059)
    # =========================================================================
    # 1. DS053
    {
        "id": "DS053",
        "title": "Tổng các số có chữ số tận cùng là 3 hoặc 7",
        "filename": "TONGDUOI37.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật đẹp trời, lớp 4B Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê "
            "tham gia buổi sinh hoạt câu lạc bộ Toán vui trong thư viện xanh. Cô giáo trải "
            "trên mặt bàn dài những tấm thẻ đánh số liên tiếp từ 1 đến N để các tổ thi nhau "
            "tìm quy luật chữ số. Nhiệm vụ của bạn Gia Huy là gom toàn bộ những tấm thẻ có "
            "chữ số hàng đơn vị bằng 3 hoặc bằng 7 rồi cộng giá trị ghi trên chúng lại. Vì "
            "số lượng thẻ có thể lên rất nhiều, Gia Huy muốn tính thật nhanh kết quả tổng "
            "để báo cáo trước khi hết giờ."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính tổng tất cả các số nguyên dương không vượt quá "
            "N mà có chữ số hàng đơn vị là 3 hoặc 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng các số thỏa mãn yêu cầu.",
        "constraints": "3 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Từ 1 đến 15, các số có hàng đơn vị là 3 hoặc 7 gồm 3, 7 và 13. "
                    "Cộng ba giá trị đó lại ta thu được 3 + 7 + 13 = 23."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Trong đoạn từ 1 đến 20 có bốn số phù hợp là 3, 7, 13 và 17. "
                    "Tính tổng bốn số này ta nhận được 3 + 7 + 13 + 17 = 40."
                ),
            },
        ],
        "steps": [
            "Tách các số cần cộng thành hai cấp số cộng có công sai bằng 10: dãy đuôi 3 (3, 13, 23, ...) và dãy đuôi 7 (7, 17, 27, ...).",
            "Với dãy đuôi 3 (luôn có ít nhất 1 số vì N >= 3), số phần tử là c3 = (N - 3) // 10 + 1 và số cuối là 3 + 10 * (c3 - 1).",
            "Với dãy đuôi 7, nếu N >= 7 thì số phần tử là c7 = (N - 7) // 10 + 1 và số cuối là 7 + 10 * (c7 - 1); ngược lại tổng nhánh này bằng 0.",
            "Áp dụng công thức tổng cấp số cộng so_luong * (dau + cuoi) // 2 cho từng nhánh rồi cộng hai kết quả lại.",
        ],
        "solution": (
            "# Tách riêng dãy số có hàng đơn vị là 3 và hàng đơn vị là 7 rồi tính tổng cấp số cộng\n"
            "n = int(input())\n"
            "dem3 = (n - 3) // 10 + 1\n"
            "cuoi3 = 3 + 10 * (dem3 - 1)\n"
            "tong3 = dem3 * (3 + cuoi3) // 2\n"
            "if n >= 7:\n"
            "    dem7 = (n - 7) // 10 + 1\n"
            "    cuoi7 = 7 + 10 * (dem7 - 1)\n"
            "    tong7 = dem7 * (7 + cuoi7) // 2\n"
            "else:\n"
            "    tong7 = 0\n"
            "print(tong3 + tong7)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("6", 1),
            ("15", 1),
            ("1000", 1),
            ("1003", 2),
            ("2025", 2),
            ("50000", 2),
            ("123456", 2),
            ("999997", 2),
            ("1000000", 2),
        ],
    },
    # 2. DS054
    {
        "id": "DS054",
        "title": "Tổng các số chẵn và tổng các số lẻ đến N",
        "filename": "TONGCHANLE_N.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ tư, các bạn nhỏ Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "cùng nhau xếp sách giáo khoa quyên góp thành hai hàng riêng biệt trên sân cỏ. "
            "Mỗi thùng sách được dán số thứ tự tăng dần từ 1 đến N; những thùng mang số chẵn "
            "được xếp về dãy bên trái còn những thùng mang số lẻ đặt gọn sang dãy bên phải. "
            "Bạn Bảo Trâm phụ trách thống kê cần tính riêng tổng tất cả các số hiệu ở dãy "
            "chẵn và tổng tất cả các số hiệu ở dãy lẻ để ghi vào bảng tổng kết của đội."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính hai giá trị: tổng các số nguyên dương chẵn từ "
            "1 đến N và tổng các số nguyên dương lẻ từ 1 đến N."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách: tổng các số chẵn rồi đến tổng các số lẻ.",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Từ 1 đến 6, các số chẵn là 2, 4, 6 có tổng bằng 12. "
                    "Các số lẻ gồm 1, 3, 5 có tổng bằng 9 nên hai giá trị tương ứng là 12 và 9."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Trong đoạn từ 1 đến 7, dãy số chẵn là 2, 4, 6 với tổng bằng 12. "
                    "Dãy số lẻ gồm 1, 3, 5, 7 có tổng bằng 16 nên hai số cần tìm là 12 và 16."
                ),
            },
        ],
        "steps": [
            "Đếm số lượng số chẵn từ 1 đến N bằng phép chia nguyên so_chan = N // 2.",
            "Tính tổng các số chẵn bằng công thức so_chan * (so_chan + 1).",
            "Đếm số lượng số lẻ từ 1 đến N bằng công thức so_le = (N + 1) // 2.",
            "Tính tổng các số lẻ bằng so_le * so_le rồi in cả hai giá trị trên cùng một dòng.",
        ],
        "solution": (
            "# Tính trực tiếp tổng dãy chẵn và tổng dãy lẻ từ 1 đến N bằng công thức\n"
            "n = int(input())\n"
            "so_chan = n // 2\n"
            "so_le = (n + 1) // 2\n"
            "tong_chan = so_chan * (so_chan + 1)\n"
            "tong_le = so_le * so_le\n"
            "print(tong_chan, tong_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2", 1),
            ("6", 1),
            ("7", 1),
            ("1000", 1),
            ("1001", 2),
            ("5432", 2),
            ("25000", 2),
            ("67891", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },
    # 3. DS055
    {
        "id": "DS055",
        "title": "Kiểm tra số ngũ giác",
        "filename": "SONGUGIAC.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong giờ mỹ thuật ứng dụng ở Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, "
            "các bạn lớp 5C dùng hạt cườm nhiều màu để xếp các hình ngũ giác lồng nhau ngày "
            "càng mở rộng. Hình cỡ 1 chỉ cần 1 hạt, hình cỡ 2 cần 5 hạt, hình cỡ 3 cần 12 hạt "
            "và hình cỡ k cần đúng k * (3 * k - 1) / 2 hạt cườm. Bạn Minh Quân mang đến hộp "
            "có đúng N hạt cườm và muốn kiểm tra xem có thể xếp vừa khít trọn vẹn một hình "
            "ngũ giác lồng nhau nào đó mà không thừa hạt nào hay không."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy kiểm tra xem có tồn tại số nguyên dương k sao cho "
            "N = k * (3 * k - 1) // 2 hay không."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra YES nếu N là số ngũ giác, ngược lại in ra NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Thử lần lượt các số ngũ giác đầu tiên ta có k = 1 được 1, k = 2 được 5 và k = 3 được 3 * (9 - 1) // 2 = 12. "
                    "Vì khớp đúng với 12 nên câu trả lời là YES."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Với k = 3 ta có số ngũ giác bằng 12, còn với k = 4 số ngũ giác kế tiếp đã tăng lên 22. "
                    "Số 15 nằm giữa hai giá trị này nên không phải số ngũ giác và kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Khởi tạo biến k = 1 và tính dần giá trị số ngũ giác p = k * (3 * k - 1) // 2.",
            "Lặp tăng k lên 1 trong khi p vẫn còn nhỏ hơn N.",
            "Khi vòng lặp dừng, kiểm tra xem p có bằng đúng N hay không để in YES hoặc NO.",
        ],
        "solution": (
            "# Sinh dần các số ngũ giác p = k*(3*k - 1)//2 cho tới khi đạt hoặc vượt N\n"
            "n = int(input())\n"
            "k = 1\n"
            "p = 1\n"
            "while p < n:\n"
            "    k += 1\n"
            "    p = k * (3 * k - 1) // 2\n"
            "if p == n:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("12", 1),
            ("15", 1),
            ("925", 1),
            ("1001", 2),
            ("1480", 2),
            ("50000", 2),
            ("374625", 2),
            ("999382", 2),
            ("1000000", 2),
        ],
    },
    # 4. DS056
    {
        "id": "DS056",
        "title": "Số hạng thứ N của dãy nhân đôi cộng chỉ số",
        "filename": "DAYCONGBP.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ lập trình nhí ở phường Hòa Xuân, bạn Khánh Linh thiết kế một trò "
            "chơi tính điểm theo từng màn thử thách rất thú vị. Ở màn đầu tiên, người chơi "
            "nhận ngay 1 điểm thưởng khởi động; từ màn thứ k trở đi, số điểm mới bằng hai lần "
            "số điểm màn liền trước cộng thêm đúng số thứ tự k của màn đó. Vì điểm số tăng "
            "rất nhanh qua hàng chục nghìn màn chơi, ban tổ chức quy ước chỉ lấy phần dư khi "
            "chia cho 1000000007 để hiển thị gọn gàng trên bảng điện tử."
        ),
        "requirement": (
            "Xét dãy số a_1 = 1 và a_k = 2 * a_{k-1} + k với mọi k >= 2. Cho số nguyên dương N, "
            "hãy tính phần dư của a_N khi chia cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là giá trị a_N chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 30.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Ta lần lượt tính a_1 = 1, a_2 = 2 * 1 + 2 = 4, a_3 = 2 * 4 + 3 = 11 và a_4 = 2 * 11 + 4 = 26. "
                    "Chia 26 cho 1000000007 vẫn giữ nguyên số dư là 26."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Từ giá trị a_4 = 26 đã tìm được, số hạng thứ 5 bằng 2 * 26 + 5 = 57. "
                    "Do 57 nhỏ hơn 1000000007 nên số dư nhận được chính là 57."
                ),
            },
        ],
        "steps": [
            "Đặt hằng số mod = 1000000007 và khởi tạo giá trị hiện tại a = 1 ứng với số hạng đầu tiên.",
            "Dùng vòng lặp cho k chạy từ 2 đến N, ở mỗi bước cập nhật a = (2 * a + k) % mod.",
            "Nhờ lấy dư ở từng bước lặp nên giá trị biến a luôn gọn nhỏ và không bị chậm.",
            "Sau khi kết thúc vòng lặp, in ra giá trị a.",
        ],
        "solution": (
            "# Tính lần lượt từng số hạng theo công thức truy hồi và chia dư 10^9 + 7 mỗi bước\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "a = 1\n"
            "for k in range(2, n + 1):\n"
            "    a = (2 * a + k) % mod\n"
            "print(a)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("4", 1),
            ("10", 1),
            ("30", 1),
            ("31", 2),
            ("100", 2),
            ("1000", 2),
            ("12345", 2),
            ("50000", 2),
            ("100000", 2),
        ],
    },
    # 5. DS057
    {
        "id": "DS057",
        "title": "K bội số dương đầu tiên không nhỏ hơn L",
        "filename": "KBOIDAUTIEN.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Cuối tuần này, đội thiếu nhi Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê "
            "cùng nhau đánh dấu mốc khoảng cách dọc tuyến đường đi bộ ven biển Nguyễn Tất Thành. "
            "Các cột đèn đặt cách đều nhau D mét tính từ vạch xuất phát nên vị trí cột đèn luôn "
            "là bội dương của D. Nhóm bạn bắt đầu khảo sát từ mốc L mét và muốn chọn đúng K cột "
            "đèn đầu tiên nằm ở vị trí không nhỏ hơn L để lắp bảng tuyên truyền bảo vệ môi trường "
            "và ghi lại tổng các mốc tọa độ ấy."
        ),
        "requirement": (
            "Cho ba số nguyên dương L, D và K. Hãy tìm K bội số dương đầu tiên của D lớn hơn "
            "hoặc bằng L, đồng thời tính tổng của K số đó."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương L, D, K cách nhau bằng dấu cách.",
        "outputDesc": (
            "Dòng đầu tiên in ra tổng của K bội số tìm được. Dòng thứ hai in ra K bội số đó "
            "theo thứ tự tăng dần, cách nhau bởi một dấu cách."
        ),
        "constraints": "1 <= L, D <= 10^5; 2 <= K <= 30.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L, D <= 1 000; 2 <= K <= 10.",
            "Subtest 2 (60%): 1 <= L, D <= 10^5; 2 <= K <= 30.",
        ],
        "examples": [
            {
                "input": "10 4 3",
                "explanation": (
                    "Bội số dương đầu tiên của 4 mà lớn hơn hoặc bằng 10 là 12, hai bội kế tiếp lần lượt là 16 và 20. "
                    "Tổng của ba số này bằng 12 + 16 + 20 = 48."
                ),
            },
            {
                "input": "15 5 4",
                "explanation": (
                    "Vì 15 đã chia hết cho 5 nên bốn bội liên tiếp bắt đầu từ 15 là 15, 20, 25 và 30. "
                    "Cộng bốn số này lại ta được 15 + 20 + 25 + 30 = 90."
                ),
            },
        ],
        "steps": [
            "Tìm bội dương nhỏ nhất của D không nhỏ hơn L bằng công thức chia làm tròn lên: dau = ((L + D - 1) // D) * D.",
            "Khởi tạo biến tong = 0 và danh sách rỗng ds để lưu các bội dưới dạng chuỗi.",
            "Lặp i từ 0 đến K - 1, mỗi lần tính gia_tri = dau + i * D, cộng vào tong và đưa str(gia_tri) vào ds.",
            "In tong ở dòng thứ nhất và in ' '.join(ds) ở dòng thứ hai.",
        ],
        "solution": (
            "# Tìm bội nhỏ nhất của D lớn hơn hoặc bằng L rồi liệt kê K bội liên tiếp\n"
            "l, d, k = map(int, input().split())\n"
            "dau = ((l + d - 1) // d) * d\n"
            "tong = 0\n"
            "ds = []\n"
            "for i in range(k):\n"
            "    gt = dau + i * d\n"
            "    tong += gt\n"
            "    ds.append(str(gt))\n"
            "print(tong)\n"
            "print(' '.join(ds))"
        ),
        "starterCode": (
            "l, d, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 4 3", 1),
            ("15 5 4", 1),
            ("1 7 5", 1),
            ("999 100 10", 1),
            ("1001 13 12", 2),
            ("54321 77 15", 2),
            ("99999 10000 20", 2),
            ("100000 99999 25", 2),
            ("87654 1234 30", 2),
            ("100000 100000 30", 2),
        ],
    },
    # 6. DS058
    {
        "id": "DS058",
        "title": "Tổng tích chéo ngược của dãy 1 đến N",
        "filename": "TONGCHEO_N.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi bồi dưỡng học sinh giỏi Tin học tại Trường Tiểu học Huỳnh Ngọc Huệ thuộc "
            "phường Ngũ Hành Sơn, thầy giáo viết lên bảng hai hàng số đối xứng nhau từ 1 đến N "
            "và từ N giảm về 1. Mỗi cột dọc ghép thành một cặp tích rồi tất cả N cặp tích ấy "
            "được cộng dồn lại thành biểu thức S = 1*N + 2*(N-1) + ... + N*1. Với những giá trị "
            "N lên đến hàng nghìn tỷ, bạn Quốc Bảo cần tìm quy luật rút gọn để tính ngay phần dư "
            "của S khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy tính giá trị biểu thức S = 1*N + 2*(N - 1) + 3*(N - 2) "
            "+ ... + N*1 rồi in ra phần dư của S khi chia cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là phần dư của S khi chia cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Với N = 3, biểu thức gồm ba số hạng là 1 * 3 + 2 * 2 + 3 * 1 = 3 + 4 + 3 = 10. "
                    "Chia 10 cho 1000000007 ta nhận được số dư bằng 10."
                ),
            },
            {
                "input": "4",
                "explanation": (
                    "Thay N = 4 vào biểu thức ta có 1 * 4 + 2 * 3 + 3 * 2 + 4 * 1 = 4 + 6 + 6 + 4 = 20. "
                    "Kết quả rút gọn theo công thức 4 * 5 * 6 // 6 cũng cho đúng 20."
                ),
            },
        ],
        "steps": [
            "Nhận xét biểu thức S chính là tổng các số tam giác liên tiếp: 1 + (1 + 2) + (1 + 2 + 3) + ... + (1 + ... + N).",
            "Áp dụng đẳng thức quen thuộc của số tứ diện: S = N * (N + 1) * (N + 2) // 6.",
            "Vì Python hỗ trợ số nguyên lớn không bị tràn, ta tính trực tiếp tích chia nguyên cho 6 rồi lấy dư theo 1000000007.",
        ],
        "solution": (
            "# Sử dụng công thức rút gọn tổng tích chéo S = N*(N + 1)*(N + 2)//6 rồi chia dư 10^9 + 7\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "tong_cheo = n * (n + 1) * (n + 2) // 6\n"
            "print(tong_cheo % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("4", 1),
            ("100000", 1),
            ("1000000", 2),
            ("123456789", 2),
            ("1000000000", 2),
            ("98765432101", 2),
            ("500000000000", 2),
            ("1000000000000", 2),
        ],
    },
    # 7. DS059
    {
        "id": "DS059",
        "title": "Số hạng thứ N sau khi loại bỏ các số lập phương",
        "filename": "DAYBOLAPPHUONG.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên chuyến xe tham quan bảo tàng cùng thầy cô Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "các bạn nhỏ bày trò đố vui về dãy số tự nhiên quen thuộc bắt đầu từ 1, 2, 3, 4 để cùng nhau giải trí. "
            "Luật chơi yêu cầu gạch bỏ toàn bộ những số lập phương đúng như 1, 8, 27, 64 rồi ghép các "
            "số còn lại thành dãy mới bắt đầu bằng 2, 3, 4, 5, 6, 7, 9, 10. Bạn Hoàng Nam đố cả xe "
            "tìm ra số đứng ở vị trí thứ N trong dãy mới ngay cả khi N rất lớn."
        ),
        "requirement": (
            "Loại bỏ tất cả các số lập phương đúng (dạng k^3 với k nguyên dương) khỏi dãy số nguyên "
            "dương 1, 2, 3, ... để được dãy 2, 3, 4, 5, 6, 7, 9, 10, ... Hãy tìm số hạng thứ N của dãy mới."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là số hạng thứ N trong dãy sau khi loại bỏ các số lập phương.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "7",
                "explanation": (
                    "Bảy số hạng đầu tiên của dãy sau khi bỏ 1 và 8 là 2, 3, 4, 5, 6, 7, 9. "
                    "Do đó phần tử đứng ở vị trí thứ 7 chính là 9."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Viết tiếp sau số 9 ta có các số hạng thứ 8, 9 và 10 lần lượt là 10, 11 và 12. "
                    "Như vậy giá trị ở vị trí thứ 10 bằng 12."
                ),
            },
        ],
        "steps": [
            "Nhận xét rằng từ 1 đến x có đúng c số lập phương, với c là số nguyên lớn nhất thỏa c^3 <= x, nên có x - c số hợp lệ.",
            "Vì hàm f(x) = x - c tăng đơn điệu theo x, ta tìm kiếm nhị phân số nhỏ nhất x trong đoạn [1, N + 200000] sao cho f(x) >= N.",
            "Ở mỗi bước thử mid, tìm căn bậc ba nguyên c bằng một vòng lặp tìm kiếm nhị phân nhỏ trong [0, 1100000] để tránh sai số số thực.",
            "Khi vòng lặp ngoài kết thúc, biên trái thu được chính là số hạng thứ N cần in.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân trên đáp án x và tìm căn bậc ba nguyên bằng nhị phân không cần thư viện\n"
            "n = int(input())\n"
            "trai = 1\n"
            "phai = n + 200000\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    lo = 0\n"
            "    hi = 1100000\n"
            "    while lo < hi:\n"
            "        m = (lo + hi + 1) // 2\n"
            "        if m * m * m <= giua:\n"
            "            lo = m\n"
            "        else:\n"
            "            hi = m - 1\n"
            "    so_hop_le = giua - lo\n"
            "    if so_hop_le >= n:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(trai)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("7", 1),
            ("10", 1),
            ("10000", 1),
            ("100000", 2),
            ("1000000", 2),
            ("99999999", 2),
            ("1000000000000", 2),
            ("999999999900000", 2),
            ("1000000000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 2: CHU KỲ (CK053 .. CK059)
    # =========================================================================
    # 8. CK053
    {
        "id": "CK053",
        "title": "Thống kê số phút sáng ba màu đèn phòng máy",
        "filename": "DENPHONGMAY.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Phòng thực hành Tin học mới nâng cấp của Trường Tiểu học Huỳnh Ngọc Huệ ở phường "
            "Thanh Khê lắp một chiếc đèn báo thông minh ngay trên cửa ra vào để nhắc học sinh "
            "giữ trật tự. Khi khởi động hệ thống, đèn chuyển màu đều đặn theo chu kỳ 5 phút gồm "
            "phút thứ 1 và thứ 2 sáng màu xanh, phút thứ 3 và thứ 4 sáng màu vàng, phút thứ 5 "
            "sáng màu đỏ rồi lặp lại y hệt như vậy. Bạn Thảo Vy muốn thống kê xem trong N phút "
            "đầu tiên thì mỗi màu xanh, vàng và đỏ đã sáng tổng cộng bao nhiêu phút."
        ),
        "requirement": (
            "Một đèn báo hoạt động theo chu kỳ 5 phút lặp lại mãi: phút 1 và 2 sáng xanh, "
            "phút 3 và 4 sáng vàng, phút 5 sáng đỏ. Cho số nguyên dương N, hãy tính số phút "
            "sáng của ba màu xanh, vàng và đỏ trong N phút đầu tiên."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra ba số nguyên trên một dòng lần lượt là số phút sáng màu xanh, vàng và đỏ.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "8",
                "explanation": (
                    "Trong 8 phút đầu có 1 chu kỳ trọn vẹn 5 phút (gồm 2 phút xanh, 2 phút vàng, 1 phút đỏ) và dư 3 phút. "
                    "Ba phút dư lần lượt sáng xanh, xanh, vàng nên tổng số phút của ba màu là 4, 3 và 1."
                ),
            },
            {
                "input": "12",
                "explanation": (
                    "Với 12 phút, đèn chạy đủ 2 chu kỳ trọn vẹn (4 xanh, 4 vàng, 2 đỏ) và còn dư 2 phút. "
                    "Hai phút dư đều sáng màu xanh nên tổng thời gian sáng lần lượt là 6, 4 và 2."
                ),
            },
        ],
        "steps": [
            "Chia N cho 5 lấy số chu kỳ trọn vẹn q = N // 5 và số phút dư r = N % 5.",
            "Khởi tạo số phút sáng ban đầu từ q chu kỳ đủ: xanh = 2 * q, vàng = 2 * q và đỏ = q.",
            "Cộng thêm phần dư r phút cuối: màu xanh nhận thêm min(r, 2) phút, màu vàng nhận thêm phần còn lại max(0, r - 2) phút (vì r <= 4 nên màu đỏ không tăng thêm).",
            "In ba giá trị xanh, vàng và đỏ cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Tách N phút thành các chu kỳ tròn 5 phút và phần dư r để cộng số phút mỗi màu\n"
            "n = int(input())\n"
            "q = n // 5\n"
            "r = n % 5\n"
            "xanh = 2 * q + min(r, 2)\n"
            "vang = 2 * q + max(0, r - 2)\n"
            "do = q\n"
            "print(xanh, vang, do)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("8", 1),
            ("12", 1),
            ("997", 1),
            ("1004", 2),
            ("5001", 2),
            ("12345", 2),
            ("67893", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 9. CK054
    {
        "id": "CK054",
        "title": "Đếm số nguyên dương đồng dư theo chu kỳ K",
        "filename": "DEMDONGDU.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong hội trại thiếu nhi của phường An Hải, các bạn nhỏ Trường Tiểu học Huỳnh Ngọc Huệ "
            "xếp hàng từ 1 đến N rồi hô điểm danh theo vòng tròn chu kỳ K bạn một lượt. Cô tổng "
            "phụ trách muốn gọi riêng tất cả những bạn có số thứ tự khi chia cho K nhận đúng "
            "số dư bằng R lên sân khấu để tham gia trò chơi ghép chữ. Để chuẩn bị đủ số phần "
            "quà nhỏ cho nhóm này, bạn Đăng Khoa cần đếm chính xác có bao nhiêu bạn nằm trong "
            "nhóm vừa nêu."
        ),
        "requirement": (
            "Cho ba số nguyên N, K và R. Hãy đếm số lượng số nguyên dương i thuộc đoạn [1, N] "
            "sao cho i chia cho K dư đúng R."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên N, K, R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số lượng các số i thỏa mãn điều kiện.",
        "constraints": "1 <= N <= 10^6; 2 <= K <= 10^4; 0 <= R < K.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000; 2 <= K <= 100; 0 <= R < K.",
            "Subtest 2 (60%): 1 <= N <= 10^6; 2 <= K <= 10^4; 0 <= R < K.",
        ],
        "examples": [
            {
                "input": "10 3 1",
                "explanation": (
                    "Trong các số từ 1 đến 10, những số chia 3 dư 1 gồm 1, 4, 7 và 10. "
                    "Đếm đủ các giá trị này ta thu được tất cả 4 số."
                ),
            },
            {
                "input": "10 3 0",
                "explanation": (
                    "Các số nguyên dương không vượt quá 10 chia hết cho 3 gồm 3, 6 và 9. "
                    "Như vậy có đúng 3 số thỏa mãn yêu cầu đề bài."
                ),
            },
        ],
        "steps": [
            "Xét trường hợp R = 0: số cần tìm là các bội dương của K không vượt quá N nên số lượng bằng N // K.",
            "Xét trường hợp R > 0: số nhỏ nhất thỏa mãn là R; nếu N < R thì không có số nào (kết quả bằng 0).",
            "Ngược lại khi N >= R, các số thỏa mãn là R, R + K, R + 2*K, ... nên số lượng bằng (N - R) // K + 1.",
        ],
        "solution": (
            "# Đếm số phần tử trong [1, N] chia cho K dư R bằng công thức chia nguyên\n"
            "n, k, r = map(int, input().split())\n"
            "if r == 0:\n"
            "    kq = n // k\n"
            "elif n < r:\n"
            "    kq = 0\n"
            "else:\n"
            "    kq = (n - r) // k + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 3 1", 1),
            ("10 3 0", 1),
            ("4 9 7", 1),
            ("1000 37 15", 1),
            ("1005 100 5", 2),
            ("50000 123 0", 2),
            ("123456 999 456", 2),
            ("500000 10000 9999", 2),
            ("999999 7 6", 2),
            ("1000000 10000 0", 2),
        ],
    },
    # 10. CK055
    {
        "id": "CK055",
        "title": "Tọa độ robot đi zíc zắc theo chu kỳ 4 bước",
        "filename": "ROBOTZICZAC.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại phòng STEM của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, nhóm bạn lớp 5A lập "
            "trình một chú robot mini tự hành trên mặt phẳng lưới ô vuông bắt đầu từ gốc tọa độ "
            "(0, 0). Robot lặp đi lặp lại chu kỳ 4 bước di chuyển đều đặn: bước 1 tiến sang phải "
            "1 đơn vị, bước 2 đi lên 2 đơn vị, bước 3 tiến tiếp sang phải 1 đơn vị, bước 4 lùi "
            "xuống dưới 1 đơn vị. Bạn Anh Thư cần tính tọa độ (x, y) của robot ngay sau khi nó "
            "hoàn thành bước thứ N."
        ),
        "requirement": (
            "Robot xuất phát tại (0, 0) và lặp mãi chu kỳ 4 bước: bước 1 tăng x thêm 1, bước 2 "
            "tăng y thêm 2, bước 3 tăng x thêm 1, bước 4 giảm y đi 1. Tìm tọa độ (x, y) sau N bước."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên x và y cách nhau một dấu cách là tọa độ của robot sau N bước.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Sau 4 bước trọn một chu kỳ, robot đi qua (1, 0), (1, 2), (2, 2) rồi đến (2, 1). "
                    "Bước thứ 5 tiến sang phải thêm 1 đơn vị nên vị trí cuối là (3, 1)."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Từ tọa độ (3, 1) sau bước thứ 5, bước thứ 6 là bước thứ hai của chu kỳ mới nên robot đi lên 2 đơn vị. "
                    "Tọa độ mới của robot trở thành (3, 3)."
                ),
            },
        ],
        "steps": [
            "Tính độ dịch chuyển sau mỗi chu kỳ trọn vẹn 4 bước: x tăng 1 + 1 = 2 và y tăng 2 - 1 = 1.",
            "Tách N thành so_chu_ky = N // 4 và so_buoc_du = N % 4, từ đó đặt x = 2 * so_chu_ky và y = so_chu_ky.",
            "Cộng thêm tối đa 3 bước lẻ còn dư: nếu so_buoc_du >= 1 tăng x thêm 1, nếu >= 2 tăng y thêm 2, nếu == 3 tăng x thêm 1.",
            "In hai giá trị x và y cách nhau một dấu cách.",
        ],
        "solution": (
            "# Gom các chu kỳ trọn vẹn 4 bước rồi xử lý nốt phần bước dư\n"
            "n = int(input())\n"
            "chu_ky = n // 4\n"
            "du = n % 4\n"
            "x = 2 * chu_ky\n"
            "y = chu_ky\n"
            "if du >= 1:\n"
            "    x += 1\n"
            "if du >= 2:\n"
            "    y += 2\n"
            "if du == 3:\n"
            "    x += 1\n"
            "print(x, y)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("5", 1),
            ("6", 1),
            ("1000", 1),
            ("1003", 2),
            ("4096", 2),
            ("50001", 2),
            ("123458", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 11. CK056
    {
        "id": "CK056",
        "title": "Độ dài chu kỳ của máy sinh mã đồng dư",
        "filename": "CHUKYLCG.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Ở góc sáng tạo Tin học của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê, "
            "bạn Đức Anh thử chế tạo một bộ sinh mã số ngẫu nhiên đơn giản để phát phiếu bốc thăm. "
            "Máy khởi đầu bằng số dư x_0 = A chia lấy dư M, sau đó mỗi lần bấm nút lại tạo mã mới "
            "theo quy tắc x_k = (x_{k-1} * B + C) chia lấy dư M. Vì chỉ có hữu hạn M giá trị từ 0 "
            "đến M - 1 nên sớm muộn dãy mã cũng lặp lại tuần hoàn, và Đức Anh muốn biết chu kỳ lặp "
            "đó dài bao nhiêu bước."
        ),
        "requirement": (
            "Cho bốn số nguyên A, B, C, M. Xét dãy x_0 = A % M và x_k = (x_{k-1} * B + C) % M "
            "với k >= 1. Hãy tìm độ dài chu kỳ lặp lại của dãy."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên A, B, C, M cách nhau bằng dấu cách.",
        "outputDesc": "In ra một số nguyên dương là độ dài chu kỳ lặp của dãy sinh mã.",
        "constraints": "2 <= M <= 10^5; 0 <= A, B, C < M.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M <= 500; 0 <= A, B, C < M.",
            "Subtest 2 (60%): 2 <= M <= 10^5; 0 <= A, B, C < M.",
        ],
        "examples": [
            {
                "input": "1 2 1 7",
                "explanation": (
                    "Bắt đầu từ x_0 = 1, máy lần lượt sinh x_1 = 3, x_2 = 0 và x_3 = 1 trùng lại với x_0. "
                    "Khoảng cách giữa hai lần xuất hiện của số 1 là 3 - 0 = 3 nên chu kỳ dài 3."
                ),
            },
            {
                "input": "1 3 2 11",
                "explanation": (
                    "Dãy giá trị tạo ra lần lượt là 1, 5, 6, 9, 7 rồi quay lại 1 ở bước thứ 5. "
                    "Vì vậy độ dài chu kỳ lặp lại của máy sinh mã bằng 5."
                ),
            },
        ],
        "steps": [
            "Tạo danh sách vi_tri gồm M phần tử bằng -1 để ghi nhận bước xuất hiện đầu tiên của từng số dư từ 0 đến M - 1.",
            "Khởi tạo x = A % M và biến đếm bước buoc = 0.",
            "Lặp trong khi vi_tri[x] == -1: lưu vi_tri[x] = buoc, cập nhật x = (x * B + C) % M và tăng buoc lên 1.",
            "Khi gặp lại trạng thái x đã từng xuất hiện, độ dài chu kỳ chính là buoc - vi_tri[x].",
        ],
        "solution": (
            "# Đánh dấu thời điểm xuất hiện đầu tiên của từng số dư để tính độ dài chu kỳ lặp\n"
            "a, b, c, m = map(int, input().split())\n"
            "vi_tri = [-1] * m\n"
            "x = a % m\n"
            "buoc = 0\n"
            "while vi_tri[x] == -1:\n"
            "    vi_tri[x] = buoc\n"
            "    x = (x * b + c) % m\n"
            "    buoc += 1\n"
            "print(buoc - vi_tri[x])"
        ),
        "starterCode": (
            "a, b, c, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 2 1 7", 1),
            ("1 3 2 11", 1),
            ("4 0 3 10", 1),
            ("5 21 7 400", 1),
            ("0 5 1 1024", 2),
            ("7 17 3 9973", 2),
            ("3 101 13 50000", 2),
            ("12 25 19 65536", 2),
            ("9 37 11 99991", 2),
            ("1 1 1 100000", 2),
        ],
    },
    # 12. CK057
    {
        "id": "CK057",
        "title": "Kiểm tra hai răng bánh xe có khớp nhau không",
        "filename": "KHOPBANHXE.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong xưởng lắp ráp mô hình kỹ thuật của Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, "
            "bạn Trung Kiên ghép hai bánh răng bằng gỗ ăn khớp nhau trên trục quay. Bánh răng "
            "thứ nhất có P răng đánh số từ 0 đến P - 1, bánh răng thứ hai có Q răng đánh số từ "
            "0 đến Q - 1, ban đầu chạm nhau đúng tại cặp răng (0, 0). Mỗi giây cả hai bánh răng "
            "cùng tiến thêm đúng 1 răng và Trung Kiên muốn kiểm tra xem cặp răng (R1, R2) đã đánh "
            "dấu sơn đỏ có bao giờ khớp nhau không."
        ),
        "requirement": (
            "Hai bánh răng có P và Q răng đánh số từ 0 đến P - 1 và 0 đến Q - 1, khởi đầu khớp ở "
            "(0, 0) và mỗi giây quay thêm 1 răng. Hãy kiểm tra xem có tồn tại giây t >= 0 nào để "
            "cặp răng (R1, R2) chạm khớp nhau hay không."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên P, Q, R1, R2 cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu cặp răng (R1, R2) có thể khớp nhau, ngược lại in ra NO.",
        "constraints": "2 <= P, Q <= 10^6; 0 <= R1 < P; 0 <= R2 < Q.",
        "subtests": [
            "Subtest 1 (40%): 2 <= P, Q <= 1 000; 0 <= R1 < P; 0 <= R2 < Q.",
            "Subtest 2 (60%): 2 <= P, Q <= 10^6; 0 <= R1 < P; 0 <= R2 < Q.",
        ],
        "examples": [
            {
                "input": "6 4 1 3",
                "explanation": (
                    "Ước chung lớn nhất của 6 và 4 là 2, trong khi hiệu 1 - 3 = -2 chia hết cho 2. "
                    "Thực tế tại giây t = 7 ta có 7 % 6 = 1 và 7 % 4 = 3 nên cặp răng khớp nhau và đáp án là YES."
                ),
            },
            {
                "input": "6 4 2 3",
                "explanation": (
                    "Bánh răng 6 và 4 cùng có ước chung lớn nhất bằng 2 nên mọi thời điểm hai số răng khớp nhau luôn cùng tính chẵn lẻ. "
                    "Vì 2 chẵn còn 3 lẻ nên cặp (2, 3) không bao giờ gặp nhau và kết quả là NO."
                ),
            },
        ],
        "steps": [
            "Tại giây thứ t, cặp răng khớp nhau là (t % P, t % Q), do đó cần tìm t sao cho t % P == R1 và t % Q == R2.",
            "Theo định lý đồng dư, hệ này có nghiệm nguyên không âm khi và chỉ khi hiệu (R1 - R2) chia hết cho ước chung lớn nhất của P và Q.",
            "Tính ucln(P, Q) bằng thuật toán Euclid dùng vòng lặp while không cần thư viện ngoài.",
            "Kiểm tra điều kiện (R1 - R2) % ucln == 0 để in YES hoặc NO.",
        ],
        "solution": (
            "# Tính ước chung lớn nhất của P và Q bằng Euclid rồi kiểm tra điều kiện đồng dư\n"
            "p, q, r1, r2 = map(int, input().split())\n"
            "x = p\n"
            "y = q\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "if (r1 - r2) % x == 0:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "p, q, r1, r2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 4 1 3", 1),
            ("6 4 2 3", 1),
            ("15 25 12 2", 1),
            ("990 840 15 45", 1),
            ("100000 150000 50001 1", 2),
            ("100000 150000 50002 1", 2),
            ("999983 999979 12345 67890", 2),
            ("720720 360360 123456 123456", 2),
            ("800000 600000 400000 200001", 2),
            ("1000000 999996 100000 999992", 2),
        ],
    },
    # 13. CK058
    {
        "id": "CK058",
        "title": "Chữ số tận cùng của lũy thừa tầng",
        "filename": "DUOILUYTHUATANG.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sau buổi giao lưu Tin học trẻ liên trường tại phường Hải Châu, hai bạn Nhật Minh "
            "và Hải Yến cùng nhau thử thách trí tuệ bằng những con số khổng lồ viết dưới dạng "
            "lũy thừa tầng A^(B^C). Nếu bấm máy tính thông thường thì chỉ cần A, B, C cỡ vài "
            "chục đã không thể chứa nổi kết quả, huống chi ba số ấy có thể lớn tới một tỷ. "
            "Tuy nhiên hai bạn chỉ cần tìm đúng chữ số hàng đơn vị cuối cùng bằng cách khai thác "
            "tính tuần hoàn của chữ số tận cùng."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và C. Hãy tìm chữ số tận cùng (chữ số hàng đơn vị) "
            "của giá trị lũy thừa tầng A^(B^C)."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra một chữ số duy nhất là chữ số tận cùng của A^(B^C).",
        "constraints": "1 <= A, B, C <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 10.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^9.",
        ],
        "examples": [
            {
                "input": "2 3 2",
                "explanation": (
                    "Số mũ phía trên là 3^2 = 9 nên ta cần chữ số tận cùng của 2^9 = 512. "
                    "Chữ số hàng đơn vị của 512 chính là 2."
                ),
            },
            {
                "input": "7 2 3",
                "explanation": (
                    "Ta tính trước số mũ 2^3 = 8, suy ra biểu thức cần xét là 7^8. "
                    "Chữ số tận cùng của các lũy thừa của 7 lặp theo chu kỳ 4 là 7, 9, 3, 1 nên 7^8 tận cùng bằng 1."
                ),
            },
        ],
        "steps": [
            "Nhận xét mọi chữ số từ 0 đến 9 khi nâng lên lũy thừa nguyên dương k >= 1 đều có chữ số tận cùng tuần hoàn với chu kỳ là ước của 4.",
            "Do B >= 1 và C >= 1 nên số mũ B^C luôn lớn hơn hoặc bằng 1; ta tính số dư e = pow(B, C, 4).",
            "Nếu e == 0 thì thay e = 4 để giữ đúng vị trí thứ tư trong chu kỳ lũy thừa.",
            "Tính và in chữ số tận cùng bằng pow(A % 10, e, 10).",
        ],
        "solution": (
            "# Chữ số tận cùng của mọi lũy thừa nguyên dương đều lặp chu kỳ chia hết cho 4\n"
            "a, b, c = map(int, input().split())\n"
            "duoi = a % 10\n"
            "so_mu = pow(b, c, 4)\n"
            "if so_mu == 0:\n"
            "    so_mu = 4\n"
            "print(pow(duoi, so_mu, 10))"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 2", 1),
            ("7 2 3", 1),
            ("9 5 4", 1),
            ("10 10 10", 1),
            ("3 4 5", 2),
            ("8 999999 1000000", 2),
            ("123456787 234567893 345678911", 2),
            ("999999994 2 1000000000", 2),
            ("1000000000 999999999 999999999", 2),
            ("987654323 1000000000 1000000000", 2),
        ],
    },
    # 14. CK059
    {
        "id": "CK059",
        "title": "Đếm giây ba đèn và đúng hai đèn cùng bật",
        "filename": "BADENTINHIEU.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trên mô hình ngọn hải đăng trưng bày tại ngày hội khoa học Trường Tiểu học Huỳnh Ngọc Huệ "
            "Trung ở phường Sơn Trà, ba bóng đèn màu xanh, vàng và đỏ được lập trình nháy sáng "
            "theo chu kỳ riêng biệt. Đèn thứ nhất bật sáng đúng 1 giây vào các giây là bội dương "
            "của T1, đèn thứ hai bật vào các giây là bội dương của T2 và đèn thứ ba bật vào các "
            "giây là bội dương của T3. Trong N giây hoạt động đầu tiên, bạn Hoài An cần đếm số "
            "giây cả ba đèn cùng sáng và số giây có đúng hai đèn cùng sáng."
        ),
        "requirement": (
            "Cho bốn số nguyên dương T1, T2, T3 và N. Trong các giây từ 1 đến N, hãy đếm hai giá "
            "trị: số giây cả ba đèn cùng bật và số giây có đúng hai đèn cùng bật."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương T1, T2, T3, N cách nhau bằng dấu cách.",
        "outputDesc": (
            "In ra hai số nguyên cách nhau một dấu cách: số giây cả 3 đèn cùng bật rồi đến số "
            "giây có đúng 2 đèn cùng bật."
        ),
        "constraints": "1 <= T1, T2, T3 <= 10^4; 1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T1, T2, T3 <= 10^4; 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= T1, T2, T3 <= 10^4; 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 3 4 24",
                "explanation": (
                    "Trong 24 giây đầu, cả ba đèn cùng sáng vào các giây bội của BCNN(2, 3, 4) = 12 gồm giây 12 và 24 nên có 2 giây. "
                    "Đúng hai đèn cùng sáng ở các giây 4, 6, 8, 16, 18 và 20, tổng cộng 6 giây."
                ),
            },
            {
                "input": "3 4 5 60",
                "explanation": (
                    "Cả ba đèn chỉ cùng bật tại giây 60 vì BCNN(3, 4, 5) = 60 nên giá trị đầu bằng 1. "
                    "Các giây có đúng hai đèn sáng gồm 12, 24, 36, 48 (đèn 1 và 2), 15, 30, 45 (đèn 1 và 3), 20, 40 (đèn 2 và 3), cộng lại là 9 giây."
                ),
            },
        ],
        "steps": [
            "Tính bội chung nhỏ nhất của từng cặp l12 = BCNN(T1, T2), l13 = BCNN(T1, T3), l23 = BCNN(T2, T3) bằng thuật toán Euclid tìm UCLN.",
            "Tính bội chung nhỏ nhất của cả ba số l123 = BCNN(l12, T3).",
            "Số giây cả 3 đèn cùng bật là c123 = N // l123; số giây cặp (1, 2) cùng bật là c12 = N // l12, tương tự cho c13 và c23.",
            "Áp dụng nguyên lý bao hàm - loại trừ: số giây có đúng 2 đèn cùng bật là (c12 - c123) + (c13 - c123) + (c23 - c123).",
        ],
        "solution": (
            "# Tính các BCNN bằng thuật toán Euclid và áp dụng bao hàm - loại trừ\n"
            "t1, t2, t3, n = map(int, input().split())\n"
            "u, v = t1, t2\n"
            "while v > 0:\n"
            "    u, v = v, u % v\n"
            "l12 = t1 // u * t2\n"
            "u, v = t1, t3\n"
            "while v > 0:\n"
            "    u, v = v, u % v\n"
            "l13 = t1 // u * t3\n"
            "u, v = t2, t3\n"
            "while v > 0:\n"
            "    u, v = v, u % v\n"
            "l23 = t2 // u * t3\n"
            "u, v = l12, t3\n"
            "while v > 0:\n"
            "    u, v = v, u % v\n"
            "l123 = l12 // u * t3\n"
            "c12 = n // l12\n"
            "c13 = n // l13\n"
            "c23 = n // l23\n"
            "c123 = n // l123\n"
            "dung_2 = (c12 - c123) + (c13 - c123) + (c23 - c123)\n"
            "print(c123, dung_2)"
        ),
        "starterCode": (
            "t1, t2, t3, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 4 24", 1),
            ("3 4 5 60", 1),
            ("6 6 6 100", 1),
            ("12 18 30 100000", 1),
            ("10 15 25 1000000", 2),
            ("99 100 101 1000000000", 2),
            ("1000 1500 2500 10000000000", 2),
            ("9973 9967 9949 1000000000000", 2),
            ("10000 10000 5000 1000000000000", 2),
            ("720 840 1260 987654321000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 3: THỜI GIAN (TG053 .. TG059)
    # =========================================================================
    # 15. TG053
    {
        "id": "TG053",
        "title": "Đổi thời lượng ngày giờ phút sang tổng số phút",
        "filename": "DOIRAPHUT.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đội văn nghệ Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê vừa hoàn tất đợt tập "
            "luyện chuẩn bị cho liên hoan ca múa nhạc thiếu nhi mùa hè. Cuốn sổ chấm công của "
            "cô phụ trách ghi tổng thời lượng rèn luyện của cả đội gồm D ngày trọn vẹn, cộng "
            "thêm H giờ lẻ và M phút lẻ. Để dễ so sánh tiến độ tập luyện với lịch trình dự kiến "
            "tính theo đơn vị phút, bạn Minh Thư muốn quy đổi toàn bộ khoảng thời gian đó ra "
            "duy nhất một con số là tổng số phút."
        ),
        "requirement": (
            "Cho ba số nguyên không âm D, H và M biểu thị một khoảng thời lượng gồm D ngày, "
            "H giờ và M phút. Hãy quy đổi khoảng thời lượng đó sang tổng số phút."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên D, H, M cách nhau bằng dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số phút tương ứng.",
        "constraints": "0 <= D <= 1 000; 0 <= H <= 23; 0 <= M <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= D <= 10; 0 <= H <= 23; 0 <= M <= 59.",
            "Subtest 2 (60%): 0 <= D <= 1 000; 0 <= H <= 23; 0 <= M <= 59.",
        ],
        "examples": [
            {
                "input": "1 2 30",
                "explanation": (
                    "Một ngày có 24 * 60 = 1440 phút và 2 giờ có 2 * 60 = 120 phút. "
                    "Cộng thêm 30 phút lẻ ta thu được 1440 + 120 + 30 = 1590 phút."
                ),
            },
            {
                "input": "0 5 45",
                "explanation": (
                    "Không có ngày trọn vẹn nào, chỉ có 5 giờ tương ứng 5 * 60 = 300 phút. "
                    "Thêm 45 phút lẻ nữa sẽ cho tổng đúng 345 phút."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên D (số ngày), H (số giờ) và M (số phút) trên cùng một dòng.",
            "Đổi D ngày sang giờ thành D * 24 rồi cộng thêm H giờ để được tổng số giờ.",
            "Nhân tổng số giờ với 60 rồi cộng thêm M phút và in kết quả.",
        ],
        "solution": (
            "# Đổi ngày ra giờ, cộng giờ lẻ rồi đổi toàn bộ ra phút và cộng phút lẻ\n"
            "d, h, m = map(int, input().split())\n"
            "tong_gio = d * 24 + h\n"
            "tong_phut = tong_gio * 60 + m\n"
            "print(tong_phut)"
        ),
        "starterCode": (
            "d, h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 2 30", 1),
            ("0 5 45", 1),
            ("0 0 1", 1),
            ("10 23 59", 1),
            ("15 0 0", 2),
            ("30 12 15", 2),
            ("100 8 40", 2),
            ("365 6 0", 2),
            ("999 23 58", 2),
            ("1000 23 59", 2),
        ],
    },
    # 16. TG054
    {
        "id": "TG054",
        "title": "Kiểm tra thời điểm trong giờ hành chính",
        "filename": "GIOHANHCHINH.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Văn phòng thư viện công cộng tại phường Cẩm Lệ mở cửa phục vụ bạn đọc theo đúng "
            "khung giờ làm việc hành chính gồm hai buổi mỗi ngày. Buổi sáng phòng đọc đón khách "
            "từ 07 giờ 30 phút đến 11 giờ 30 phút, còn buổi chiều mở từ 13 giờ 30 phút đến 17 "
            "giờ 00 phút, tính cả các mốc bắt đầu và kết thúc. Bạn Ngọc Diệp muốn biết nếu mình "
            "ghé thư viện vào đúng mốc H giờ M phút thì có nằm trong giờ mở cửa hành chính không."
        ),
        "requirement": (
            "Cho thời điểm gồm giờ H và phút M theo đồng hồ 24 giờ. Hãy kiểm tra xem thời điểm "
            "đó có thuộc khung giờ hành chính 07:30 đến 11:30 hoặc 13:30 đến 17:00 (tính cả biên) hay không."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên H và M cách nhau bằng dấu cách.",
        "outputDesc": "In ra YES nếu thời điểm nằm trong giờ hành chính, ngược lại in ra NO.",
        "constraints": "0 <= H <= 23; 0 <= M <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H <= 18; 0 <= M <= 59.",
            "Subtest 2 (60%): 0 <= H <= 23; 0 <= M <= 59.",
        ],
        "examples": [
            {
                "input": "9 15",
                "explanation": (
                    "Thời điểm 09:15 tương ứng 555 phút tính từ đầu ngày, nằm giữa 07:30 (450 phút) và 11:30 (690 phút). "
                    "Do thuộc khung giờ buổi sáng nên kết quả là YES."
                ),
            },
            {
                "input": "12 30",
                "explanation": (
                    "Thời điểm 12:30 rơi vào giờ nghỉ trưa giữa 11:30 và 13:30, không thuộc cả buổi sáng lẫn buổi chiều. "
                    "Vì vậy đáp án cần in là NO."
                ),
            },
        ],
        "steps": [
            "Quy đổi thời điểm H:M sang tổng số phút tính từ 00:00 bằng công thức phut = H * 60 + M.",
            "Đổi các mốc biên sang phút: 07:30 là 450, 11:30 là 690, 13:30 là 810 và 17:00 là 1020.",
            "Kiểm tra nếu (450 <= phut <= 690) hoặc (810 <= phut <= 1020) thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Đổi mốc giờ phút sang tổng số phút trong ngày để so sánh với hai khung giờ\n"
            "h, m = map(int, input().split())\n"
            "phut = h * 60 + m\n"
            "buoi_sang = (450 <= phut <= 690)\n"
            "buoi_chieu = (810 <= phut <= 1020)\n"
            "if buoi_sang or buoi_chieu:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("9 15", 1),
            ("12 30", 1),
            ("7 30", 1),
            ("17 0", 1),
            ("7 29", 2),
            ("11 30", 2),
            ("11 31", 2),
            ("13 30", 2),
            ("17 1", 2),
            ("23 59", 2),
        ],
    },
    # 17. TG055
    {
        "id": "TG055",
        "title": "Thời gian còn lại đến nửa đêm",
        "filename": "DENNUADEM.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đêm giao lưu cắm trại ngoài trời tại sân Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh "
            "Khê có gắn một chiếc đồng hồ đếm ngược chờ tới đúng thời khắc nửa đêm 24 giờ 00 "
            "phút 00 giây để kết thúc cuộc thi săn ảnh trực tuyến. Mỗi khi nhìn lên đồng hồ điện "
            "tử hiện tại đang chỉ H giờ M phút S giây, bạn Gia Hân lại muốn tính nhanh xem còn "
            "chính xác bao nhiêu giờ, bao nhiêu phút và bao nhiêu giây nữa mới chạm mốc nửa đêm."
        ),
        "requirement": (
            "Cho thời điểm hiện tại gồm H giờ, M phút và S giây trong ngày. Hãy tính khoảng thời "
            "gian còn lại tính tới đúng 24:00:00 dưới dạng giờ, phút, giây."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên H, M, S cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên gio, phut, giay cách nhau bằng dấu cách biểu thị thời gian còn lại.",
        "constraints": "0 <= H <= 23; 0 <= M, S <= 59.",
        "subtests": [
            "Subtest 1 (40%): 12 <= H <= 23; 0 <= M, S <= 59.",
            "Subtest 2 (60%): 0 <= H <= 23; 0 <= M, S <= 59.",
        ],
        "examples": [
            {
                "input": "22 45 30",
                "explanation": (
                    "Từ 22:45:30 đến 23:00:00 còn 14 phút 30 giây, cộng thêm 1 giờ từ 23:00:00 tới 24:00:00. "
                    "Vậy tổng thời gian còn lại là 1 giờ 14 phút 30 giây."
                ),
            },
            {
                "input": "18 0 0",
                "explanation": (
                    "Thời điểm 18:00:00 chẵn giờ nên khoảng cách tới 24:00:00 là tròn 24 - 18 = 6 giờ. "
                    "Ba số cần in tương ứng là 6 0 0."
                ),
            },
        ],
        "steps": [
            "Tính tổng số giây trong một ngày là 24 * 3600 = 86400 giây.",
            "Quy đổi thời điểm hiện tại sang giây: hien_tai = H * 3600 + M * 60 + S.",
            "Lấy phần giây còn lại con_lai = 86400 - hien_tai rồi tách ngược thành gio = con_lai // 3600, phut = (con_lai % 3600) // 60 và giay = con_lai % 60.",
        ],
        "solution": (
            "# Đổi về tổng số giây rồi lấy 86400 trừ đi và tách lại thành giờ, phút, giây\n"
            "h, m, s = map(int, input().split())\n"
            "con_lai = 86400 - (h * 3600 + m * 60 + s)\n"
            "gio = con_lai // 3600\n"
            "phut = (con_lai % 3600) // 60\n"
            "giay = con_lai % 60\n"
            "print(gio, phut, giay)"
        ),
        "starterCode": (
            "h, m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("22 45 30", 1),
            ("18 0 0", 1),
            ("23 59 59", 1),
            ("12 34 56", 1),
            ("0 0 0", 2),
            ("0 0 1", 2),
            ("6 30 0", 2),
            ("9 15 45", 2),
            ("11 59 59", 2),
            ("5 5 5", 2),
        ],
    },
    # 18. TG056
    {
        "id": "TG056",
        "title": "Lùi đồng hồ 24 giờ đi K phút",
        "filename": "LUIGIOKPHUT.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ thiên văn nhí ở phường Hòa Xuân, chiếc đồng hồ treo tường điện tử "
            "hiển thị thời gian chuẩn 24 giờ theo dạng HH:MM vừa được phát hiện chạy nhanh hơn "
            "giờ chuẩn đúng K phút do cài đặt nhầm từ tuần trước. Lúc này đồng hồ đang chỉ H giờ "
            "M phút và bạn Tuấn Kiệt cần quay ngược lại đúng K phút để tìm mốc giờ thực tế. Do "
            "số phút K có thể lên tới nhiều ngày nên thời điểm cần tìm có thể lùi qua nửa đêm "
            "nhiều vòng."
        ),
        "requirement": (
            "Cho mốc thời gian H giờ M phút trên đồng hồ 24 giờ và số nguyên dương K. Hãy tìm "
            "mốc đồng hồ đúng K phút trước đó và in theo định dạng HH:MM luôn đủ hai chữ số mỗi phần."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên H, M, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra xâu định dạng HH:MM biểu thị mốc giờ sau khi lùi đi K phút.",
        "constraints": "0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 120.",
            "Subtest 2 (60%): 0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "10 15 40",
                "explanation": (
                    "Lùi 15 phút từ 10:15 ta về đúng 10:00, sau đó lùi tiếp 25 phút còn lại sẽ về mốc 09:35. "
                    "Viết đủ hai chữ số cho cả giờ và phút ta được 09:35."
                ),
            },
            {
                "input": "0 20 50",
                "explanation": (
                    "Từ 00:20 lùi 20 phút về 00:00 nửa đêm, rồi lùi tiếp 30 phút sang ngày hôm trước thành 23:30. "
                    "Vậy mốc đồng hồ cần hiển thị là 23:30."
                ),
            },
        ],
        "steps": [
            "Quy đổi mốc hiện tại H:M thành tổng số phút tính từ đầu ngày: hien_tai = H * 60 + M.",
            "Trừ đi K phút rồi lấy phần dư theo 1440 (số phút trong một ngày): truoc = (hien_tai - K) % 1440.",
            "Tách lại thành gio = truoc // 60 và phut = truoc % 60.",
            "Định dạng in ra đủ hai chữ số bằng f'{gio:02d}:{phut:02d}'.",
        ],
        "solution": (
            "# Quy về phút trong ngày, trừ K rồi lấy dư theo 1440 để tự động vòng qua nửa đêm\n"
            "h, m, k = map(int, input().split())\n"
            "truoc = (h * 60 + m - k) % 1440\n"
            "gio = truoc // 60\n"
            "phut = truoc % 60\n"
            "print(f'{gio:02d}:{phut:02d}')"
        ),
        "starterCode": (
            "h, m, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 15 40", 1),
            ("0 20 50", 1),
            ("1 0 60", 1),
            ("14 30 120", 1),
            ("0 0 1440", 2),
            ("8 5 1500", 2),
            ("23 59 2879", 2),
            ("12 0 10000", 2),
            ("5 45 54321", 2),
            ("0 0 100000", 2),
        ],
    },
    # 19. TG057
    {
        "id": "TG057",
        "title": "Tổng số phút trùng nhau của hai khung giờ",
        "filename": "GIAOHAIKHUNGGIO.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hai câu lạc bộ cờ vua và robot của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Liên "
            "Chiểu cùng đăng ký mượn phòng đa năng trong một ngày. Câu lạc bộ cờ vua dự kiến sinh "
            "hoạt từ H1 giờ M1 phút đến H2 giờ M2 phút, trong khi câu lạc bộ robot đăng ký từ H3 "
            "giờ M3 phút đến H4 giờ M4 phút. Cô quản lý cơ sở vật chất nhờ bạn Bảo Ngọc tính xem "
            "hai khung giờ này bị trùng lịch với nhau tổng cộng bao nhiêu phút để sắp xếp lại phòng."
        ),
        "requirement": (
            "Cho hai khung giờ trong cùng một ngày [H1:M1, H2:M2] và [H3:M3, H4:M4] với "
            "H1:M1 <= H2:M2 và H3:M3 <= H4:M4. Hãy tính tổng số phút trùng nhau của hai khung giờ "
            "(bằng 0 nếu hai khung giờ không giao nhau)."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng thứ nhất chứa bốn số nguyên H1, M1, H2, M2; dòng thứ hai chứa "
            "bốn số nguyên H3, M3, H4, M4."
        ),
        "outputDesc": "In ra một số nguyên không âm là tổng số phút trùng nhau của hai khung giờ.",
        "constraints": "0 <= H1, H2, H3, H4 <= 23; 0 <= M1, M2, M3, M4 <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H1, H2, H3, H4 <= 12; 0 <= M1, M2, M3, M4 <= 59.",
            "Subtest 2 (60%): 0 <= H1, H2, H3, H4 <= 23; 0 <= M1, M2, M3, M4 <= 59.",
        ],
        "examples": [
            {
                "input": "8 0 10 30\n9 15 11 0",
                "explanation": (
                    "Khung giờ thứ nhất kéo dài từ 08:00 đến 10:30 và khung giờ thứ hai từ 09:15 đến 11:00. "
                    "Phần trùng nhau bắt đầu lúc 09:15 và kết thúc lúc 10:30, kéo dài đúng 75 phút."
                ),
            },
            {
                "input": "13 30 16 0\n14 0 15 20",
                "explanation": (
                    "Khung giờ thứ hai từ 14:00 đến 15:20 nằm gọn hoàn toàn bên trong khung giờ từ 13:30 đến 16:00. "
                    "Do đó khoảng thời gian trùng nhau chính là từ 14:00 tới 15:20, bằng 80 phút."
                ),
            },
        ],
        "steps": [
            "Đổi cả bốn mốc thời gian sang đơn vị phút tính từ đầu ngày: a1, b1 cho khung giờ đầu và a2, b2 cho khung giờ sau.",
            "Mốc bắt đầu phần giao là dau = max(a1, a2) và mốc kết thúc phần giao là cuoi = min(b1, b2).",
            "Nếu cuoi > dau thì số phút trùng nhau là cuoi - dau, ngược lại hai khung giờ không giao nhau nên in 0.",
        ],
        "solution": (
            "# Đổi hai khung giờ sang đoạn số phút rồi lấy độ dài phần giao của hai đoạn\n"
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "h3, m3, h4, m4 = map(int, input().split())\n"
            "a1 = h1 * 60 + m1\n"
            "b1 = h2 * 60 + m2\n"
            "a2 = h3 * 60 + m3\n"
            "b2 = h4 * 60 + m4\n"
            "dau = max(a1, a2)\n"
            "cuoi = min(b1, b2)\n"
            "if cuoi > dau:\n"
            "    print(cuoi - dau)\n"
            "else:\n"
            "    print(0)"
        ),
        "starterCode": (
            "h1, m1, h2, m2 = map(int, input().split())\n"
            "h3, m3, h4, m4 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 0 10 30\n9 15 11 0", 1),
            ("7 0 9 0\n9 0 11 0", 1),
            ("6 30 8 0\n9 30 11 45", 1),
            ("8 15 12 0\n8 15 12 0", 1),
            ("13 30 16 0\n14 0 15 20", 2),
            ("15 0 18 30\n12 0 16 15", 2),
            ("0 0 23 59\n10 10 20 20", 2),
            ("18 0 21 0\n21 1 23 0", 2),
            ("14 45 19 15\n19 0 22 30", 2),
            ("0 0 23 59\n0 0 23 59", 2),
        ],
    },
    # 20. TG058
    {
        "id": "TG058",
        "title": "Tìm năm nhuận thứ K kể từ mốc năm Y",
        "filename": "NAMNHUANTHUK.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong giờ học lịch sử và khoa học vui tại Trường Tiểu học Huỳnh Ngọc Huệ thuộc "
            "phường Ngũ Hành Sơn, cô giáo kể về quy tắc tính năm nhuận của lịch Gregory: năm "
            "chia hết cho 400 hoặc chia hết cho 4 nhưng không chia hết cho 100. Bạn Gia Minh "
            "muốn lập bảng dự báo những ngày hội khoa học chỉ tổ chức vào năm nhuận bắt đầu từ "
            "một năm Y cho trước. Minh cần tìm chính xác năm diễn ra kỳ hội thứ K ngay cả khi "
            "K có giá trị rất lớn."
        ),
        "requirement": (
            "Cho hai số nguyên dương Y và K. Hãy tìm năm nhuận thứ K theo lịch Gregory tính "
            "từ năm Y trở đi (nếu bản thân năm Y là năm nhuận thì năm Y được tính là năm nhuận thứ 1)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương Y và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên dương là năm nhuận thứ K cần tìm.",
        "constraints": "1 <= Y <= 10^9; 1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y <= 10^4; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= Y <= 10^9; 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "2024 3",
                "explanation": (
                    "Bản thân năm 2024 là năm nhuận nên được tính là năm nhuận thứ 1. "
                    "Hai năm nhuận tiếp theo lần lượt là 2028 và 2032, do đó đáp án cần tìm là 2032."
                ),
            },
            {
                "input": "1897 2",
                "explanation": (
                    "Năm 1900 chia hết cho 100 nhưng không chia hết cho 400 nên không phải là năm nhuận. "
                    "Vì vậy hai năm nhuận đầu tiên kể từ năm 1897 là 1904 và 1908, kết quả bằng 1908."
                ),
            },
        ],
        "steps": [
            "Đọc năm bắt đầu Y và thứ tự K, rồi tính số năm nhuận từ năm 1 đến năm Y - 1 theo công thức truoc = (Y - 1) // 4 - (Y - 1) // 100 + (Y - 1) // 400.",
            "Suy ra ta cần tìm số nguyên dương nhỏ nhất M >= Y sao cho tổng số năm nhuận từ 1 đến M đạt ít nhất muc_tieu = truoc + K.",
            "Thực hiện tìm kiếm nhị phân trên đoạn [Y, Y + 5 * K + 10]: ở mỗi mốc giữa M, tính số năm nhuận từ 1 đến M để thu hẹp biên phải hoặc biên trái.",
            "Khi vòng lặp tìm kiếm nhị phân kết thúc, biên trái thu được chính là năm nhuận thứ K cần in.",
        ],
        "solution": (
            "# Dùng tìm kiếm nhị phân theo hàm đếm năm nhuận lịch Gregory từ 1 đến M\n"
            "y, k = map(int, input().split())\n"
            "g = y - 1\n"
            "truoc = g // 4 - g // 100 + g // 400\n"
            "muc_tieu = truoc + k\n"
            "trai = y\n"
            "phai = y + 5 * k + 10\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    dem = giua // 4 - giua // 100 + giua // 400\n"
            "    if dem >= muc_tieu:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(trai)"
        ),
        "starterCode": (
            "y, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2024 3", 1),
            ("1897 2", 1),
            ("1 1", 1),
            ("2026 1000", 1),
            ("2000 10000", 2),
            ("1900 50000", 2),
            ("100000 1000000", 2),
            ("987654321 1234567", 2),
            ("1 1000000000", 2),
            ("1000000000 1000000000", 2),
        ],
    },
    # 21. TG059
    {
        "id": "TG059",
        "title": "Quy đổi giây sang đồng hồ hành tinh giả tưởng",
        "filename": "DONGHOHANHTINH.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trong trại hè khoa học viễn tưởng tổ chức tại xã Hòa Vang, nhóm bạn Trường Tiểu học "
            "Hòa Phong sáng tác câu chuyện thám hiểm một hành tinh mới có nhịp quay khác hẳn Trái Đất. "
            "Trên hành tinh ấy, mỗi ngày gồm H_d giờ, mỗi giờ gồm M_h phút và mỗi phút gồm S_m giây. "
            "Trạm phát tín hiệu ghi nhận chuyến thám hiểm kéo dài đúng T giây rất lớn và bạn Minh Anh "
            "cần quy đổi khoảng thời gian T giây đó thành số ngày, giờ, phút và giây theo lịch hành tinh."
        ),
        "requirement": (
            "Trên một hành tinh giả tưởng, một ngày có H_d giờ, một giờ có M_h phút và một phút có "
            "S_m giây. Cho số giây T, hãy quy đổi T thành bốn số: số ngày, số giờ, số phút và số giây."
        ),
        "inputDesc": (
            "Gồm hai dòng: dòng thứ nhất chứa ba số nguyên dương H_d, M_h, S_m; dòng thứ hai chứa "
            "số nguyên dương T."
        ),
        "outputDesc": "In ra bốn số nguyên ngay, gio, phut, giay cách nhau bởi một dấu cách.",
        "constraints": "1 <= H_d, M_h, S_m <= 10^4; 1 <= T <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= H_d, M_h, S_m <= 10^4; 1 <= T <= 10^5.",
            "Subtest 2 (60%): 1 <= H_d, M_h, S_m <= 10^4; 1 <= T <= 10^15.",
        ],
        "examples": [
            {
                "input": "10 20 30\n6650",
                "explanation": (
                    "Một phút có 30 giây nên 6650 giây gồm 221 phút và dư 20 giây. "
                    "Tiếp tục đổi 221 phút theo 20 phút mỗi giờ được 11 giờ dư 1 phút, và 11 giờ đổi theo 10 giờ mỗi ngày thành 1 ngày 1 giờ 1 phút 20 giây."
                ),
            },
            {
                "input": "24 60 60\n90061",
                "explanation": (
                    "Với đồng hồ quen thuộc 24 giờ, 60 phút và 60 giây, một ngày có 86400 giây nên 90061 giây bằng 1 ngày và dư 3661 giây. "
                    "Đổi 3661 giây còn lại ta được thêm 1 giờ, 1 phút và 1 giây."
                ),
            },
        ],
        "steps": [
            "Tìm phần giây lẻ bằng giay = T % S_m và tổng số phút nguyên tong_phut = T // S_m.",
            "Tìm phần phút lẻ bằng phut = tong_phut % M_h và tổng số giờ nguyên tong_gio = tong_phut // M_h.",
            "Tìm phần giờ lẻ bằng gio = tong_gio % H_d và số ngày nguyên ngay = tong_gio // H_d.",
            "In bốn giá trị ngay, gio, phut, giay trên cùng một dòng.",
        ],
        "solution": (
            "# Lần lượt chia lấy dư và chia lấy nguyên từ đơn vị nhỏ nhất lên đơn vị lớn nhất\n"
            "hd, mh, sm = map(int, input().split())\n"
            "t = int(input())\n"
            "giay = t % sm\n"
            "tong_phut = t // sm\n"
            "phut = tong_phut % mh\n"
            "tong_gio = tong_phut // mh\n"
            "gio = tong_gio % hd\n"
            "ngay = tong_gio // hd\n"
            "print(ngay, gio, phut, giay)"
        ),
        "starterCode": (
            "hd, mh, sm = map(int, input().split())\n"
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 20 30\n6650", 1),
            ("24 60 60\n90061", 1),
            ("1 1 1\n500", 1),
            ("100 50 20\n99999", 1),
            ("36 50 80\n10000000", 2),
            ("24 60 60\n1000000000", 2),
            ("100 100 100\n987654321012", 2),
            ("9999 8888 7777\n100000000000000", 2),
            ("10000 10000 10000\n1000000000000000", 2),
            ("17 43 59\n999999999999999", 2),
        ],
    },
    # =========================================================================
    # NHÓM 4: ĐẾM TỔ HỢP (DT053 .. DT059)
    # =========================================================================
    # 22. DT053
    {
        "id": "DT053",
        "title": "Đếm cách chọn ban cán sự lớp gồm 3 chức vụ",
        "filename": "CHONBANCLOP.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới, lớp 5B Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê tổ chức "
            "bầu chọn ban cán sự lớp mới gồm đúng ba vị trí phân công rõ ràng: lớp trưởng, lớp "
            "phó học tập và lớp phó văn thể. Toàn lớp hiện có N bạn học sinh chăm ngoan và cô "
            "chủ nhiệm quy định mỗi bạn chỉ đảm nhận tối đa một chức vụ để mọi người đều có cơ "
            "hội rèn luyện. Bạn Phương Nhi tò mò muốn đếm xem cả lớp có bao nhiêu cách lập ra "
            "một ban cán sự như vậy."
        ),
        "requirement": (
            "Cho số nguyên dương N là sĩ số của một lớp học. Hãy đếm số cách chọn 3 bạn khác nhau "
            "để giữ 3 chức vụ phân biệt: lớp trưởng, lớp phó học tập và lớp phó văn thể."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng số cách chọn ban cán sự thỏa mãn.",
        "constraints": "3 <= N <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 50.",
            "Subtest 2 (60%): 3 <= N <= 1 000.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Chọn lớp trưởng có 4 cách, sau đó chọn lớp phó học tập trong 3 bạn còn lại có 3 cách, "
                    "và cuối cùng có 2 cách chọn lớp phó văn thể. Theo quy tắc nhân ta có 4 * 3 * 2 = 24 cách."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Với 6 học sinh, số lựa chọn lần lượt cho ba chức vụ là 6, 5 và 4. "
                    "Nhân ba số này lại ta thu được 6 * 5 * 4 = 120 cách lập ban cán sự."
                ),
            },
        ],
        "steps": [
            "Áp dụng quy tắc nhân cho 3 bước chọn liên tiếp không hoàn lại.",
            "Bước 1 chọn lớp trưởng có N cách; bước 2 chọn lớp phó học tập có N - 1 cách; bước 3 chọn lớp phó văn thể có N - 2 cách.",
            "Tính tích N * (N - 1) * (N - 2) và in kết quả.",
        ],
        "solution": (
            "# Áp dụng quy tắc nhân cho 3 vị trí phân biệt không lặp học sinh\n"
            "n = int(input())\n"
            "so_cach = n * (n - 1) * (n - 2)\n"
            "print(so_cach)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("4", 1),
            ("6", 1),
            ("50", 1),
            ("51", 2),
            ("100", 2),
            ("250", 2),
            ("500", 2),
            ("789", 2),
            ("1000", 2),
        ],
    },
    # 23. DT054
    {
        "id": "DT054",
        "title": "Đếm số 4 chữ số đầu cuối giống nhau tổng giữa chẵn",
        "filename": "SO4CSDAUCUOI.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong hội chợ sách mùa thu ở phường An Hải, gian hàng thiếu nhi của Trường Tiểu học "
            "Nguyễn Văn Thoại phát vé số trúng thưởng đánh số liên tiếp từ 1000 đến N. Ban tổ chức "
            "chọn ra các tấm vé đẹp để tặng huy hiệu lưu niệm: đó là những vé mang số có chữ số "
            "hàng nghìn giống hệt chữ số hàng đơn vị, đồng thời tổng hai chữ số ở giữa (hàng trăm "
            "cộng hàng chục) phải là một số chẵn. Bạn Quang Vinh cần đếm chính xác có bao nhiêu "
            "tấm vé đẹp trong cả đợt phát hành."
        ),
        "requirement": (
            "Cho số nguyên N có bốn chữ số. Hãy đếm số lượng số nguyên trong đoạn [1000, N] có "
            "chữ số hàng nghìn bằng chữ số hàng đơn vị và tổng chữ số hàng trăm với hàng chục là số chẵn."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên N.",
        "outputDesc": "In ra một số nguyên là số lượng số có 4 chữ số thỏa mãn điều kiện.",
        "constraints": "1 000 <= N <= 9 999.",
        "subtests": [
            "Subtest 1 (40%): 1 000 <= N <= 2 000.",
            "Subtest 2 (60%): 1 000 <= N <= 9 999.",
        ],
        "examples": [
            {
                "input": "1050",
                "explanation": (
                    "Từ 1000 đến 1050, các số có chữ số đầu và cuối đều là 1 gồm 1001, 1011, 1021, 1031 và 1041. "
                    "Kiểm tra tổng hai chữ số giữa chẵn ta giữ lại 1001, 1021 và 1041 nên có 3 số."
                ),
            },
            {
                "input": "1200",
                "explanation": (
                    "Với hàng trăm là 0 có 5 số (1001, 1021, 1041, 1061, 1081) và với hàng trăm là 1 có 5 số (1111, 1131, 1151, 1171, 1191). "
                    "Cộng hai nhóm lại ta thu được tổng cộng 10 số thỏa mãn."
                ),
            },
        ],
        "steps": [
            "Khởi tạo biến đếm dem = 0 và duyệt từng số x từ 1000 đến N.",
            "Tách bốn chữ số của x: nghin = x // 1000, tram = (x // 100) % 10, chuc = (x // 10) % 10, don_vi = x % 10.",
            "Nếu nghin == don_vi và (tram + chuc) % 2 == 0 thì tăng dem lên 1.",
            "Kết thúc vòng lặp, in ra giá trị dem.",
        ],
        "solution": (
            "# Duyệt từng số trong [1000, N], tách 4 chữ số để kiểm tra hai điều kiện\n"
            "n = int(input())\n"
            "dem = 0\n"
            "for x in range(1000, n + 1):\n"
            "    nghin = x // 1000\n"
            "    tram = (x // 100) % 10\n"
            "    chuc = (x // 10) % 10\n"
            "    don_vi = x % 10\n"
            "    if nghin == don_vi and (tram + chuc) % 2 == 0:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1000", 1),
            ("1050", 1),
            ("1200", 1),
            ("2000", 1),
            ("2500", 2),
            ("4321", 2),
            ("5555", 2),
            ("7890", 2),
            ("9900", 2),
            ("9999", 2),
        ],
    },
    # 24. DT055
    {
        "id": "DT055",
        "title": "Đếm bộ ba số nguyên dương có tích bằng N",
        "filename": "TICHBASON.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong giờ thực hành xếp khối gỗ lập phương đơn vị ở Trường Tiểu học Huỳnh Ngọc Huệ "
            "thuộc phường Hòa Xuân, thầy giáo phát cho mỗi đội đúng N khối lập phương nhỏ cạnh "
            "1 xăng ti mét. Nhiệm vụ của các em là ghép khít toàn bộ N khối đó thành một hình "
            "hộp chữ nhật đặc có ba kích thước nguyên dương a <= b <= c sao cho a * b * c = N. "
            "Bạn Duy Khánh muốn đếm xem với số khối N cho trước có bao nhiêu kiểu kích thước "
            "hình hộp khác nhau."
        ),
        "requirement": (
            "Cho số nguyên dương N. Hãy đếm số bộ ba số nguyên dương (a, b, c) thỏa mãn "
            "1 <= a <= b <= c và a * b * c = N."
        ),
        "inputDesc": "Gồm một dòng chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số bộ ba (a, b, c) thỏa mãn yêu cầu.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Các cách phân tích 12 thành tích ba số nguyên dương không giảm gồm (1, 1, 12), (1, 2, 6), (1, 3, 4) và (2, 2, 3). "
                    "Đếm đủ tất cả ta có 4 bộ ba hợp lệ."
                ),
            },
            {
                "input": "8",
                "explanation": (
                    "Số 8 có ba cách viết dạng a * b * c với a <= b <= c là (1, 1, 8), (1, 2, 4) và (2, 2, 2). "
                    "Do đó số lượng bộ ba cần tìm bằng 3."
                ),
            },
        ],
        "steps": [
            "Vì a <= b <= c và a * b * c = N nên ta luôn có a^3 <= N; duyệt a tăng dần từ 1 khi a * a * a <= N.",
            "Chỉ xét những giá trị a là ước của N, khi đó tích còn lại là con_lai = N // a và ta cần b * c = con_lai với a <= b <= c.",
            "Duyệt b từ a tăng dần trong khi b * b <= con_lai; mỗi khi con_lai chia hết cho b ta có đúng một giá trị c = con_lai // b >= b nên tăng biến đếm thêm 1.",
            "Kết thúc hai vòng lặp, in biến đếm kết quả.",
        ],
        "solution": (
            "# Duyệt a tới căn bậc ba của N và duyệt b từ a tới căn bậc hai của N//a\n"
            "n = int(input())\n"
            "dem = 0\n"
            "a = 1\n"
            "while a * a * a <= n:\n"
            "    if n % a == 0:\n"
            "        con_lai = n // a\n"
            "        b = a\n"
            "        while b * b <= con_lai:\n"
            "            if con_lai % b == 0:\n"
            "                dem += 1\n"
            "            b += 1\n"
            "    a += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("8", 1),
            ("12", 1),
            ("360", 1),
            ("1000", 2),
            ("7560", 2),
            ("32768", 2),
            ("65520", 2),
            ("99991", 2),
            ("100000", 2),
        ],
    },
    # 25. DT056
    {
        "id": "DT056",
        "title": "Đếm cách thỏ nhảy tránh các ô chia hết cho K",
        "filename": "NHAYTRANHOK.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sân chơi vận động của Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê kẻ một hàng bậc đá "
            "đánh số từ 0 đến N nối từ bờ suối lên bãi cỏ. Chú thỏ bông trong trò chơi xuất "
            "phát ở ô số 0 và mỗi bước có thể bật nhảy tiến lên 1, 2 hoặc 3 ô, nhưng không được "
            "phép đặt chân xuống những ô mang số dương chia hết cho K vì có vũng nước nhỏ. Đề "
            "bài bảo đảm ô đích N luôn khô ráo, và bạn Gia Bảo muốn đếm số cách nhảy tới ô N "
            "chia lấy dư cho 1000000007."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (K >= 2 và N không chia hết cho K). Xuất phát từ ô 0, "
            "mỗi bước được nhảy tiến 1, 2 hoặc 3 ô và không được dừng ở ô i (1 <= i <= N) chia hết "
            "cho K. Hãy đếm số cách đi tới ô N chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số cách nhảy tới ô N chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^5; 2 <= K <= 10^5; N không chia hết cho K.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 2 <= K <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 2 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 3",
                "explanation": (
                    "Ô số 3 bị cấm nên số cách đến các ô lần lượt là ô 0 có 1, ô 1 có 1, ô 2 có 2, ô 3 có 0. "
                    "Từ đó ô 4 nhận 0 + 2 + 1 = 3 cách và ô 5 nhận 3 + 0 + 2 = 5 cách."
                ),
            },
            {
                "input": "5 2",
                "explanation": (
                    "Các ô chẵn 2 và 4 đều bị cấm nên thỏ chỉ đi qua các ô lẻ 1, 3 và 5. "
                    "Hai hành trình hợp lệ duy nhất là 0 -> 1 -> 3 -> 5 và 0 -> 3 -> 5, gồm 2 cách."
                ),
            },
        ],
        "steps": [
            "Gọi dp[i] là số cách nhảy từ ô 0 tới ô i (chia dư 10^9 + 7), khởi tạo dp[0] = 1.",
            "Với mỗi ô i từ 1 đến N: nếu i chia hết cho K thì dp[i] = 0, ngược lại dp[i] bằng tổng số cách của 3 ô liền trước chia dư 10^9 + 7.",
            "Để tiết kiệm bộ nhớ, chỉ cần giữ 3 biến d3, d2, d1 lưu giá trị của 3 ô gần nhất rồi dịch chuyển sau mỗi bước.",
            "Sau vòng lặp, giá trị d1 chính là số cách nhảy tới ô N cần in.",
        ],
        "solution": (
            "# Quy hoạch động dùng 3 biến nhớ trượt, đặt số cách bằng 0 tại các ô chia hết cho K\n"
            "n, k = map(int, input().split())\n"
            "mod = 1000000007\n"
            "d3 = 0\n"
            "d2 = 0\n"
            "d1 = 1\n"
            "for i in range(1, n + 1):\n"
            "    if i % k == 0:\n"
            "        cur = 0\n"
            "    else:\n"
            "        cur = (d1 + d2 + d3) % mod\n"
            "    d3 = d2\n"
            "    d2 = d1\n"
            "    d1 = cur\n"
            "print(d1)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3", 1),
            ("5 2", 1),
            ("1 2", 1),
            ("19 4", 1),
            ("50 3", 2),
            ("100 7", 2),
            ("1000 5", 2),
            ("12345 10", 2),
            ("50000 3", 2),
            ("100000 99999", 2),
        ],
    },
    # 26. DT057
    {
        "id": "DT057",
        "title": "Đếm cặp phần tử có tích chia hết cho 10",
        "filename": "CAPTICHCHIA10.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt ngoại khóa tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo phát cho N bạn học sinh mỗi bạn một tấm thẻ mang số nguyên dương từ a_1 "
            "đến a_N. Khi ghép hai bạn bất kỳ ở hai vị trí khác nhau thành một đôi, cặp đôi ấy "
            "sẽ ghi điểm thưởng nếu tích hai con số trên thẻ của họ chia hết cho 10. Bạn Thanh "
            "Hằng muốn đếm nhanh tổng số cặp vị trí ghép được điểm thưởng trong toàn bộ dãy thẻ."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Hãy đếm số cặp chỉ số (i, j) với "
            "1 <= i < j <= N sao cho tích a_i * a_j chia hết cho 10."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., "
            "a_N cách nhau bằng dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là số cặp chỉ số có tích chia hết cho 10.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n2 5 10 3 4",
                "explanation": (
                    "Số 10 ghép với bốn số còn lại tạo ra 4 cặp có tích chia hết cho 10. "
                    "Ngoài ra số 5 ghép với hai số chẵn 2 và 4 tạo thêm 2 cặp nữa nên tổng cộng có 6 cặp."
                ),
            },
            {
                "input": "4\n10 15 6 7",
                "explanation": (
                    "Số 10 ghép với ba số còn lại tạo ra 3 cặp có tích chia hết cho 10. "
                    "Ngoài ra số 15 ghép với số chẵn 6 cho tích bằng 90 cũng chia hết cho 10, tổng cộng có 4 cặp."
                ),
            },
        ],
        "steps": [
            "Phân loại N số thành các nhóm rời nhau: c10 (chia hết cho 10), c2 (chẵn nhưng không chia hết cho 5), c5 (chia hết cho 5 nhưng lẻ) và nhóm còn lại.",
            "Tích hai số chia hết cho 10 khi và chỉ khi có ít nhất một số thuộc nhóm c10, hoặc một số thuộc nhóm c2 ghép với một số thuộc nhóm c5.",
            "Số cặp dùng ít nhất một số nhóm c10 là c10 * (c10 - 1) // 2 + c10 * (N - c10).",
            "Cộng thêm c2 * c5 cặp giữa hai nhóm c2 và c5 rồi in kết quả tổng.",
        ],
        "solution": (
            "# Phân chia dãy thành 4 nhóm theo tính chia hết cho 2 và 5 rồi đếm tổ hợp trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "c10 = 0\n"
            "c2 = 0\n"
            "c5 = 0\n"
            "for x in a:\n"
            "    if x % 10 == 0:\n"
            "        c10 += 1\n"
            "    elif x % 2 == 0:\n"
            "        c2 += 1\n"
            "    elif x % 5 == 0:\n"
            "        c5 += 1\n"
            "kq = c10 * (c10 - 1) // 2 + c10 * (n - c10) + c2 * c5\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2 5 10 3 4", 1),
            ("4\n10 15 6 7", 1),
            ("3\n1 3 7", 1),
            ("200\n" + " ".join(["2", "5", "10", "3", "7"] * 40), 1),
            ("2000\n" + " ".join(["4", "15", "20", "9"] * 500), 2),
            ("5000\n" + " ".join(["10"] * 5000), 2),
            ("10000\n" + " ".join(["2", "4", "5", "15", "1"] * 2000), 2),
            ("20000\n" + " ".join(["3", "7", "11", "13"] * 5000), 2),
            ("50000\n" + " ".join(["1000000", "999995", "999998", "999997", "10"] * 10000), 2),
            ("100000\n" + " ".join(["2", "5", "10", "3", "6", "15", "7", "20", "1", "8"] * 10000), 2),
        ],
    },
    # 27. DT058
    {
        "id": "DT058",
        "title": "Đếm cặp có thứ tự có tổng chia hết cho K",
        "filename": "CAPTONGCHIAK_N.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Giờ ra chơi tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, hai bạn "
            "Hải Đăng và Minh Khang chơi trò bốc hai lượt số độc lập từ hộp bi đánh số 1 đến N. "
            "Lượt thứ nhất bốc số a, bỏ bi lại vào hộp rồi lượt thứ hai bốc số b sao cho thứ tự "
            "cặp (a, b) được phân biệt rõ ràng. Cả hai sẽ nhận sao thưởng nếu tổng a + b chia "
            "hết cho K, và hai bạn muốn tính nhanh tổng số cặp (a, b) thắng cuộc ngay cả khi "
            "N và K lên đến một tỷ."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Hãy đếm số cặp số nguyên có thứ tự (a, b) thỏa mãn "
            "1 <= a <= N, 1 <= b <= N và tổng (a + b) chia hết cho K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số cặp có thứ tự (a, b) thỏa mãn yêu cầu.",
        "constraints": "1 <= N, K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 500.",
            "Subtest 2 (60%): 1 <= N, K <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 3",
                "explanation": (
                    "Trong đoạn từ 1 đến 5, các cặp (a, b) có tổng chia hết cho 3 là (1, 2), (1, 5), (2, 1), (2, 4), (3, 3), (4, 2), (4, 5), (5, 1) và (5, 4). "
                    "Đếm đủ toàn bộ ta có 9 cặp có thứ tự."
                ),
            },
            {
                "input": "4 3",
                "explanation": (
                    "Với N = 4 và K = 3, chỉ có năm cặp thỏa mãn là (1, 2), (2, 1), (3, 3), (2, 4) và (4, 2). "
                    "Tổng cộng ta thu được 5 cặp có thứ tự."
                ),
            },
        ],
        "steps": [
            "Đặt q = N // K và r = N % K; trong đoạn [1, N] có đúng q số chia K dư 0, (q + 1) số cho mỗi số dư từ 1 đến r, và q số cho mỗi số dư từ r + 1 đến K - 1.",
            "Cặp số dư (0, 0) tạo ra q * q cặp; mỗi số dư x từ 1 đến K - 1 ghép với số dư bù (K - x).",
            "Đếm số giá trị x trong [1, K - 1] sao cho cả x và K - x đều <= r: nếu 2 * r >= K thì c2 = 2 * r - K + 1, ngược lại c2 = 0.",
            "Khi đó có c1 = 2 * (r - c2) số dư có đúng một phía <= r và c0 = (K - 1) - c2 - c1 số dư có cả hai phía > r; cộng các tích lại thu được kết quả trong O(1).",
        ],
        "solution": (
            "# Nhóm các số từ 1 đến N theo số dư chia K rồi đếm ghép cặp số dư bù trong O(1)\n"
            "n, k = map(int, input().split())\n"
            "q = n // k\n"
            "r = n % k\n"
            "if 2 * r >= k:\n"
            "    c2 = 2 * r - k + 1\n"
            "else:\n"
            "    c2 = 0\n"
            "c1 = 2 * (r - c2)\n"
            "c0 = (k - 1) - c2 - c1\n"
            "kq = q * q + c2 * (q + 1) * (q + 1) + c1 * (q + 1) * q + c0 * q * q\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 3", 1),
            ("4 3", 1),
            ("2 5", 1),
            ("500 37", 1),
            ("1000 1", 2),
            ("10000 777", 2),
            ("123456 9999", 2),
            ("10000000 12345", 2),
            ("999999999 1000000000", 2),
            ("1000000000 999999937", 2),
        ],
    },
    # 28. DT059
    {
        "id": "DT059",
        "title": "Đếm số tam giác tạo từ điểm trên hai đường song song",
        "filename": "TAMGIAC2DUONG.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi học hình học trực quan tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "cô giáo căng hai sợi dây thẳng song song nhau trên bảng gỗ rồi gắn A chiếc đinh phân "
            "biệt trên sợi dây thứ nhất và B chiếc đinh phân biệt trên sợi dây thứ hai. Các nhóm "
            "học sinh dùng dây chun nối ba chiếc đinh bất kỳ để tạo thành các hình tam giác có ba "
            "đỉnh không thẳng hàng. Bạn Quỳnh Anh muốn tính số tam giác tạo được, chia lấy dư cho "
            "1000000007 khi A và B rất lớn."
        ),
        "requirement": (
            "Trên hai đường thẳng song song có A điểm phân biệt ở đường thứ nhất và B điểm phân "
            "biệt ở đường thứ hai. Hãy đếm số tam giác tạo thành từ 3 điểm trong tổng số A + B "
            "điểm đó, in kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số tam giác tạo được chia lấy dư cho 10^9 + 7.",
        "constraints": "2 <= A, B <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B <= 100.",
            "Subtest 2 (60%): 2 <= A, B <= 10^7.",
        ],
        "examples": [
            {
                "input": "3 2",
                "explanation": (
                    "Chọn 2 điểm trên đường thứ nhất và 1 điểm trên đường thứ hai có 3 * 2 // 2 * 2 = 6 tam giác. "
                    "Chọn 1 điểm trên đường thứ nhất và 2 điểm trên đường thứ hai có 3 * (2 * 1 // 2) = 3 tam giác, cộng lại bằng 9 tam giác."
                ),
            },
            {
                "input": "4 3",
                "explanation": (
                    "Trường hợp lấy 2 điểm ở đường thứ nhất và 1 điểm ở đường thứ hai cho 6 * 3 = 18 tam giác. "
                    "Trường hợp lấy 1 điểm ở đường thứ nhất và 2 điểm ở đường thứ hai cho 4 * 3 = 12 tam giác, tổng cộng 30 tam giác."
                ),
            },
        ],
        "steps": [
            "Để ba điểm không thẳng hàng, không thể chọn cả 3 điểm trên cùng một đường thẳng nên chỉ có hai trường hợp hợp lệ.",
            "Trường hợp 1 chọn 2 điểm trên đường thứ nhất và 1 điểm trên đường thứ hai: có A * (A - 1) // 2 * B tam giác.",
            "Trường hợp 2 chọn 1 điểm trên đường thứ nhất và 2 điểm trên đường thứ hai: có B * (B - 1) // 2 * A tam giác.",
            "Cộng hai trường hợp lại rồi chia lấy dư cho 1000000007 và in kết quả.",
        ],
        "solution": (
            "# Đếm số tam giác theo 2 trường hợp: 2 đỉnh ở đường 1 hoặc 2 đỉnh ở đường 2\n"
            "a, b = map(int, input().split())\n"
            "mod = 1000000007\n"
            "th1 = a * (a - 1) // 2 * b\n"
            "th2 = b * (b - 1) // 2 * a\n"
            "print((th1 + th2) % mod)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 2", 1),
            ("4 3", 1),
            ("2 2", 1),
            ("100 100", 1),
            ("1000 500", 2),
            ("12345 67890", 2),
            ("100000 100000", 2),
            ("1234567 7654321", 2),
            ("9999999 9999998", 2),
            ("10000000 10000000", 2),
        ],
    },
]
