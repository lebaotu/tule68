# -*- coding: utf-8 -*-
"""
Đợt 11b: 28 bài gốc mới cho ngân hàng Tin học trẻ Bảng A (Python)
Gồm 4 chuyên đề (7 bài/chuyên đề):
- day-so: DS060..DS066
- chu-ky: CK060..CK066
- thoi-gian: TG060..TG066
- dem-to-hop: DT060..DT066
"""

PROBLEMS = [
    # =========================================================================
    # NHÓM 1: DÃY SỐ (DS060 .. DS066)
    # =========================================================================
    # 1. DS060
    {
        "id": "DS060",
        "title": "Tổng các số không chia hết cho 2 và 3",
        "filename": "TONGKHONGCHIA23.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều thứ năm tại thư viện Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cô giáo tổ chức "
            "trò chơi nhặt thẻ số cho học sinh khối năm. Trên bàn xếp ngay ngắn N tấm thẻ ghi lần lượt "
            "các số nguyên dương từ 1 đến N. Bạn Bảo Ngọc nhận thử thách lọc bỏ toàn bộ thẻ mang số "
            "chia hết cho 2 hoặc chia hết cho 3, sau đó cộng dồn giá trị của những tấm thẻ còn giữ lại. "
            "Khi số lượng thẻ lên đến hàng trăm nghìn, Bảo Ngọc muốn tìm ra tổng chính xác trong chớp mắt "
            "mà không cần cộng tay từng thẻ một."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng tất cả các số nguyên dương không vượt quá N sao cho số đó "
            "không chia hết cho 2 và cũng không chia hết cho 3."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là tổng các số thỏa mãn điều kiện.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Trong các số từ 1 đến 10, những số không chia hết cho 2 và không chia hết cho 3 gồm 1, 5 và 7. "
                    "Cộng ba số này lại ta thu được 1 + 5 + 7 = 13."
                ),
            },
            {
                "input": "15",
                "explanation": (
                    "Từ 1 đến 15 có năm số thỏa mãn điều kiện là 1, 5, 7, 11 và 13. "
                    "Tổng của năm số đó bằng 1 + 5 + 7 + 11 + 13 = 37."
                ),
            },
        ],
        "steps": [
            "Tính tổng tất cả các số từ 1 đến N theo công thức tong_all = N * (N + 1) // 2.",
            "Tính tổng các bội của 2, các bội của 3 và các bội của 6 không vượt quá N bằng công thức cấp số cộng.",
            "Áp dụng nguyên lý bù trừ: trừ đi tổng bội của 2 và tổng bội của 3, rồi cộng lại tổng bội của 6 vì các bội của 6 đã bị trừ hai lần.",
            "In ra kết quả cuối cùng.",
        ],
        "solution": (
            "# Dùng nguyên lý bù trừ: tổng 1..N trừ bội của 2, trừ bội của 3, cộng lại bội của 6\n"
            "n = int(input())\n"
            "tong_all = n * (n + 1) // 2\n"
            "c2 = n // 2\n"
            "tong2 = 2 * c2 * (c2 + 1) // 2\n"
            "c3 = n // 3\n"
            "tong3 = 3 * c3 * (c3 + 1) // 2\n"
            "c6 = n // 6\n"
            "tong6 = 6 * c6 * (c6 + 1) // 2\n"
            "print(tong_all - tong2 - tong3 + tong6)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("10", 1),
            ("15", 1),
            ("1000", 1),
            ("1001", 2),
            ("6000", 2),
            ("12345", 2),
            ("250000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },
    # 2. DS061
    {
        "id": "DS061",
        "title": "Số hạng và tổng dãy tích hai số liên tiếp",
        "filename": "DAYTICHKKE.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ sinh hoạt toán học tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "thầy giáo viết lên bảng dãy số tăng đều rất đẹp: 2, 6, 12, 20, 30, ... Bạn Minh Quân "
            "nhanh mắt phát hiện số đứng ở vị trí thứ k luôn bằng tích k nhân với k cộng 1. Thầy đặt "
            "ra thử thách nhỏ cho cả nhóm: với một vị trí N cho trước, làm sao biết ngay giá trị số "
            "hạng thứ N đồng thời tính được tổng của N số hạng đầu tiên?"
        ),
        "requirement": (
            "Xét dãy số 2, 6, 12, 20, 30, ... có số hạng thứ k là k * (k + 1). Cho số nguyên dương N, "
            "tính số hạng thứ N và tổng N số hạng đầu tiên của dãy."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số hạng thứ N và tổng N số hạng đầu tiên.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "3",
                "explanation": (
                    "Ba số hạng đầu của dãy là 1*2 = 2, 2*3 = 6 và 3*4 = 12. "
                    "Số hạng thứ 3 bằng 12 và tổng ba số hạng đầu bằng 2 + 6 + 12 = 20."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Năm số hạng đầu lần lượt là 2, 6, 12, 20 và 30. "
                    "Số hạng thứ 5 là 5 * 6 = 30, còn tổng năm số hạng đầu là 2 + 6 + 12 + 20 + 30 = 70."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N từ đầu vào.",
            "Tính trực tiếp số hạng thứ N bằng công thức so_hang = N * (N + 1).",
            "Áp dụng công thức rút gọn tổng dãy tích liên tiếp: tong = N * (N + 1) * (N + 2) // 3.",
            "In hai giá trị so_hang và tong trên cùng một dòng cách nhau một dấu cách.",
        ],
        "solution": (
            "# Áp dụng công thức trực tiếp cho số hạng thứ N và tổng N số hạng đầu\n"
            "n = int(input())\n"
            "so_hang = n * (n + 1)\n"
            "tong = n * (n + 1) * (n + 2) // 3\n"
            "print(so_hang, tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("3", 1),
            ("5", 1),
            ("1000", 1),
            ("1001", 2),
            ("2500", 2),
            ("10000", 2),
            ("45678", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },
    # 3. DS062
    {
        "id": "DS062",
        "title": "Số hạng thứ N của dãy truy hồi hệ số 3 và 2",
        "filename": "TRUYHOI32.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần này, câu lạc bộ Tin học trẻ tại phường Sơn Trà tổ chức buổi giao lưu giải đố "
            "dãy số cho các bạn tiểu học. Bạn Hoàng Nam sáng tác một quy luật nuôi điểm cho nhân vật "
            "trong trò chơi: ngày thứ nhất có 1 điểm, ngày thứ hai có 2 điểm, từ ngày thứ ba trở đi "
            "số điểm bằng ba lần ngày liền trước cộng hai lần ngày trước nữa. Để màn hình không bị tràn "
            "chữ số khi chơi tới ngày thứ N, trò chơi chỉ lưu số dư khi chia cho 1000000007. Số điểm "
            "hiển thị ở ngày thứ N sẽ là bao nhiêu?"
        ),
        "requirement": (
            "Cho dãy số xác định bởi a_1 = 1, a_2 = 2 và a_k = (3 * a_{k-1} + 2 * a_{k-2}) mod (10^9 + 7) "
            "với mọi k >= 3. Tính giá trị a_N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là giá trị của a_N.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 25.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Bắt đầu từ a_1 = 1 và a_2 = 2, ta tính được a_3 = 3 * 2 + 2 * 1 = 8. "
                    "Tiếp theo a_4 = 3 * 8 + 2 * 2 = 28, nhỏ hơn 1000000007 nên số dư là 28."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Dùng hai giá trị vừa tìm được là a_3 = 8 và a_4 = 28, ta có a_5 = 3 * 28 + 2 * 8 = 100. "
                    "Chia 100 cho 1000000007 vẫn cho số dư bằng 100."
                ),
            },
        ],
        "steps": [
            "Khởi tạo hằng số mod = 1000000007 và danh sách a = [0, 1, 2] lưu sẵn a_1 = 1 và a_2 = 2.",
            "Dùng vòng lặp cho k chạy từ 3 đến N, ở mỗi bước tính số hạng mới bằng (3 * a[k - 1] + 2 * a[k - 2]) % mod.",
            "Thêm số hạng mới vào cuối danh sách a để phục vụ cho các bước tiếp theo.",
            "Sau vòng lặp, in trực tiếp giá trị a[N].",
        ],
        "solution": (
            "# Lưu các số hạng của dãy vào danh sách và tính dần theo công thức truy hồi modulo 10^9 + 7\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "a = [0, 1, 2]\n"
            "for k in range(3, n + 1):\n"
            "    a.append((3 * a[k - 1] + 2 * a[k - 2]) % mod)\n"
            "print(a[n])"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("4", 1),
            ("25", 1),
            ("26", 2),
            ("100", 2),
            ("1000", 2),
            ("25000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },
    # 4. DS063
    {
        "id": "DS063",
        "title": "Kiểm tra số lục giác",
        "filename": "SOLUCGIAC.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trong sân trường rợp bóng phượng ở phường An Hải, bạn Thảo Vy dùng các viên sỏi tròn xếp "
            "thành những hình lục giác đồng tâm mở rộng dần từng vòng. Vòng đầu tiên chỉ gồm 1 viên, "
            "ghép thêm vòng thứ hai có tất cả 6 viên, đến vòng thứ ba tổng số viên lên 15, rồi 28, 45 "
            "và tổng quát sau k vòng có đúng k * (2 * k - 1) viên sỏi. Nhìn giỏ sỏi đang có đúng N viên, "
            "Thảo Vy thắc mắc liệu số sỏi ấy có xếp trọn vẹn thành một hình lục giác hoàn chỉnh hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Kiểm tra xem có tồn tại số nguyên dương k sao cho N = k * (2 * k - 1) "
            "hay không; in YES nếu có và NO nếu không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In YES nếu N là số lục giác, ngược lại in NO.",
        "constraints": "1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "15",
                "explanation": (
                    "Thay k = 3 vào công thức k * (2 * k - 1) ta được 3 * 5 = 15 khớp đúng với 15. "
                    "Do đó 15 là một số lục giác và chương trình in YES."
                ),
            },
            {
                "input": "20",
                "explanation": (
                    "Số lục giác thứ 3 bằng 15 còn số lục giác thứ 4 bằng 4 * 7 = 28. "
                    "Vì 20 nằm kẹt giữa 15 và 28 nên không tồn tại k nguyên dương phù hợp, ta in NO."
                ),
            },
        ],
        "steps": [
            "Biến đổi phương trình k * (2 * k - 1) = N thành (4 * k - 1)^2 = 8 * N + 1.",
            "Tính giá trị d = 8 * N + 1 và tìm căn bậc hai nguyên r gần nhất của d bằng phép lũy thừa 0.5 kèm bước tinh chỉnh để tránh sai số.",
            "Kiểm tra đồng thời r * r == d và (r + 1) chia hết cho 4, khi đó k = (r + 1) // 4.",
            "Xác nhận lại k * (2 * k - 1) == N để in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Từ k*(2*k - 1) = N suy ra (4*k - 1)^2 = 8*N + 1 rồi kiểm tra số chính phương\n"
            "n = int(input())\n"
            "d = 8 * n + 1\n"
            "r = int(d ** 0.5)\n"
            "while r * r < d:\n"
            "    r += 1\n"
            "while r * r > d:\n"
            "    r -= 1\n"
            "if r * r == d and (r + 1) % 4 == 0:\n"
            "    k = (r + 1) // 4\n"
            "    if k * (2 * k - 1) == n:\n"
            "        print('YES')\n"
            "    else:\n"
            "        print('NO')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("15", 1),
            ("20", 1),
            ("946", 1),
            ("1035", 2),
            ("1036", 2),
            ("499500", 2),
            ("500000", 2),
            ("998991", 2),
            ("1000000", 2),
        ],
    },
    # 5. DS064
    {
        "id": "DS064",
        "title": "Tổng lập phương N số chẵn dương đầu tiên",
        "filename": "TONGLAPCHAN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Ở phòng học STEM của Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, bạn Đức Anh được "
            "giao bộ mô hình gồm N khối lập phương nhựa rỗng có độ dài cạnh lần lượt là 2, 4, 6, ..., 2*N "
            "xăng-ti-mét. Khi đổ nước vào từng khối để đo thể tích, tổng thể tích toàn bộ N khối lập "
            "phương chính là 2^3 + 4^3 + ... + (2*N)^3. Với giá trị N khổng lồ lên tới một nghìn tỷ, "
            "Đức Anh cần tìm nhanh phần dư của tổng lập phương này khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N. Tính tổng lập phương N số chẵn dương đầu tiên: "
            "2^3 + 4^3 + ... + (2*N)^3, lấy phần dư khi chia cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là kết quả tổng chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Hai số chẵn dương đầu tiên là 2 và 4 có lập phương lần lượt bằng 8 và 64. "
                    "Tổng của chúng là 8 + 64 = 72, chia cho 1000000007 được số dư là 72."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Ba số chẵn dương đầu tiên là 2, 4 và 6 với các lập phương bằng 8, 64 và 216. "
                    "Cộng lại ta thu được 8 + 64 + 216 = 288."
                ),
            },
        ],
        "steps": [
            "Nhận xét mỗi số hạng (2 * k)^3 = 8 * k^3 nên có thể đặt thừa số chung 8 ra ngoài tổng.",
            "Áp dụng đẳng thức quen thuộc 1^3 + 2^3 + ... + N^3 = (N * (N + 1) // 2)^2.",
            "Tính s = (N * (N + 1) // 2) % 1000000007 trước khi bình phương để phép nhân luôn gọn nhanh.",
            "Tính kết quả cuối (8 * s * s) % 1000000007 và in ra màn hình.",
        ],
        "solution": (
            "# Đặt thừa số 2^3 = 8 ra ngoài rồi áp dụng công thức tổng lập phương các số từ 1 đến N\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "s = (n * (n + 1) // 2) % mod\n"
            "kq = (8 * s * s) % mod\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("1000", 1),
            ("1001", 2),
            ("100000", 2),
            ("100000000", 2),
            ("12345678901", 2),
            ("999999999999", 2),
            ("1000000000000", 2),
        ],
    },
    # 6. DS065
    {
        "id": "DS065",
        "title": "Tìm K nhỏ nhất để tổng từ 1 đến K đạt N",
        "filename": "TIMKTONGDATN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong đợt phát động phong trào đọc sách tại phường Liên Chiểu, bạn Gia Bảo lập kế hoạch "
            "tích lũy điểm thưởng mỗi ngày: ngày đầu tiên đạt 1 điểm, ngày thứ hai đạt 2 điểm, cứ thế "
            "ngày thứ k tăng lên đúng k điểm. Gia Bảo đặt mục tiêu tổng số điểm cộng dồn phải đạt ít nhất "
            "N điểm mới đủ đổi phần quà đặc biệt ở thư viện. Với mục tiêu N có thể lên tới 10^15, "
            "Gia Bảo cần ít nhất bao nhiêu ngày để hoàn thành kế hoạch?"
        ),
        "requirement": (
            "Cho số nguyên dương N. Tìm số nguyên dương K nhỏ nhất sao cho tổng 1 + 2 + ... + K >= N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên dương là giá trị K nhỏ nhất tìm được.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "10",
                "explanation": (
                    "Tổng các số từ 1 đến 3 mới đạt 6, chưa đủ 10. "
                    "Khi cộng thêm 4, tổng 1 + 2 + 3 + 4 = 10 vừa chạm mốc 10 nên K nhỏ nhất là 4."
                ),
            },
            {
                "input": "11",
                "explanation": (
                    "Với K = 4 tổng bằng 10 vẫn nhỏ hơn 11, còn với K = 5 tổng đạt 1 + 2 + 3 + 4 + 5 = 15 >= 11. "
                    "Vì vậy giá trị K nhỏ nhất thỏa mãn là 5."
                ),
            },
        ],
        "steps": [
            "Nhận xét tổng S(K) = K * (K + 1) // 2 tăng dần đều theo K nên có thể dùng tìm kiếm nhị phân.",
            "Khởi tạo khoảng tìm kiếm với trai = 1 và phai = 200000000 (vì S(2*10^8) > 10^15).",
            "Mỗi bước lấy giua = (trai + phai) // 2; nếu giua * (giua + 1) // 2 >= N thì thu hẹp phai = giua, ngược lại đẩy trai = giua + 1.",
            "Khi trai == phai, vòng lặp dừng và ta in ra trai.",
        ],
        "solution": (
            "# Dùng tìm kiếm nhị phân trên K để tìm giá trị nhỏ nhất có K*(K+1)//2 >= N\n"
            "n = int(input())\n"
            "trai = 1\n"
            "phai = 200000000\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * (giua + 1) // 2 >= n:\n"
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
            ("10", 1),
            ("11", 1),
            ("100000", 1),
            ("100001", 2),
            ("1000000000", 2),
            ("500000500000", 2),
            ("500000500001", 2),
            ("987654321012345", 2),
            ("1000000000000000", 2),
        ],
    },
    # 7. DS066
    {
        "id": "DS066",
        "title": "Xác định tầng và vị trí trong tháp lũy thừa 2",
        "filename": "NHOMLUYTHUA2.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trên bức tường trưng bày mô hình khoa học của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, "
            "các bạn lớp 5C dán các ô số nguyên dương liên tiếp bắt đầu từ 1 thành từng tầng ngang theo "
            "quy luật nhân đôi: tầng 1 có 1 ô là số 1, tầng 2 có 2 ô là 2 và 3, tầng 3 có 4 ô từ 4 đến 7, "
            "tổng quát tầng thứ k chứa đúng 2^(k-1) số từ trái sang phải. Với tấm thẻ mang số N rất lớn, "
            "nó nằm ở tầng thứ mấy và vị trí thứ bao nhiêu trong tầng đó?"
        ),
        "requirement": (
            "Xếp dãy số 1, 2, 3, ... vào các tầng sao cho tầng k (k >= 1) chứa 2^(k-1) số liên tiếp. "
            "Cho số nguyên dương N, tìm số thứ tự tầng k và vị trí (tính từ 1) của N trong tầng k."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số thứ tự tầng và vị trí của N trong tầng đó.",
        "constraints": "1 <= N <= 10^15.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^15.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Tầng 1 chứa số 1, tầng 2 chứa 2 và 3, tầng 3 chứa bốn số 4, 5, 6, 7. "
                    "Trong tầng 3, số 6 đứng ở vị trí thứ 3 tính từ trái sang nên đáp án là 3 3."
                ),
            },
            {
                "input": "10",
                "explanation": (
                    "Ba tầng đầu chứa tổng cộng 1 + 2 + 4 = 7 số, nên tầng 4 bắt đầu từ số 8 gồm 8, 9, 10, ..., 15. "
                    "Số 10 nằm ở tầng 4 tại vị trí 10 - 7 = 3."
                ),
            },
        ],
        "steps": [
            "Khởi tạo tang = 1, so_luong = 1 (số phần tử của tầng hiện tại) và da_qua = 0 (tổng số phần tử các tầng phía trên).",
            "Khi da_qua + so_luong < N, cộng so_luong vào da_qua, nhân đôi so_luong và tăng tang thêm 1.",
            "Vì so_luong tăng theo lũy thừa của 2 nên vòng lặp chỉ chạy tối đa khoảng 50 bước cho N <= 10^15.",
            "Khi vòng lặp kết thúc, vị trí của N trong tầng hiện tại là N - da_qua; in ra tang và vi_tri.",
        ],
        "solution": (
            "# Cộng dồn số lượng phần tử từng tầng 2^(k-1) cho đến khi chứa được N\n"
            "n = int(input())\n"
            "tang = 1\n"
            "so_luong = 1\n"
            "da_qua = 0\n"
            "while da_qua + so_luong < n:\n"
            "    da_qua += so_luong\n"
            "    so_luong *= 2\n"
            "    tang += 1\n"
            "vi_tri = n - da_qua\n"
            "print(tang, vi_tri)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("6", 1),
            ("10", 1),
            ("10000", 1),
            ("16383", 2),
            ("16384", 2),
            ("1000000000", 2),
            ("1099511627775", 2),
            ("1099511627776", 2),
            ("1000000000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 2: CHU KỲ (CK060 .. CK066)
    # =========================================================================
    # 8. CK060
    {
        "id": "CK060",
        "title": "Tra lịch môn ngoại khóa theo chu kỳ 7 ngày",
        "filename": "LICHHOC7NGAY.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Mùa hè này, nhà thiếu nhi tại phường Hòa Xuân mở trại ngoại khóa kéo dài liên tục nhiều "
            "tuần cho các bạn học sinh tiểu học. Mỗi ngày trong tuần từ Thứ Hai đến Chủ Nhật gắn cố định "
            "với một hoạt động theo thứ tự: NHAC, VE, TIN, THE, KHOA, ANH, NGHI. Biết ngày đầu tiên "
            "khai mạc trại rơi vào thứ W (quy ước từ 2 là Thứ Hai đến 8 là Chủ Nhật), bạn Quỳnh Anh "
            "muốn tra nhanh xem ngày thứ N của đợt trại các bạn sẽ tham gia môn nào."
        ),
        "requirement": (
            "Lịch hoạt động lặp lại theo 7 thứ từ Thứ Hai (2) đến Chủ Nhật (8) ứng với 7 tên: "
            "NHAC, VE, TIN, THE, KHOA, ANH, NGHI. Cho thứ W của ngày thứ 1 và số nguyên dương N, "
            "xác định tên môn của ngày thứ N."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên W và N cách nhau một dấu cách.",
        "outputDesc": "In ra đúng tên môn học (viết hoa không dấu) của ngày thứ N.",
        "constraints": "2 <= W <= 8; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= W <= 8; 1 <= N <= 100.",
            "Subtest 2 (60%): 2 <= W <= 8; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2 3",
                "explanation": (
                    "Ngày thứ 1 là Thứ Hai học NHAC, ngày thứ 2 là Thứ Ba học VE. "
                    "Sang ngày thứ 3 là Thứ Tư nên cả lớp tham gia môn TIN."
                ),
            },
            {
                "input": "6 5",
                "explanation": (
                    "Ngày thứ 1 là Thứ Sáu học KHOA, tiếp theo là ANH, NGHI, NHAC ở các ngày 2, 3, 4. "
                    "Đến ngày thứ 5 rơi vào Thứ Ba nên môn học tương ứng là VE."
                ),
            },
        ],
        "steps": [
            "Lưu danh sách 7 môn học theo đúng thứ tự từ Thứ Hai đến Chủ Nhật: ['NHAC', 'VE', 'TIN', 'THE', 'KHOA', 'ANH', 'NGHI'].",
            "Đổi thứ W (từ 2 đến 8) sang chỉ số bắt đầu từ 0 bằng phép tính (W - 2).",
            "Cộng thêm (N - 1) bước tiến ngày rồi chia lấy dư cho 7 để tìm chỉ số môn của ngày thứ N.",
            "In ra phần tử tương ứng trong danh sách môn học.",
        ],
        "solution": (
            "# Chuyển thứ W về chỉ số 0..6 rồi tiến thêm N - 1 ngày theo chu kỳ 7\n"
            "w, n = map(int, input().split())\n"
            "mon = ['NHAC', 'VE', 'TIN', 'THE', 'KHOA', 'ANH', 'NGHI']\n"
            "vi_tri = (w - 2 + n - 1) % 7\n"
            "print(mon[vi_tri])"
        ),
        "starterCode": (
            "w, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3", 1),
            ("6 5", 1),
            ("8 1", 1),
            ("5 100", 1),
            ("2 101", 2),
            ("7 700", 2),
            ("3 12345", 2),
            ("8 500000", 2),
            ("4 999999", 2),
            ("6 1000000", 2),
        ],
    },
    # 9. CK061
    {
        "id": "CK061",
        "title": "Đếm ký tự trong đoạn đầu của xâu lặp vô hạn",
        "filename": "DEMCTRONGLAP.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để trang trí hành lang chuẩn bị hội diễn văn nghệ ở xã Hòa Vang, tổ trực nhật lớp 4A in "
            "một dải băng rôn dài bằng cách nối lặp đi lặp lại mãi một xâu chữ cái mẫu P. Sau khi cắt "
            "lấy đúng N ký tự đầu tiên treo dọc tường lớp, bạn Tấn Phát muốn đếm xem chữ cái in hoa C "
            "mà bạn yêu thích xuất hiện bao nhiêu lần trên toàn bộ dải băng rôn dài N ký tự ấy."
        ),
        "requirement": (
            "Cho xâu mẫu P gồm các chữ cái in hoa, một chữ cái in hoa C và số nguyên dương N. "
            "Khi lặp vô hạn xâu P, đếm số lần ký tự C xuất hiện trong N ký tự đầu tiên."
        ),
        "inputDesc": (
            "Dòng 1 chứa xâu mẫu P (không chứa dấu cách); dòng 2 chứa một chữ cái in hoa C; "
            "dòng 3 chứa số nguyên dương N."
        ),
        "outputDesc": "In ra một số nguyên là số lần xuất hiện của chữ cái C trong N ký tự đầu.",
        "constraints": "Độ dài xâu P từ 1 đến 100 ký tự; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): Độ dài xâu P từ 1 đến 100; 1 <= N <= 1 000.",
            "Subtest 2 (60%): Độ dài xâu P từ 1 đến 100; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "ABAC\nA\n10",
                "explanation": (
                    "Lặp xâu ABAC rồi cắt 10 ký tự đầu ta được xâu ABACABACAB gồm 2 lần lặp trọn vẹn và phần dư AB. "
                    "Mỗi lần lặp có 2 chữ A, phần dư có thêm 1 chữ A nên tổng cộng xuất hiện 2 * 2 + 1 = 5 lần."
                ),
            },
            {
                "input": "DANANG\nA\n16",
                "explanation": (
                    "Xâu DANANG dài 6 ký tự nên 16 ký tự đầu gồm 2 chu kỳ nguyên vẹn và 4 ký tự dư DANA. "
                    "Mỗi chu kỳ có 2 chữ A và đoạn dư DANA có 2 chữ A, suy ra tổng số chữ A là 2 * 2 + 2 = 6."
                ),
            },
        ],
        "steps": [
            "Đọc xâu P, ký tự C và số nguyên N; đặt L = len(P) là độ dài một chu kỳ.",
            "Đếm số lần C xuất hiện trong toàn bộ xâu P (gọi là dem_ck) và trong phần dư du = N % L ký tự đầu của P (gọi là dem_du).",
            "Tính số chu kỳ nguyên vẹn la so_ck = N // L.",
            "Tính tổng kết quả so_ck * dem_ck + dem_du rồi in ra.",
        ],
        "solution": (
            "# Tách N ký tự đầu thành các chu kỳ nguyên vẹn của P và phần dư ở cuối\n"
            "p = input().strip()\n"
            "c = input().strip()\n"
            "n = int(input())\n"
            "do_dai = len(p)\n"
            "so_ck = n // do_dai\n"
            "du = n % do_dai\n"
            "dem_ck = 0\n"
            "for ch in p:\n"
            "    if ch == c:\n"
            "        dem_ck += 1\n"
            "dem_du = 0\n"
            "for i in range(du):\n"
            "    if p[i] == c:\n"
            "        dem_du += 1\n"
            "print(so_ck * dem_ck + dem_du)"
        ),
        "starterCode": (
            "p = input().strip()\n"
            "c = input().strip()\n"
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("ABAC\nA\n10", 1),
            ("DANANG\nA\n16", 1),
            ("Z\nZ\n1", 1),
            ("HOAXUAN\nX\n1000", 1),
            ("HAICHAU\nH\n1001", 2),
            ("ABCDE\nZ\n50000", 2),
            ("THANHKHE\nH\n123456", 2),
            ("A" * 97 + "BBB\nB\n500000", 2),
            ("LIENCHIEU\nE\n999999", 2),
            ("NGUHANHSON\nN\n1000000", 2),
        ],
    },
    # 10. CK062
    {
        "id": "CK062",
        "title": "Vị trí kim trên bàn xoay tròn M ô",
        "filename": "VONGQUAYM_O.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại ngày hội trò chơi dân gian của Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, gian hàng "
            "của lớp 5B đặt một chiếc bàn xoay gỗ chia đều thành M ô đánh số lần lượt từ 1 đến M theo "
            "chiều kim đồng hồ. Ban đầu mũi tên chỉ đúng vào ô S, và ở mỗi lượt quay kim tự động nhảy "
            "tiến thêm đúng K ô vòng quanh đĩa. Bạn Thanh Trúc muốn tính trước xem mũi tên sẽ dừng ở ô "
            "nào sau đúng 1 lượt quay và sau đúng T lượt quay liên tiếp."
        ),
        "requirement": (
            "Bàn xoay có M ô đánh số từ 1 đến M theo vòng tròn, kim bắt đầu tại ô S và mỗi lượt tiến "
            "thêm K ô. Tìm số thứ tự ô mà kim chỉ vào sau 1 lượt và sau T lượt."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương M, S, K, T cách nhau bằng dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là vị trí ô sau 1 lượt và sau T lượt.",
        "constraints": "1 <= S <= M <= 10^4; 1 <= K <= 10^6; 2 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= S <= M <= 10^4; 1 <= K <= 100; 2 <= T <= 100.",
            "Subtest 2 (60%): 1 <= S <= M <= 10^4; 1 <= K <= 10^6; 2 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "8 3 5 4",
                "explanation": (
                    "Bàn có 8 ô và kim đang ở ô 3; tiến 5 ô sau lượt đầu kim đến đúng ô 8. "
                    "Sau 4 lượt kim tiến tổng cộng 20 ô, đi qua hai vòng đầy và thêm 4 ô nên dừng tại ô 7."
                ),
            },
            {
                "input": "10 7 6 3",
                "explanation": (
                    "Từ ô 7 tiến 6 ô trên vòng 10 ô, kim vượt qua ô 10 sang ô 3 sau lượt thứ nhất. "
                    "Sau 3 lượt kim tiến tổng cộng 18 ô từ ô 7 nên dừng lại ở ô 5."
                ),
            },
        ],
        "steps": [
            "Đổi chỉ số ô bắt đầu S về dạng đánh số từ 0 bằng goc = S - 1 để tiện chia lấy dư.",
            "Sau 1 lượt quay, vị trí mới là vi_tri_1 = (goc + K) % M + 1.",
            "Sau T lượt quay, tổng bước tiến là K * T nên vị trí mới là vi_tri_t = (goc + K * T) % M + 1.",
            "In ra vi_tri_1 và vi_tri_t cách nhau một dấu cách.",
        ],
        "solution": (
            "# Chuyển ô về chỉ số 0..M-1 để cộng số bước tiến và chia lấy dư theo vòng tròn\n"
            "m, s, k, t = map(int, input().split())\n"
            "goc = s - 1\n"
            "sau_1 = (goc + k) % m + 1\n"
            "sau_t = (goc + k * t) % m + 1\n"
            "print(sau_1, sau_t)"
        ),
        "starterCode": (
            "m, s, k, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 3 5 4", 1),
            ("10 7 6 3", 1),
            ("1 1 50 100", 1),
            ("10000 9999 100 100", 1),
            ("12 1 101 101", 2),
            ("97 45 10000 500", 2),
            ("500 250 12345 67890", 2),
            ("9999 5432 999999 888888", 2),
            ("10000 1 1000000 999999", 2),
            ("10000 10000 1000000 1000000", 2),
        ],
    },
    # 11. CK063
    {
        "id": "CK063",
        "title": "Tổng chữ số hàng đơn vị của các lũy thừa",
        "filename": "TONGDUOILUYTHUA.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Buổi sáng mát mẻ tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, nhóm học sinh yêu Toán thử viết "
            "lần lượt các lũy thừa A^1, A^2, A^3, ..., A^N rồi khoanh tròn chữ số hàng đơn vị của mỗi "
            "số. Bạn Phương Nghi nhận ra dãy chữ số tận cùng này chỉ quanh quẩn tối đa bốn giá trị rồi "
            "lặp lại y hệt như cũ. Nhờ quy luật chu kỳ gọn gàng đó, tổng của tất cả N chữ số hàng đơn "
            "vị kia sẽ bằng bao nhiêu khi N có thể đạt tới một triệu?"
        ),
        "requirement": (
            "Cho hai số nguyên dương A và N. Tính tổng các chữ số hàng đơn vị của lần lượt N lũy thừa "
            "A^1, A^2, ..., A^N."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và N cách nhau một dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng các chữ số hàng đơn vị cần tìm.",
        "constraints": "1 <= A, N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= 10^6; 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= A, N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2 5",
                "explanation": (
                    "Năm lũy thừa đầu của 2 là 2, 4, 8, 16 và 32 có các chữ số tận cùng là 2, 4, 8, 6, 2. "
                    "Cộng năm chữ số này lại ta nhận được 2 + 4 + 8 + 6 + 2 = 22."
                ),
            },
            {
                "input": "13 6",
                "explanation": (
                    "Chữ số tận cùng của 13^1 đến 13^6 lặp theo chu kỳ 3, 9, 7, 1 nên sáu chữ số là 3, 9, 7, 1, 3, 9. "
                    "Tổng của sáu chữ số tận cùng đó bằng 3 + 9 + 7 + 1 + 3 + 9 = 32."
                ),
            },
        ],
        "steps": [
            "Lấy chữ số tận cùng gốc d = A % 10 vì hàng đơn vị của A^k chỉ phụ thuộc vào d.",
            "Sinh dãy chu kỳ bằng cách nhân liên tiếp với d rồi chia lấy dư 10 cho tới khi gặp lại một chữ số đã có trong danh sách.",
            "Đặt L là độ dài chu kỳ (luôn là 1, 2 hoặc 4), tính số chu kỳ đầy đủ so_ck = N // L và phần dư du = N % L.",
            "Cộng so_ck lần tổng cả chu kỳ với tổng của du phần tử đầu trong chu kỳ rồi in kết quả.",
        ],
        "solution": (
            "# Dựng chu kỳ chữ số hàng đơn vị của A^1, A^2, ... rồi tính tổng theo phép chia chu kỳ\n"
            "a, n = map(int, input().split())\n"
            "d = a % 10\n"
            "chu_ky = []\n"
            "cur = d\n"
            "while cur not in chu_ky:\n"
            "    chu_ky.append(cur)\n"
            "    cur = (cur * d) % 10\n"
            "do_dai = len(chu_ky)\n"
            "tong_ck = sum(chu_ky)\n"
            "so_ck = n // do_dai\n"
            "du = n % do_dai\n"
            "kq = so_ck * tong_ck + sum(chu_ky[:du])\n"
            "print(kq)"
        ),
        "starterCode": (
            "a, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 5", 1),
            ("13 6", 1),
            ("10 50", 1),
            ("999 100", 1),
            ("7 101", 2),
            ("14 5000", 2),
            ("25 100000", 2),
            ("123458 500000", 2),
            ("999999 999999", 2),
            ("999997 1000000", 2),
        ],
    },
    # 12. CK064
    {
        "id": "CK064",
        "title": "Hai bạn chạy gặp lại nhau tại vạch xuất phát",
        "filename": "GAPLAIVACHXP.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Sáng sớm tại đường chạy vòng quanh công viên ven sông ở phường Hải Châu, hai bạn Khang và "
            "Lâm cùng xuất phát một lượt ngay tại vạch kẻ trắng để rèn luyện sức khỏe. Khang chạy đều "
            "mỗi vòng mất đúng T1 giây, còn Lâm chạy chậm hoặc nhanh hơn với mỗi vòng hết T2 giây. "
            "Huấn luyện viên bấm đồng hồ theo dõi hai bạn gặp lại nhau đúng tại vạch xuất phát đến "
            "lần thứ K. Thời điểm đó là giây thứ bao nhiêu và mỗi bạn đã hoàn thành bao nhiêu vòng chạy?"
        ),
        "requirement": (
            "Hai người xuất phát cùng lúc tại vạch xuất phát trên đường tròn với thời gian mỗi vòng "
            "lần lượt là T1 và T2 giây. Tính thời điểm gặp lại nhau tại vạch xuất phát lần thứ K và "
            "số vòng mỗi người đã chạy đến lúc đó."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương T1, T2 và K cách nhau bằng dấu cách.",
        "outputDesc": (
            "Dòng 1 in thời điểm (tính bằng giây) gặp lại lần thứ K; "
            "dòng 2 in số vòng bạn thứ nhất và bạn thứ hai đã chạy cách nhau một dấu cách."
        ),
        "constraints": "1 <= T1, T2 <= 10^4; 1 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T1, T2 <= 10^4; 1 <= K <= 100.",
            "Subtest 2 (60%): 1 <= T1, T2 <= 10^4; 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 8 2",
                "explanation": (
                    "Bội chung nhỏ nhất của 6 và 8 là 24 nên hai bạn gặp lại nhau tại vạch xuất phát sau mỗi 24 giây. "
                    "Ở lần gặp thứ 2 vào giây 48, bạn thứ nhất đã chạy 48 // 6 = 8 vòng và bạn thứ hai chạy 48 // 8 = 6 vòng."
                ),
            },
            {
                "input": "12 15 3",
                "explanation": (
                    "Hai bạn gặp lại lần đầu sau BCNN(12, 15) = 60 giây, suy ra lần gặp thứ 3 diễn ra ở giây 180. "
                    "Đến giây 180, bạn thứ nhất hoàn thành 15 vòng còn bạn thứ hai hoàn thành 12 vòng."
                ),
            },
        ],
        "steps": [
            "Tìm ước chung lớn nhất ucln của T1 và T2 bằng thuật toán Euclid (lặp phép chia lấy dư).",
            "Tính khoảng thời gian giữa hai lần gặp liên tiếp tại vạch xuất phát: bcnn = T1 * T2 // ucln.",
            "Nhân bcnn với K để có thời điểm gặp nhau lần thứ K là thoi_diem = bcnn * K.",
            "Tính số vòng hai bạn là thoi_diem // T1 và thoi_diem // T2 rồi in trên hai dòng theo đúng định dạng.",
        ],
        "solution": (
            "# Tìm BCNN(T1, T2) bằng thuật toán Euclid rồi nhân K để suy ra thời điểm và số vòng\n"
            "t1, t2, k = map(int, input().split())\n"
            "x = t1\n"
            "y = t2\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = t1 * t2 // x\n"
            "thoi_diem = bcnn * k\n"
            "print(thoi_diem)\n"
            "print(thoi_diem // t1, thoi_diem // t2)"
        ),
        "starterCode": (
            "t1, t2, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 8 2", 1),
            ("12 15 3", 1),
            ("5 5 1", 1),
            ("997 991 100", 1),
            ("14 21 101", 2),
            ("360 450 5000", 2),
            ("1234 5678 12345", 2),
            ("9999 9998 50000", 2),
            ("10000 9999 99999", 2),
            ("9973 9967 100000", 2),
        ],
    },
    # 13. CK065
    {
        "id": "CK065",
        "title": "Tổng dãy có đoạn mở đầu và đoạn chu kỳ lặp mãi",
        "filename": "TONGTIENCHUKY.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại câu lạc bộ robot ở phường Thanh Khê, chiếc xe tự hành của bạn Nhật Minh phát ra các "
            "tín hiệu điểm năng lượng theo hai giai đoạn. Khi mới khởi động, xe ghi nhận đúng P giá trị "
            "mở đầu a_1, a_2, ..., a_P chỉ xuất hiện một lần duy nhất; ngay sau đó bộ điều khiển bước "
            "vào chế độ ổn định và lặp vô hạn chuỗi Q giá trị b_1, b_2, ..., b_Q. Nhật Minh muốn tính "
            "thật nhanh tổng năng lượng của N tín hiệu đầu tiên khi N có thể lên tới 10^15."
        ),
        "requirement": (
            "Cho dãy số gồm đoạn mở đầu P phần tử a_1..a_P xuất hiện 1 lần, nối tiếp bởi đoạn chu kỳ "
            "Q phần tử b_1..b_Q lặp lại vô hạn. Tính tổng N phần tử đầu tiên của dãy."
        ),
        "inputDesc": (
            "Dòng 1 chứa ba số nguyên dương P, Q, N; dòng 2 chứa P số nguyên dương a_1..a_P; "
            "dòng 3 chứa Q số nguyên dương b_1..b_Q."
        ),
        "outputDesc": "In ra một số nguyên là tổng N phần tử đầu tiên của dãy.",
        "constraints": "1 <= P, Q <= 10^4; 1 <= N <= 10^15; các phần tử a_i, b_i nguyên dương không vượt quá 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P, Q <= 100; 1 <= N <= 10^4; các phần tử a_i, b_i không vượt quá 10^6.",
            "Subtest 2 (60%): 1 <= P, Q <= 10^4; 1 <= N <= 10^15; các phần tử a_i, b_i không vượt quá 10^6.",
        ],
        "examples": [
            {
                "input": "2 3 7\n4 5\n2 6 1",
                "explanation": (
                    "Bảy phần tử đầu tiên của dãy là 4, 5, 2, 6, 1, 2, 6. "
                    "Đoạn mở đầu có tổng 4 + 5 = 9, còn 5 phần tử sau gồm 1 chu kỳ đầy (tổng 9) cộng 2 phần tử đầu chu kỳ (2 + 6 = 8) nên tổng là 26."
                ),
            },
            {
                "input": "3 2 2\n7 3 8\n5 9",
                "explanation": (
                    "Vì N = 2 nhỏ hơn độ dài đoạn mở đầu P = 3 nên ta chỉ lấy hai số đầu tiên là 7 và 3. "
                    "Tổng cần tìm bằng 7 + 3 = 10."
                ),
            },
        ],
        "steps": [
            "Đọc P, Q, N cùng hai danh sách a (độ dài P) và b (độ dài Q).",
            "Nếu N <= P, chỉ cần cộng N phần tử đầu tiên của danh sách a rồi in kết quả.",
            "Nếu N > P, cộng hết danh sách a và đặt phần còn lại con_lai = N - P cho đoạn chu kỳ b.",
            "Tính tổng một chu kỳ tong_ck = sum(b), số chu kỳ đủ so_ck = con_lai // Q và phần dư du = con_lai % Q, rồi cộng so_ck * tong_ck cùng tổng du phần tử đầu của b.",
        ],
        "solution": (
            "# Xét riêng trường hợp N nằm trong đoạn mở đầu hoặc vượt sang đoạn lặp chu kỳ Q\n"
            "p, q, n = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "if n <= p:\n"
            "    tong = 0\n"
            "    for i in range(n):\n"
            "        tong += a[i]\n"
            "    print(tong)\n"
            "else:\n"
            "    tong = sum(a)\n"
            "    con_lai = n - p\n"
            "    so_ck = con_lai // q\n"
            "    du = con_lai % q\n"
            "    tong += so_ck * sum(b)\n"
            "    for i in range(du):\n"
            "        tong += b[i]\n"
            "    print(tong)"
        ),
        "starterCode": (
            "p, q, n = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 7\n4 5\n2 6 1", 1),
            ("3 2 2\n7 3 8\n5 9", 1),
            ("1 1 1\n1000000\n500", 1),
            ("10 8 10000\n" + " ".join(str(i + 1) for i in range(10)) + "\n" + " ".join(str(2 * i + 3) for i in range(8)), 1),
            ("5 7 1000000000\n10 20 30 40 50\n1 2 3 4 5 6 7", 2),
            ("100 100 50\n" + " ".join(str((i * 13) % 997 + 1) for i in range(100)) + "\n" + " ".join(str((i * 7) % 500 + 1) for i in range(100)), 2),
            ("1000 500 1000000000000\n" + " ".join(str((i % 20) + 1) for i in range(1000)) + "\n" + " ".join(str((i % 15) + 5) for i in range(500)), 2),
            ("5000 3000 987654321012345\n" + " ".join(str((i % 10) + 100) for i in range(5000)) + "\n" + " ".join(str((i % 12) + 200) for i in range(3000)), 2),
            ("10000 10000 1000000000000000\n" + " ".join(["1000000"] * 10000) + "\n" + " ".join(["1000000"] * 10000), 2),
            ("10000 9999 999999999999999\n" + " ".join(str((i % 25) + 1000) for i in range(10000)) + "\n" + " ".join(str((i % 30) + 500) for i in range(9999)), 2),
        ],
    },
    # 14. CK066
    {
        "id": "CK066",
        "title": "Đếm số giây đèn A sáng trong khi đèn B tắt",
        "filename": "DENASANG_BTAT.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đêm lễ hội ánh sáng gần cầu Rồng ở phường Sơn Trà, hai cột đèn LED A và B cùng khởi động "
            "từ giây thứ 1 theo nhịp chớp tắt hoàn toàn đều đặn. Đèn A sáng liên tục A1 giây rồi tắt "
            "A2 giây và lặp mãi; đèn B sáng B1 giây rồi tắt B2 giây và cũng lặp mãi như vậy. Bạn Trung "
            "Kiên muốn đếm xem trong T giây đầu tiên có bao nhiêu giây mà đèn A đang sáng rực rỡ trong "
            "khi đèn B lại đang tắt tối."
        ),
        "requirement": (
            "Từ giây thứ 1, đèn A lặp chu kỳ sáng A1 giây rồi tắt A2 giây; đèn B lặp chu kỳ sáng B1 giây "
            "rồi tắt B2 giây. Đếm số giây trong T giây đầu tiên sao cho đèn A sáng đồng thời đèn B tắt."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương A1, A2, B1, B2 và T cách nhau bằng dấu cách.",
        "outputDesc": "In ra một số nguyên là số giây đèn A sáng và đèn B tắt trong T giây đầu.",
        "constraints": "1 <= A1, A2, B1, B2 <= 200; 1 <= T <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A1, A2, B1, B2 <= 200; 1 <= T <= 10^5.",
            "Subtest 2 (60%): 1 <= A1, A2, B1, B2 <= 200; 1 <= T <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 2 1 2 6",
                "explanation": (
                    "Đèn A sáng ở các giây 1, 2, 5, 6 còn đèn B tắt ở các giây 2, 3, 5, 6. "
                    "Đối chiếu hai danh sách ta thấy có 3 giây thỏa mãn đồng thời là giây 2, giây 5 và giây 6."
                ),
            },
            {
                "input": "3 1 2 3 8",
                "explanation": (
                    "Trong 8 giây đầu, đèn A sáng vào các giây 1, 2, 3, 5, 6, 7 trong khi đèn B tắt vào các giây 3, 4, 5, 8. "
                    "Hai điều kiện cùng xảy ra ở đúng 2 giây là giây 3 và giây 5."
                ),
            },
        ],
        "steps": [
            "Tính chu kỳ riêng của mỗi đèn là pa = A1 + A2 và pb = B1 + B2.",
            "Tìm siêu chu kỳ chung L = BCNN(pa, pb) (không vượt quá 400 * 400 = 160 000) vì trạng thái cả hai đèn lặp hệt nhau sau mỗi L giây.",
            "Đếm số giây hợp lệ dem_ck trong một siêu chu kỳ (xét s từ 0 đến L - 1: đèn A sáng khi s % pa < A1 và đèn B tắt khi s % pb >= B1) và đồng thời đếm phần dư du = T % L.",
            "Kết quả cuối cùng là (T // L) * dem_ck + dem_du.",
        ],
        "solution": (
            "# Dùng siêu chu kỳ L = BCNN(A1+A2, B1+B2) để tính số giây đèn A sáng và đèn B tắt\n"
            "a1, a2, b1, b2, t = map(int, input().split())\n"
            "pa = a1 + a2\n"
            "pb = b1 + b2\n"
            "x = pa\n"
            "y = pb\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "sieu_ck = pa * pb // x\n"
            "so_ck = t // sieu_ck\n"
            "du = t % sieu_ck\n"
            "dem_ck = 0\n"
            "dem_du = 0\n"
            "ra = 0\n"
            "rb = 0\n"
            "for s in range(sieu_ck):\n"
            "    if ra < a1 and rb >= b1:\n"
            "        dem_ck += 1\n"
            "        if s < du:\n"
            "            dem_du += 1\n"
            "    ra += 1\n"
            "    if ra == pa:\n"
            "        ra = 0\n"
            "    rb += 1\n"
            "    if rb == pb:\n"
            "        rb = 0\n"
            "print(so_ck * dem_ck + dem_du)"
        ),
        "starterCode": (
            "a1, a2, b1, b2, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2 1 2 6", 1),
            ("3 1 2 3 8", 1),
            ("5 5 5 5 100", 1),
            ("17 23 19 11 100000", 1),
            ("10 20 15 25 100001", 2),
            ("1 1 1 2 1000000000", 2),
            ("123 77 99 101 123456789012", 2),
            ("199 198 197 200 500000000000", 2),
            ("200 199 199 198 999999999999", 2),
            ("180 199 190 197 1000000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 3: THỜI GIAN (TG060 .. TG066)
    # =========================================================================
    # 15. TG060
    {
        "id": "TG060",
        "title": "Đổi mốc giờ phút giây sang tổng số giây",
        "filename": "DOIRAGIAY.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong phòng thực hành Tin học Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, chiếc đồng hồ "
            "điện tử treo trên bảng đang hiển thị thời điểm hiện tại gồm H giờ, M phút và S giây theo "
            "định dạng 24 giờ. Để so sánh nhanh các bản ghi thời gian thi chạy trong ngày hội thể thao, "
            "bạn Khánh Ngọc cần quy đổi mốc H giờ M phút S giây này thành tổng số giây đã trôi qua kể "
            "từ đúng nửa đêm 00:00:00."
        ),
        "requirement": (
            "Cho mốc thời gian hợp lệ gồm H giờ, M phút, S giây trong ngày. "
            "Tính tổng số giây đã trôi qua tính từ thời điểm 00:00:00."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên không âm H, M, S cách nhau bằng dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số giây tính từ 00:00:00.",
        "constraints": "0 <= H <= 23; 0 <= M, S <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H <= 12; 0 <= M, S <= 59.",
            "Subtest 2 (60%): 0 <= H <= 23; 0 <= M, S <= 59.",
        ],
        "examples": [
            {
                "input": "1 20 15",
                "explanation": (
                    "Đổi 1 giờ thành 3600 giây và 20 phút thành 1200 giây rồi cộng thêm 15 giây lẻ. "
                    "Tổng thời gian kể từ nửa đêm là 3600 + 1200 + 15 = 4815 giây."
                ),
            },
            {
                "input": "7 30 0",
                "explanation": (
                    "Từ 00:00:00 đến 07:30:00 có 7 giờ bằng 25200 giây và 30 phút bằng 1800 giây. "
                    "Cộng hai phần lại ta thu được 27000 giây."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên H, M, S trên cùng một dòng.",
            "Quy đổi H giờ sang giây bằng giay_gio = H * 3600 và M phút sang giây bằng giay_phut = M * 60.",
            "Cộng ba thành phần giay_gio + giay_phut + S để thu được tổng số giây từ 00:00:00.",
            "In kết quả vừa tính ra màn hình.",
        ],
        "solution": (
            "# Đổi riêng giờ và phút sang đơn vị giây rồi cộng dồn cùng số giây lẻ\n"
            "h, m, s = map(int, input().split())\n"
            "giay_gio = h * 3600\n"
            "giay_phut = m * 60\n"
            "ket_qua = giay_gio + giay_phut + s\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "h, m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 1", 1),
            ("1 20 15", 1),
            ("7 30 0", 1),
            ("12 59 59", 1),
            ("13 0 0", 2),
            ("15 45 30", 2),
            ("18 0 5", 2),
            ("20 15 40", 2),
            ("22 59 59", 2),
            ("23 59 59", 2),
        ],
    },
    # 16. TG061
    {
        "id": "TG061",
        "title": "Kiểm tra năm nhuận thuộc thế kỷ chẵn",
        "filename": "NHUANTHEKYCHAN.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Giờ Lịch sử và Địa lý tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê hôm nay giới thiệu "
            "cách tính thế kỷ và quy tắc năm nhuận theo dương lịch Gregory. Cô giáo nhắc cả lớp rằng "
            "thế kỷ của năm Y được tính bằng (Y + 99) // 100, ví dụ năm 2000 thuộc thế kỷ 20 còn năm "
            "2001 đã sang thế kỷ 21. Bạn Minh Thư sưu tầm các mốc năm lịch sử và muốn kiểm tra xem một "
            "năm Y bất kỳ có vừa là năm nhuận vừa rơi vào thế kỷ chẵn hay không?"
        ),
        "requirement": (
            "Cho số nguyên dương Y là số năm theo lịch Gregory. Kiểm tra xem năm Y có đồng thời là "
            "năm nhuận và thuộc một thế kỷ chẵn (thế kỷ (Y + 99) // 100 chia hết cho 2) hay không."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương Y.",
        "outputDesc": "In YES nếu năm Y vừa nhuận vừa thuộc thế kỷ chẵn, ngược lại in NO.",
        "constraints": "1 <= Y <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y <= 2 500.",
            "Subtest 2 (60%): 1 <= Y <= 10^6.",
        ],
        "examples": [
            {
                "input": "1996",
                "explanation": (
                    "Năm 1996 chia hết cho 4 và không chia hết cho 100 nên là năm nhuận. "
                    "Thế kỷ của năm 1996 là (1996 + 99) // 100 = 20 là số chẵn nên ta in YES."
                ),
            },
            {
                "input": "2024",
                "explanation": (
                    "Tuy năm 2024 là năm nhuận nhưng thế kỷ tương ứng là (2024 + 99) // 100 = 21 là số lẻ. "
                    "Không thỏa mãn đủ cả hai điều kiện nên chương trình in NO."
                ),
            },
        ],
        "steps": [
            "Kiểm tra điều kiện năm nhuận lịch Gregory: Y chia hết cho 400, hoặc Y chia hết cho 4 và không chia hết cho 100.",
            "Tính số thứ tự thế kỷ bang the_ky = (Y + 99) // 100.",
            "Kiểm tra xem năm đó có nhuận đồng thời the_ky % 2 == 0 hay không.",
            "Nếu thỏa mãn cả hai điều kiện thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Kiểm tra đồng thời điều kiện năm nhuận Gregory và thế kỷ là số chẵn\n"
            "y = int(input())\n"
            "la_nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "the_ky = (y + 99) // 100\n"
            "if la_nhuan and the_ky % 2 == 0:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "y = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4", 1),
            ("1900", 1),
            ("1996", 1),
            ("2000", 1),
            ("2024", 2),
            ("2400", 2),
            ("100000", 2),
            ("250100", 2),
            ("999996", 2),
            ("1000000", 2),
        ],
    },
    # 17. TG062
    {
        "id": "TG062",
        "title": "So sánh hai mốc thời gian trong cùng ngày",
        "filename": "SOSANHMOCGIO.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Tại cuộc thi giải toán trực tuyến ở Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, "
            "hệ thống ghi nhận chính xác đến từng giây thời điểm nộp bài của hai bạn thí sinh trong "
            "cùng một ngày: bạn thứ nhất nộp lúc H1:M1:S1 và bạn thứ hai nộp lúc H2:M2:S2. Ban giám "
            "khảo cần so sánh hai mốc giờ này để biết bạn thứ nhất hoàn thành bài sớm hơn (TRUOC), "
            "muộn hơn (SAU) hay cùng đúng một khoảnh khắc (BANG) so với bạn thứ hai."
        ),
        "requirement": (
            "Cho hai mốc thời gian H1 M1 S1 và H2 M2 S2 trong cùng một ngày (định dạng 24 giờ). "
            "In TRUOC nếu mốc 1 sớm hơn mốc 2, SAU nếu mốc 1 muộn hơn mốc 2, và BANG nếu hai mốc trùng nhau."
        ),
        "inputDesc": (
            "Dòng 1 chứa ba số nguyên H1, M1, S1; dòng 2 chứa ba số nguyên H2, M2, S2 "
            "cách nhau bằng dấu cách."
        ),
        "outputDesc": "In ra một trong ba xâu: TRUOC, SAU hoặc BANG.",
        "constraints": "0 <= H1, H2 <= 23; 0 <= M1, M2, S1, S2 <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H1, H2 <= 23; 0 <= M1, M2 <= 59; S1 = S2 = 0.",
            "Subtest 2 (60%): 0 <= H1, H2 <= 23; 0 <= M1, M2, S1, S2 <= 59.",
        ],
        "examples": [
            {
                "input": "7 15 30\n7 20 0",
                "explanation": (
                    "Cả hai mốc đều ở 7 giờ nhưng mốc đầu là 15 phút 30 giây còn mốc sau là 20 phút 0 giây. "
                    "Mốc thứ nhất sớm hơn mốc thứ hai nên kết quả là TRUOC."
                ),
            },
            {
                "input": "14 5 10\n13 55 45",
                "explanation": (
                    "Mốc thứ nhất đã sang 14 giờ còn mốc thứ hai mới ở 13 giờ 55 phút 45 giây. "
                    "Vì mốc thứ nhất xảy ra muộn hơn nên chương trình in SAU."
                ),
            },
        ],
        "steps": [
            "Đọc hai bộ số (H1, M1, S1) ở dòng đầu và (H2, M2, S2) ở dòng thứ hai.",
            "Quy đổi mỗi mốc thời gian sang tổng số giây từ 00:00:00: t1 = H1 * 3600 + M1 * 60 + S1 và t2 = H2 * 3600 + M2 * 60 + S2.",
            "So sánh hai số nguyên t1 và t2: nếu t1 < t2 in TRUOC, nếu t1 > t2 in SAU, còn bằng nhau thì in BANG.",
        ],
        "solution": (
            "# Đổi cả hai mốc thời gian về số giây trong ngày rồi so sánh trực tiếp\n"
            "h1, m1, s1 = map(int, input().split())\n"
            "h2, m2, s2 = map(int, input().split())\n"
            "t1 = h1 * 3600 + m1 * 60 + s1\n"
            "t2 = h2 * 3600 + m2 * 60 + s2\n"
            "if t1 < t2:\n"
            "    print('TRUOC')\n"
            "elif t1 > t2:\n"
            "    print('SAU')\n"
            "else:\n"
            "    print('BANG')"
        ),
        "starterCode": (
            "h1, m1, s1 = map(int, input().split())\n"
            "h2, m2, s2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 30 0\n8 15 0", 1),
            ("12 0 0\n12 0 0", 1),
            ("18 45 0\n18 10 0", 1),
            ("0 0 0\n23 59 0", 1),
            ("7 15 30\n7 20 0", 2),
            ("14 5 10\n13 55 45", 2),
            ("9 30 45\n9 30 12", 2),
            ("23 59 58\n23 59 59", 2),
            ("0 0 1\n0 0 0", 2),
            ("16 40 25\n16 40 25", 2),
        ],
    },
    # 18. TG063
    {
        "id": "TG063",
        "title": "Tính giờ kết thúc kỳ thi nhiều phần",
        "filename": "GIOKETTHUCTHI.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng thứ bảy tại điểm thi Tin học trẻ ở phường Ngũ Hành Sơn, hội đồng thi khai mạc lúc "
            "H giờ M phút theo đồng hồ 24 giờ. Kỳ thi gồm K phần thi liên tiếp nhau, mỗi phần kéo dài "
            "đúng D phút; giữa hai phần thi kề nhau thí sinh được nghỉ giải lao R phút, riêng sau phần "
            "cuối cùng không có giờ nghỉ. Nếu tổng thời gian kéo dài sang ngày hôm sau đồng hồ vẫn quay "
            "vòng 24 giờ, kỳ thi sẽ kết thúc lúc mấy giờ mấy phút?"
        ),
        "requirement": (
            "Kỳ thi bắt đầu lúc H:M gồm K phần thi mỗi phần dài D phút và xen giữa hai phần liên tiếp "
            "là R phút giải lao. Tìm giờ và phút kết thúc trên đồng hồ 24 giờ."
        ),
        "inputDesc": (
            "Dòng 1 chứa hai số nguyên H, M; dòng 2 chứa ba số nguyên dương K, D, R "
            "cách nhau bằng dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là giờ (0..23) và phút (0..59) kết thúc.",
        "constraints": "0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 100; 1 <= D, R <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 5; 1 <= D, R <= 1 000.",
            "Subtest 2 (60%): 0 <= H <= 23; 0 <= M <= 59; 1 <= K <= 100; 1 <= D, R <= 1 000.",
        ],
        "examples": [
            {
                "input": "8 0\n2 45 15",
                "explanation": (
                    "Kỳ thi có 2 phần dài 45 phút và 1 lần giải lao 15 phút, tổng thời lượng là 2 * 45 + 15 = 105 phút. "
                    "Bắt đầu từ 8 giờ 0 phút cộng thêm 1 giờ 45 phút sẽ kết thúc lúc 9 giờ 45 phút."
                ),
            },
            {
                "input": "22 30\n3 40 10",
                "explanation": (
                    "Tổng thời lượng gồm 3 phần thi (120 phút) và 2 khoảng nghỉ (20 phút) bằng 140 phút. "
                    "Từ 22 giờ 30 phút cộng thêm 140 phút sang ngày mới ở mốc 0 giờ 50 phút."
                ),
            },
        ],
        "steps": [
            "Đổi thời điểm bắt đầu sang số phút từ đầu ngày: bat_dau = H * 60 + M.",
            "Tính tổng thời lượng kỳ thi gồm K phần làm bài và K - 1 khoảng giải lao: thoi_luong = K * D + (K - 1) * R.",
            "Cộng bat_dau với thoi_luong rồi chia lấy dư cho 1440 (tổng số phút của một ngày 24 giờ).",
            "Tách phần giờ bằng ket_thuc // 60 và phần phút bằng ket_thuc % 60 rồi in ra.",
        ],
        "solution": (
            "# Đổi mốc bắt đầu ra phút, cộng K phần thi và K-1 khoảng nghỉ rồi lấy dư 1440 phút/ngày\n"
            "h, m = map(int, input().split())\n"
            "k, d, r = map(int, input().split())\n"
            "tong_phut = (h * 60 + m + k * d + (k - 1) * r) % 1440\n"
            "print(tong_phut // 60, tong_phut % 60)"
        ),
        "starterCode": (
            "h, m = map(int, input().split())\n"
            "k, d, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 0\n2 45 15", 1),
            ("22 30\n3 40 10", 1),
            ("7 15\n1 90 30", 1),
            ("23 59\n5 1000 1000", 1),
            ("9 20\n6 30 5", 2),
            ("0 0\n10 60 15", 2),
            ("14 45\n25 50 10", 2),
            ("18 10\n50 120 30", 2),
            ("23 0\n99 999 888", 2),
            ("12 34\n100 1000 1000", 2),
        ],
    },
    # 19. TG064
    {
        "id": "TG064",
        "title": "Đếm số ngày còn lại trong năm",
        "filename": "CONBAONHIEUNGAY.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhìn tờ lịch bàn đặt trên góc học tập ở phường Hòa Xuân, bạn Hải Đăng rất háo hức đếm "
            "ngược đến đêm giao thừa đón năm mới. Biết hôm nay là ngày D, tháng M của năm Y hoàn toàn "
            "hợp lệ theo dương lịch Gregory (nhớ chú ý tháng 2 của năm nhuận có 29 ngày), Hải Đăng muốn "
            "tính chính xác còn bao nhiêu ngày nữa mới hết năm Y, tính từ ngày hôm sau cho đến hết "
            "ngày 31 tháng 12."
        ),
        "requirement": (
            "Cho ngày D, tháng M, năm Y hợp lệ theo lịch Gregory. Tính số ngày còn lại trong năm Y "
            "kể từ ngày liền sau D/M/Y đến hết ngày 31/12/Y."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương D, M, Y cách nhau bằng dấu cách.",
        "outputDesc": "In ra một số nguyên là số ngày còn lại trong năm Y.",
        "constraints": "1900 <= Y <= 2 500; ngày D/M/Y là ngày hợp lệ theo lịch Gregory.",
        "subtests": [
            "Subtest 1 (40%): Y = 2026; ngày D/M/Y hợp lệ.",
            "Subtest 2 (60%): 1900 <= Y <= 2 500; ngày D/M/Y hợp lệ.",
        ],
        "examples": [
            {
                "input": "25 12 2026",
                "explanation": (
                    "Tháng 12 có 31 ngày nên từ ngày 26/12/2026 đến hết 31/12/2026 còn lại 31 - 25 = 6 ngày. "
                    "Do đã ở tháng cuối cùng của năm nên tổng số ngày còn lại chính là 6."
                ),
            },
            {
                "input": "28 2 2024",
                "explanation": (
                    "Năm 2024 là năm nhuận nên tháng 2 có 29 ngày, còn dư 1 ngày là 29/2. "
                    "Cộng thêm 306 ngày của mười tháng từ tháng 3 đến tháng 12, cả năm còn lại 1 + 306 = 307 ngày."
                ),
            },
        ],
        "steps": [
            "Kiểm tra năm Y có phải năm nhuận lịch Gregory hay không để xác định tháng 2 có 29 hay 28 ngày.",
            "Lưu bảng số ngày của 12 tháng vào danh sách ngay_thang.",
            "Tính số ngày còn lại ngay trong tháng M hiện tại là ngay_thang[M] - D.",
            "Dùng vòng lặp cộng thêm toàn bộ số ngày của các tháng từ M + 1 đến 12 rồi in ra tổng.",
        ],
        "solution": (
            "# Xác định năm nhuận, lập bảng số ngày 12 tháng rồi cộng ngày dư tháng M và các tháng sau\n"
            "d, m, y = map(int, input().split())\n"
            "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "thang2 = 29 if nhuan else 28\n"
            "ngay_thang = [0, 31, thang2, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "con_lai = ngay_thang[m] - d\n"
            "for th in range(m + 1, 13):\n"
            "    con_lai += ngay_thang[th]\n"
            "print(con_lai)"
        ),
        "starterCode": (
            "d, m, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("25 12 2026", 1),
            ("1 1 2026", 1),
            ("31 12 2026", 1),
            ("15 6 2026", 1),
            ("28 2 2024", 2),
            ("29 2 2024", 2),
            ("1 1 1900", 2),
            ("1 1 2000", 2),
            ("30 4 2100", 2),
            ("2 9 2400", 2),
        ],
    },
    # 20. TG065
    {
        "id": "TG065",
        "title": "Tổng số giây của đoạn nhiều năm liên tiếp",
        "filename": "TONGGIAYNHIEUNAM.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong buổi tham quan phòng trưng bày thiên văn dành cho học sinh xã Hòa Vang, hướng dẫn "
            "viên đố cả đoàn tính tổng số giây của cả một giai đoạn lịch sử kéo dài từ trọn năm A đến "
            "hết năm B theo lịch Gregory. Biết mỗi ngày có đúng 86400 giây, năm thường có 365 ngày còn "
            "năm nhuận có 366 ngày, bạn Hoài An suy nghĩ cách đếm nhanh số năm nhuận trong đoạn [A, B] "
            "ngay cả khi B lên đến mười triệu."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B (A <= B). Tính tổng số giây của toàn bộ các năm từ năm A "
            "đến năm B theo lịch Gregory (mỗi ngày có 86 400 giây)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau một dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số giây của tất cả các năm từ A đến B.",
        "constraints": "1 <= A <= B <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A <= B <= 2 500; B - A <= 100.",
            "Subtest 2 (60%): 1 <= A <= B <= 10^7.",
        ],
        "examples": [
            {
                "input": "2024 2024",
                "explanation": (
                    "Đoạn chỉ gồm duy nhất năm 2024 là một năm nhuận nên có đúng 366 ngày. "
                    "Nhân 366 với 86400 giây mỗi ngày ta được 31622400 giây."
                ),
            },
            {
                "input": "2025 2026",
                "explanation": (
                    "Cả năm 2025 và năm 2026 đều là năm thường có 365 ngày, tổng cộng 730 ngày. "
                    "Đổi ra giây ta thu được 730 * 86400 = 63072000 giây."
                ),
            },
        ],
        "steps": [
            "Nhận xét từ năm 1 đến năm X có đúng X // 4 - X // 100 + X // 400 năm nhuận theo lịch Gregory.",
            "Áp dụng hiệu hai tiền tố để tính số năm nhuận trong đoạn [A, B]: nhuan = f(B) - f(A - 1).",
            "Tổng số năm là so_nam = B - A + 1 nên tổng số ngày bằng so_nam * 365 + nhuan.",
            "Nhân tổng số ngày với 86400 để có tổng số giây và in ra màn hình.",
        ],
        "solution": (
            "# Đếm số năm nhuận trong đoạn [A, B] bằng công thức O(1) rồi nhân 86400 giây/ngày\n"
            "a, b = map(int, input().split())\n"
            "nhuan_b = b // 4 - b // 100 + b // 400\n"
            "t = a - 1\n"
            "nhuan_t = t // 4 - t // 100 + t // 400\n"
            "so_nhuan = nhuan_b - nhuan_t\n"
            "tong_ngay = (b - a + 1) * 365 + so_nhuan\n"
            "print(tong_ngay * 86400)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2024 2024", 1),
            ("2025 2026", 1),
            ("1900 1904", 1),
            ("2000 2100", 1),
            ("1 1000", 2),
            ("1900 2500", 2),
            ("1 100000", 2),
            ("500000 1500000", 2),
            ("1 9999999", 2),
            ("1 10000000", 2),
        ],
    },
    # 21. TG066
    {
        "id": "TG066",
        "title": "Thời gian hiển thị của đồng hồ chạy chậm",
        "filename": "DONGHOCHAYCHAM.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Chiếc đồng hồ điện tử cũ treo trong phòng truyền thống ở xã Hòa Tiến vừa được thầy tổng "
            "phụ trách chỉnh lại cho thật chuẩn vào lúc 00:00:00. Tuy nhiên do pin yếu, cứ mỗi một giờ "
            "thực tế trôi qua chiếc đồng hồ lại chạy chậm mất D giây, nghĩa là màn hình của nó chỉ nhảy "
            "tiến được 3600 - D giây. Nếu để yên không chỉnh lại suốt K giờ thực tế (K có thể tới một "
            "tỷ giờ), mặt đồng hồ 24 giờ lúc đó đang chỉ mấy giờ, mấy phút, mấy giây?"
        ),
        "requirement": (
            "Đồng hồ 24 giờ khởi điểm ở 00:00:00, mỗi giờ thực tế chỉ chạy được 3600 - D giây. "
            "Xác định giờ, phút, giây hiển thị trên đồng hồ sau đúng K giờ thực tế."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương D và K cách nhau một dấu cách.",
        "outputDesc": "In ra ba số nguyên gio, phut, giay cách nhau bằng dấu cách (0 <= gio <= 23; 0 <= phut, giay <= 59).",
        "constraints": "1 <= D <= 60; 1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= D <= 60; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 1 <= D <= 60; 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "10 3",
                "explanation": (
                    "Mỗi giờ đồng hồ chạy được 3600 - 10 = 3590 giây nên sau 3 giờ tổng cộng chạy 10770 giây. "
                    "Đổi 10770 giây ra giờ phút giây ta được 2 giờ 59 phút 30 giây."
                ),
            },
            {
                "input": "30 25",
                "explanation": (
                    "Sau 25 giờ thực tế, đồng hồ tiến được 25 * 3570 = 89250 giây. "
                    "Lấy số dư cho 86400 giây một ngày còn 2850 giây, tương ứng mốc 0 giờ 47 phút 30 giây."
                ),
            },
        ],
        "steps": [
            "Tính số giây đồng hồ chạy được trong mỗi giờ thực tế là 3600 - D.",
            "Tính tổng số giây đồng hồ đi được sau K giờ và chia lấy dư cho 86400 (số giây trong 24 giờ): tong = (K * (3600 - D)) % 86400.",
            "Tách phần giờ là tong // 3600, phần phút là (tong % 3600) // 60 và phần giây là tong % 60.",
            "In ba số gio, phut, giay trên cùng một dòng.",
        ],
        "solution": (
            "# Tính tổng số giây đồng hồ chạy được theo modulo 86400 rồi tách ra giờ, phút, giây\n"
            "d, k = map(int, input().split())\n"
            "tong = (k * (3600 - d)) % 86400\n"
            "gio = tong // 3600\n"
            "con = tong % 3600\n"
            "phut = con // 60\n"
            "giay = con % 60\n"
            "print(gio, phut, giay)"
        ),
        "starterCode": (
            "d, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 3", 1),
            ("30 25", 1),
            ("1 1", 1),
            ("60 1000", 1),
            ("15 1001", 2),
            ("60 2400", 2),
            ("7 100000", 2),
            ("45 1234567", 2),
            ("59 999999999", 2),
            ("37 1000000000", 2),
        ],
    },
    # =========================================================================
    # NHÓM 4: ĐẾM - TỔ HỢP (DT060 .. DT066)
    # =========================================================================
    # 22. DT060
    {
        "id": "DT060",
        "title": "Đếm mật mã 3 chữ số tăng dần chặt",
        "filename": "MATMA3CSTANG.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trên chiếc hộp gỗ đựng đồ dùng học tập tại lớp 4C Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê "
            "có gắn một ổ khóa số gồm ba bánh xe từ 100 đến 999. Bạn Quốc Bảo đặt quy ước chọn mật "
            "mã thật dễ nhớ: đó phải là số nguyên không lớn hơn N có ba chữ số tăng dần chặt từ trái "
            "sang phải, nghĩa là chữ số hàng trăm nhỏ hơn hàng chục và hàng chục nhỏ hơn hàng đơn vị. "
            "Quốc Bảo có tất cả bao nhiêu mã khóa thỏa mãn yêu cầu đó?"
        ),
        "requirement": (
            "Cho số nguyên N có ba chữ số (100 <= N <= 999). Đếm số lượng số nguyên trong đoạn từ 100 "
            "đến N có chữ số hàng trăm nhỏ hơn chữ số hàng chục và chữ số hàng chục nhỏ hơn chữ số hàng đơn vị."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên N.",
        "outputDesc": "In ra một số nguyên là số lượng mật mã hợp lệ.",
        "constraints": "100 <= N <= 999.",
        "subtests": [
            "Subtest 1 (40%): 100 <= N <= 300.",
            "Subtest 2 (60%): 100 <= N <= 999.",
        ],
        "examples": [
            {
                "input": "130",
                "explanation": (
                    "Từ 100 đến 130, các số có ba chữ số tăng dần chặt gồm 123, 124, 125, 126, 127, 128 và 129. "
                    "Đếm tất cả ta có đúng 7 mật mã thỏa mãn."
                ),
            },
            {
                "input": "240",
                "explanation": (
                    "Với hàng trăm bằng 1 có 7 + 6 + 5 + 4 + 3 + 2 + 1 = 28 số hợp lệ. "
                    "Với hàng trăm bằng 2 và không vượt quá 240 có thêm 6 số từ 234 đến 239, nên tổng cộng là 34 số."
                ),
            },
        ],
        "steps": [
            "Khởi tạo biến dem = 0 để đếm số lượng mật mã hợp lệ.",
            "Duyệt từng số nguyên x từ 100 đến N.",
            "Tách ba chữ số của x gồm tram = x // 100, chuc = (x // 10) % 10 và dv = x % 10.",
            "Nếu tram < chuc and chuc < dv thì tăng dem thêm 1; sau vòng lặp in ra dem.",
        ],
        "solution": (
            "# Duyệt mọi số từ 100 đến N và kiểm tra điều kiện ba chữ số tăng dần chặt\n"
            "n = int(input())\n"
            "dem = 0\n"
            "for x in range(100, n + 1):\n"
            "    tram = x // 100\n"
            "    chuc = (x // 10) % 10\n"
            "    dv = x % 10\n"
            "    if tram < chuc and chuc < dv:\n"
            "        dem += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("100", 1),
            ("130", 1),
            ("240", 1),
            ("300", 1),
            ("345", 2),
            ("456", 2),
            ("567", 2),
            ("789", 2),
            ("900", 2),
            ("999", 2),
        ],
    },
    # 23. DT061
    {
        "id": "DT061",
        "title": "Số cách chọn cặp song ca và người dẫn chương trình",
        "filename": "CHONSONGCAMC.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đội văn nghệ của Trường Tiểu học Huỳnh Ngọc Huệ tại phường Thanh Khê hiện có N bạn nam và "
            "M bạn nữ đang tập luyện cho đêm hội Trung thu. Cô phụ trách muốn lập một tiết mục gồm "
            "đúng một cặp song ca (một bạn nam hát cùng một bạn nữ) và thêm một bạn khác làm người dẫn "
            "chương trình được chọn từ tất cả các bạn còn lại trong đội. Có bao nhiêu cách phân công "
            "khác nhau cho tiết mục đặc biệt này?"
        ),
        "requirement": (
            "Cho đội văn nghệ có N bạn nam và M bạn nữ. Đếm số cách chọn ra 1 bạn nam và 1 bạn nữ "
            "hát song ca, cùng 1 bạn dẫn chương trình (nam hay nữ đều được) từ N + M - 2 bạn còn lại."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và M cách nhau một dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số cách chọn thỏa mãn.",
        "constraints": "2 <= N, M <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N, M <= 50.",
            "Subtest 2 (60%): 2 <= N, M <= 10^4.",
        ],
        "examples": [
            {
                "input": "2 3",
                "explanation": (
                    "Có 2 * 3 = 6 cách chọn cặp song ca gồm 1 nam và 1 nữ. "
                    "Với mỗi cặp đã chọn, còn lại 2 + 3 - 2 = 3 bạn để chọn người dẫn chương trình nên tổng số cách là 6 * 3 = 18."
                ),
            },
            {
                "input": "4 5",
                "explanation": (
                    "Số cách chọn một cặp song ca là 4 * 5 = 20 cách. "
                    "Sau đó còn 7 bạn cho vị trí dẫn chương trình nên tổng số phương án bằng 20 * 7 = 140."
                ),
            },
        ],
        "steps": [
            "Đếm số cách chọn 1 bạn nam trong N bạn là N cách, chọn 1 bạn nữ trong M bạn là M cách.",
            "Sau khi chọn cặp song ca, số bạn còn lại trong đội là con_lai = N + M - 2.",
            "Áp dụng quy tắc nhân: tổng số cách phân công là N * M * con_lai.",
            "In kết quả vừa tính được.",
        ],
        "solution": (
            "# Áp dụng quy tắc nhân: chọn 1 nam, 1 nữ song ca rồi chọn 1 MC từ N + M - 2 bạn còn lại\n"
            "n, m = map(int, input().split())\n"
            "cap_song_ca = n * m\n"
            "chon_mc = n + m - 2\n"
            "print(cap_song_ca * chon_mc)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2", 1),
            ("2 3", 1),
            ("4 5", 1),
            ("50 50", 1),
            ("51 40", 2),
            ("100 200", 2),
            ("500 750", 2),
            ("2025 2026", 2),
            ("9999 10000", 2),
            ("10000 10000", 2),
        ],
    },
    # 24. DT062
    {
        "id": "DT062",
        "title": "Đếm số bộ ba thanh gỗ ghép thành tam giác",
        "filename": "DEMTAMGIACTUDAY.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Giờ Thủ công tại Trường Tiểu học Huỳnh Ngọc Huệ ở phường Thanh Khê, cả tổ góp lại được N "
            "thanh gỗ thẳng có chiều dài lần lượt là a_1, a_2, ..., a_N để lắp khung mô hình mái nhà. "
            "Để ba thanh gỗ ghép khít thành một hình tam giác hợp lệ, tổng chiều dài hai thanh ngắn hơn "
            "phải lớn hơn chặt chiều dài thanh dài nhất. Bạn Gia Hân muốn đếm xem từ N thanh gỗ đã có "
            "thể chọn ra bao nhiêu bộ ba vị trí khác nhau tạo thành tam giác."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1..a_N là độ dài N thanh gỗ. Đếm số bộ ba chỉ số "
            "1 <= i < j < k <= N sao cho ba thanh a_i, a_j, a_k lập thành ba cạnh một tam giác."
        ),
        "inputDesc": "Dòng 1 chứa số nguyên dương N; dòng 2 chứa N số nguyên dương a_1..a_N cách nhau bằng dấu cách.",
        "outputDesc": "In ra một số nguyên là số bộ ba tam giác hợp lệ.",
        "constraints": "3 <= N <= 500; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 50; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 3 <= N <= 500; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n3 4 5 7",
                "explanation": (
                    "Bốn thanh gỗ tạo ra bốn bộ ba là (3,4,5), (3,4,7), (3,5,7) và (4,5,7). "
                    "Loại bỏ bộ (3,4,7) vì 3 + 4 = 7 không lớn hơn 7, ta còn lại đúng 3 tam giác hợp lệ."
                ),
            },
            {
                "input": "5\n2 4 5 6 8",
                "explanation": (
                    "Chọn cạnh lớn nhất là 5 được (2,4,5); chọn 6 được (2,5,6) và (4,5,6); chọn 8 được (4,5,8), (4,6,8), (5,6,8). "
                    "Cộng cả ba nhóm lại có 1 + 2 + 3 = 6 bộ ba tạo thành tam giác."
                ),
            },
        ],
        "steps": [
            "Sắp xếp danh sách độ dài a theo thứ tự tăng dần để khi chọn i < j < k thì a[k] luôn là cạnh lớn nhất.",
            "Duyệt chỉ số cạnh lớn nhất k từ N - 1 lùi về 2.",
            "Đặt hai con trỏ l = 0 và r = k - 1; nếu a[l] + a[r] > a[k] thì mọi phần tử từ l đến r - 1 ghép với r đều hợp lệ nên cộng thêm (r - l) và giảm r đi 1, ngược lại tăng l thêm 1.",
            "Kết thúc vòng lặp, in ra tổng số bộ ba đếm được.",
        ],
        "solution": (
            "# Sắp tăng dãy độ dài, cố định cạnh lớn nhất và dùng hai con trỏ đếm cặp thỏa mãn O(N^2)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "dem = 0\n"
            "for k in range(n - 1, 1, -1):\n"
            "    l = 0\n"
            "    r = k - 1\n"
            "    while l < r:\n"
            "        if a[l] + a[r] > a[k]:\n"
            "            dem += r - l\n"
            "            r -= 1\n"
            "        else:\n"
            "            l += 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n1 2 3", 1),
            ("4\n3 4 5 7", 1),
            ("5\n2 4 5 6 8", 1),
            ("50\n" + " ".join(str((i * 17) % 100 + 10) for i in range(50)), 1),
            ("100\n" + " ".join(str((i * 23) % 300 + 50) for i in range(100)), 2),
            ("200\n" + " ".join(str((i * 31) % 1000 + 200) for i in range(200)), 2),
            ("300\n" + " ".join(str(i * i + 1) for i in range(300)), 2),
            ("400\n" + " ".join(str((i * 97) % 5000 + 1000) for i in range(400)), 2),
            ("500\n" + " ".join(["500000"] * 500), 2),
            ("500\n" + " ".join(str((i * 7919) % 1000000 + 1) for i in range(500)), 2),
        ],
    },
    # 25. DT063
    {
        "id": "DT063",
        "title": "Đếm xâu 3 chữ cái không có hai chữ A kề nhau",
        "filename": "XAU3CHUKHONGA2.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để trang trí sân khấu khai giảng ở phường Sơn Trà, bạn Bảo Trâm kết một dây cờ dài đúng "
            "N lá cờ gồm ba màu ký hiệu bằng ba chữ cái A (đỏ), B (vàng) và C (xanh). Vì màu đỏ rất "
            "nổi bật, cô tổng phụ trách dặn không treo hai lá cờ chữ A nằm liền kề sát nhau trên cùng "
            "một dây. Số cách kết dây cờ độ dài N hợp lệ tăng rất nhanh nên Bảo Trâm chỉ cần tìm phần "
            "dư của số cách đó khi chia cho 1000000007."
        ),
        "requirement": (
            "Cho số nguyên dương N. Đếm số xâu độ dài N chỉ gồm các ký tự A, B, C sao cho không có hai "
            "ký tự A nào đứng cạnh nhau; in kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số lượng xâu thỏa mãn chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 15.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Với độ dài 2 có tổng cộng 3 * 3 = 9 xâu tạo từ A, B, C. "
                    "Trừ duy nhất xâu AA bị vi phạm, còn lại đúng 8 xâu hợp lệ."
                ),
            },
            {
                "input": "3",
                "explanation": (
                    "Trong 27 xâu độ dài 3 chỉ có 5 xâu chứa cặp AA là AAA, AAB, AAC, BAA và CAA. "
                    "Bỏ 5 xâu đó đi ta thu được 27 - 5 = 22 xâu thỏa mãn."
                ),
            },
        ],
        "steps": [
            "Dùng hai biến đếm theo độ dài hiện tại: ket_a là số xâu kết thúc bằng A, ket_khac là số xâu kết thúc bằng B hoặc C.",
            "Ở độ dài 1, khởi tạo ket_a = 1 (xâu A) và ket_khac = 2 (xâu B, C).",
            "Khi nối thêm một ký tự mới: muốn kết thúc bằng A chỉ được nối sau ket_khac nên moi_a = ket_khac; muốn kết thúc bằng B hoặc C có thể nối sau mọi xâu nên moi_khac = (2 * (ket_a + ket_khac)) % mod.",
            "Lặp đủ đến độ dài N rồi in ra (ket_a + ket_khac) % mod.",
        ],
        "solution": (
            "# Quy hoạch động hai trạng thái: số xâu kết thúc bằng A và kết thúc bằng B hoặc C\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "ket_a = 1\n"
            "ket_khac = 2\n"
            "for _ in range(2, n + 1):\n"
            "    moi_a = ket_khac\n"
            "    moi_khac = (2 * (ket_a + ket_khac)) % mod\n"
            "    ket_a = moi_a\n"
            "    ket_khac = moi_khac\n"
            "print((ket_a + ket_khac) % mod)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("2", 1),
            ("3", 1),
            ("15", 1),
            ("16", 2),
            ("50", 2),
            ("1000", 2),
            ("25000", 2),
            ("99999", 2),
            ("100000", 2),
        ],
    },
    # 26. DT064
    {
        "id": "DT064",
        "title": "Đếm đoạn con liên tiếp có tổng lẻ",
        "filename": "DOANCONTONGLE.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại buổi thực hành lập trình ở Trường Tiểu học Huỳnh Ngọc Huệ thuộc phường Thanh Khê, trên "
            "màn hình hiện ra một băng số gồm N ô liền kề chứa các số nguyên dương a_1, a_2, ..., a_N. "
            "Thầy giáo thử thách học sinh chọn một đoạn các ô đứng sát cạnh nhau từ vị trí l đến vị trí "
            "r sao cho tổng các số bên trong đoạn là một số lẻ. Với N lên tới một trăm nghìn ô số, "
            "có tất cả bao nhiêu đoạn con liên tiếp mang tổng lẻ?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1..a_N. Đếm số cặp chỉ số 1 <= l <= r <= N sao cho tổng "
            "a_l + a_{l+1} + ... + a_r là một số lẻ."
        ),
        "inputDesc": "Dòng 1 chứa số nguyên dương N; dòng 2 chứa N số nguyên dương a_1..a_N cách nhau bằng dấu cách.",
        "outputDesc": "In ra một số nguyên là số đoạn con liên tiếp có tổng lẻ.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= a_i <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3\n1 2 3",
                "explanation": (
                    "Dãy 1, 2, 3 có sáu đoạn con liên tiếp gồm [1], [2], [3], [1,2], [2,3] và [1,2,3]. "
                    "Trong đó có 4 đoạn mang tổng lẻ là [1] (1), [3] (3), [1,2] (3) và [2,3] (5)."
                ),
            },
            {
                "input": "4\n2 3 4 5",
                "explanation": (
                    "Các tổng tiền tố từ vị trí 0 lần lượt là 0, 2, 5, 9, 14 gồm 3 tổng chẵn và 2 tổng lẻ. "
                    "Mỗi cặp gồm một tổng tiền tố chẵn và một tổng tiền tố lẻ cho một đoạn tổng lẻ nên có 3 * 2 = 6 đoạn."
                ),
            },
        ],
        "steps": [
            "Nhận xét tổng đoạn [l..r] là hiệu của hai tổng tiền tố S[r] - S[l - 1], nên tổng này lẻ khi và chỉ khi S[r] và S[l - 1] khác tính chẵn lẻ.",
            "Khởi tạo trạng thái chẵn lẻ hiện tại du = 0 cùng hai biến đếm dem_chan = 1 (tính cả S[0] = 0) và dem_le = 0.",
            "Duyệt từng phần tử x trong dãy: cập nhật du = (du + x) % 2; nếu du == 0 tăng dem_chan, ngược lại tăng dem_le.",
            "Số đoạn con tổng lẻ chính là tích dem_chan * dem_le; in ra kết quả.",
        ],
        "solution": (
            "# Đếm số tổng tiền tố chẵn và lẻ rồi lấy tích để ra số đoạn con có tổng lẻ O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "dem_chan = 1\n"
            "dem_le = 0\n"
            "du = 0\n"
            "for x in a:\n"
            "    du = (du + x) % 2\n"
            "    if du == 0:\n"
            "        dem_chan += 1\n"
            "    else:\n"
            "        dem_le += 1\n"
            "print(dem_chan * dem_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n7", 1),
            ("3\n1 2 3", 1),
            ("4\n2 3 4 5", 1),
            ("200\n" + " ".join(str((i * 7) % 100 + 1) for i in range(200)), 1),
            ("500\n" + " ".join(str(i + 1) for i in range(500)), 2),
            ("2000\n" + " ".join(str((i % 5) + 1) for i in range(2000)), 2),
            ("10000\n" + " ".join(["1"] * 10000), 2),
            ("50000\n" + " ".join(str((i % 13) + 100) for i in range(50000)), 2),
            ("100000\n" + " ".join(["2"] * 100000), 2),
            ("100000\n" + " ".join(str((i * 17) % 999983 + 1) for i in range(100000)), 2),
        ],
    },
    # 27. DT065
    {
        "id": "DT065",
        "title": "Đếm cặp số nguyên dương khác nhau có tổng không vượt quá N",
        "filename": "CAPXNYNHOHON.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại câu lạc bộ giải toán thông minh ở phường Cẩm Lệ, cô giáo chuẩn bị những tấm thẻ đánh "
            "số nguyên dương liên tiếp từ 1 trở đi rồi yêu cầu học sinh chọn một cặp hai số phân biệt (x, y) "
            "sao cho số thứ nhất nhỏ hơn số thứ hai (1 <= x < y) và tổng x + y không vượt quá giới hạn "
            "N cho trước. Khi N tăng vọt lên tới một tỷ, bạn Quang Huy muốn tìm công thức tính trực tiếp "
            "số cặp thỏa mãn mà không phải duyệt từng số."
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 3). Đếm số cặp số nguyên dương (x, y) thỏa mãn 1 <= x < y "
            "và x + y <= N."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số cặp (x, y) thỏa mãn điều kiện.",
        "constraints": "3 <= N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "5",
                "explanation": (
                    "Với x = 1 ta chọn được y thuộc 2, 3, 4 (3 cặp); với x = 2 ta chọn được duy nhất y = 3 (1 cặp). "
                    "Tổng cộng có 3 + 1 = 4 cặp số thỏa mãn."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Ứng với x = 1 có 4 cặp là (1,2), (1,3), (1,4), (1,5); ứng với x = 2 có 2 cặp là (2,3), (2,4). "
                    "Cộng lại ta thu được tất cả 4 + 2 = 6 cặp."
                ),
            },
        ],
        "steps": [
            "Với mỗi x cố định, y nhận mọi số nguyên từ x + 1 đến N - x nên số lượng giá trị y hợp lệ là N - 2 * x (khi N - 2 * x > 0).",
            "Đặt m = N // 2 là cận trên của số hạng trong tổng.",
            "Nếu N là số chẵn (N = 2 * m), tổng các số chẵn 2 + 4 + ... + (2 * m - 2) rút gọn thành m * (m - 1).",
            "Nếu N là số lẻ (N = 2 * m + 1), tổng các số lẻ 1 + 3 + ... + (2 * m - 1) rút gọn đúng bằng m * m.",
        ],
        "solution": (
            "# Rút gọn tổng số cặp (x, y) theo tính chẵn lẻ của N trong O(1)\n"
            "n = int(input())\n"
            "m = n // 2\n"
            "if n % 2 == 0:\n"
            "    print(m * (m - 1))\n"
            "else:\n"
            "    print(m * m)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("5", 1),
            ("6", 1),
            ("1000", 1),
            ("1001", 2),
            ("10000", 2),
            ("123456", 2),
            ("10000000", 2),
            ("999999999", 2),
            ("1000000000", 2),
        ],
    },
    # 28. DT066
    {
        "id": "DT066",
        "title": "Số cách chọn 4 bạn ghép thành 2 cặp cờ vua",
        "filename": "CHON2CAPDAU.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chiều chủ nhật tại câu lạc bộ cờ vua thiếu nhi ở phường Liên Chiểu có tất cả N bạn thành "
            "viên đăng ký thi đấu giao hữu. Thầy huấn luyện viên muốn chọn ra đúng 4 bạn rồi chia thành "
            "2 cặp đấu diễn ra song song trên hai bàn cờ giống hệt nhau, không phân biệt thứ tự hai bàn "
            "cũng như vị trí hai bạn trong cùng một bàn. Khi số lượng thành viên N lên tới mười triệu, "
            "số cách ghép 2 cặp đấu chia lấy dư cho 1000000007 bằng bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 4). Đếm số cách chọn 4 người từ N người và chia thành 2 cặp "
            "đấu không phân biệt thứ tự giữa 2 cặp hay thứ tự trong từng cặp; in kết quả chia lấy dư cho 10^9 + 7."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra một số nguyên là số cách ghép cặp chia lấy dư cho 10^9 + 7.",
        "constraints": "4 <= N <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 4 <= N <= 50.",
            "Subtest 2 (60%): 4 <= N <= 10^7.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Đánh số bốn bạn là 1, 2, 3, 4; bạn số 1 có 3 cách chọn đối thủ là 2, 3 hoặc 4 và hai bạn còn lại tự thành cặp thứ hai. "
                    "Như vậy có đúng 3 cách ghép hai cặp đấu khác nhau."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Có 5 cách chọn 1 bạn ngồi ngoài (tức 5 cách chọn nhóm 4 bạn tham gia thi đấu). "
                    "Mỗi nhóm 4 bạn có 3 cách ghép thành 2 cặp nên tổng cộng có 5 * 3 = 15 cách."
                ),
            },
        ],
        "steps": [
            "Chọn cặp đấu thứ nhất từ N bạn có cap1 = N * (N - 1) // 2 cách.",
            "Chọn cặp đấu thứ hai từ N - 2 bạn còn lại có cap2 = (N - 2) * (N - 3) // 2 cách.",
            "Vì không phân biệt thứ tự giữa hai cặp nên mỗi cách chia bị đếm lặp đúng 2 lần, suy ra số cách là (cap1 * cap2) // 2.",
            "Chia kết quả cho 1000000007 lấy phần dư rồi in ra màn hình.",
        ],
        "solution": (
            "# Chọn cặp thứ nhất, chọn cặp thứ hai từ số bạn còn lại rồi chia đôi để bỏ lặp thứ tự\n"
            "n = int(input())\n"
            "mod = 1000000007\n"
            "cap1 = n * (n - 1) // 2\n"
            "cap2 = (n - 2) * (n - 3) // 2\n"
            "kq = (cap1 * cap2 // 2) % mod\n"
            "print(kq)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4", 1),
            ("5", 1),
            ("6", 1),
            ("50", 1),
            ("51", 2),
            ("1000", 2),
            ("50000", 2),
            ("1234567", 2),
            ("9999999", 2),
            ("10000000", 2),
        ],
    },
]
