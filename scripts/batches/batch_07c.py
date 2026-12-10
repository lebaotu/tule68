# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A (Tiểu học - Python)
Đợt 7 - Phần 3 (7C): 25 bài gốc (MP037..MP042, LH036..LH042, TU036..TU041, TT036..TT041).
"""

PROBLEMS = [
    # 1. MP037
    {
        "id": "MP037",
        "title": "Trò chơi bắn bóng giảm nửa điểm",
        "filename": "BANBONGDIEM.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chiều chủ nhật, Minh Khang cùng nhóm bạn Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê ghé công viên 29 tháng 3 chơi trò bắn bóng bay. "
            "Cả dãy bóng nhiều màu treo thẳng hàng từ trái sang phải, trên mỗi quả đều ghi một số điểm thưởng riêng. "
            "Người chơi lần lượt bắn từng quả từ đầu hàng đến cuối hàng để tích điểm đổi quà. "
            "Luật chơi quy định quả bóng nào có điểm ghi nhỏ hơn quả liền trước sẽ bị tính khắt khe hơn. "
            "Hãy tính tổng điểm Minh Khang giành được sau khi bắn hết cả hàng."
        ),
        "requirement": (
            "Có N quả bóng xếp thành một hàng ngang theo thứ tự từ 1 đến N, quả bóng thứ i có điểm thưởng là số nguyên dương a_i. "
            "Người chơi bắn lần lượt từng quả từ quả 1 đến quả N theo quy tắc: "
            "quả thứ 1 luôn được cộng đủ a_1 điểm; "
            "với mỗi quả thứ i (2 <= i <= N), nếu a_i < a_{i-1} thì người chơi chỉ được cộng phần nguyên một nửa số điểm là a_i // 2, "
            "ngược lại (nếu a_i >= a_{i-1}) thì được cộng đủ a_i điểm. "
            "Hãy tính tổng số điểm người chơi đạt được sau khi bắn hết cả N quả bóng."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số điểm đạt được."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n10 12 7 7 4",
                "explanation": (
                    "Quả bóng đầu tiên mang lại đủ 10 điểm và quả thứ hai có 12 >= 10 nên cũng được cộng trọn 12 điểm. "
                    "Quả thứ ba có điểm 7 nhỏ hơn 12 nên chỉ cộng 7 // 2 = 3 điểm, còn quả thứ tư bằng 7 (không nhỏ hơn quả ngay trước) nên nhận đủ 7 điểm. "
                    "Quả cuối cùng có 4 < 7 nên cộng 4 // 2 = 2 điểm, đưa tổng điểm chung cuộc lên 10 + 12 + 3 + 7 + 2 = 34."
                ),
            },
            {
                "input": "4\n9 5 3 8",
                "explanation": (
                    "Quả đầu tiên đem về 9 điểm trọn vẹn, tiếp theo quả 5 nhỏ hơn 9 nên chỉ cộng 2 điểm. "
                    "Quả thứ ba có giá trị 3 nhỏ hơn 5 nên nhận 1 điểm, sau đó quả cuối 8 lớn hơn 3 nên được cộng đủ 8 điểm. "
                    "Cộng dồn bốn lượt bắn, người chơi thu được 9 + 2 + 1 + 8 = 20 điểm."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong = a[0]\n"
            "i = 1\n"
            "while i < n:\n"
            "    if a[i] < a[i - 1]:\n"
            "        tong = tong + (a[i] // 2)\n"
            "    else:\n"
            "        tong = tong + a[i]\n"
            "    i = i + 1\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n10 12 7 7 4", 1),
            ("4\n9 5 3 8", 1),
            ("1\n45", 1),
            ("6\n20 15 10 5 1 1", 1),
            ("8\n10 20 30 40 50 60 70 80", 2),
            ("10\n50 50 50 50 50 50 50 50 50 50", 2),
            ("12\n100 99 100 99 100 99 100 99 100 99 100 99", 2),
            ("500\n" + " ".join(str((i * 37) % 1000 + 1) for i in range(500)), 2),
            ("5000\n" + " ".join(str(5000 - i) for i in range(5000)), 2),
            ("20000\n" + " ".join(str(((i * 97 + 13) % 1000000) + 1) for i in range(20000)), 2),
        ],
    },
    # 2. MP038
    {
        "id": "MP038",
        "title": "Kiểm tra hành trình robot giao hàng",
        "filename": "HANHTRINHROBOT.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Tại câu lạc bộ Sáng tạo trẻ phường Thanh Khê, Bảo Trâm thử nghiệm chiếc xe robot giao hàng chạy trên đường ray thẳng. "
            "Đầu ray sát tường chắn đánh dấu vạch 0, còn thân ray kéo dài về phía bên phải theo các vạch chia đều. "
            "Trước khi xe chạy, nhóm nạp sẵn danh sách lệnh đi sang trái hoặc sang phải với số bước cụ thể. "
            "Nếu xe lùi vượt qua vạch 0 thì sẽ va vào tường làm hỏng cảm biến. "
            "Bảo Trâm cần kiểm tra xem toàn bộ hành trình có luôn an toàn hay không."
        ),
        "requirement": (
            "Robot giao hàng bắt đầu tại vị trí 0 trên trục số và thực hiện lần lượt N lệnh. "
            "Mỗi lệnh gồm một ký tự hướng và một số nguyên dương d_i: "
            "nếu hướng là 'P' (phải) thì vị trí robot tăng thêm d_i; "
            "nếu hướng là 'T' (trái) thì vị trí robot giảm đi d_i. "
            "Hãy kiểm tra xem trong suốt hành trình (sau khi thực hiện từng lệnh), vị trí của robot có luôn lớn hơn hoặc bằng 0 hay không. "
            "Nếu vị trí luôn >= 0 ở mọi thời điểm, in YES; ngược lại, nếu có ít nhất một thời điểm vị trí nhỏ hơn 0, in NO."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N là số lệnh điều khiển. "
            "N dòng tiếp theo, dòng thứ i chứa ký tự hướng ('T' hoặc 'P') và số nguyên dương d_i cách nhau bởi một dấu cách."
        ),
        "outputDesc": (
            "In YES nếu robot không bao giờ có vị trí nhỏ hơn 0 trong suốt hành trình, ngược lại in NO."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= d_i <= 10^6; ký tự hướng chỉ gồm 'T' hoặc 'P'.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= d_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= d_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\nP 5\nT 3\nP 2\nT 4",
                "explanation": (
                    "Xuất phát từ 0, sau hai lệnh đầu tiên robot tiến tới 5 rồi lùi về 2. "
                    "Tiếp đó robot tiến lên 4 rồi lùi 4 bước quay đúng về vạch 0. "
                    "Mọi vị trí trung gian đều không âm nên hành trình hoàn toàn hợp lệ, ta in YES."
                ),
            },
            {
                "input": "3\nP 4\nT 6\nP 5",
                "explanation": (
                    "Lệnh thứ nhất đưa robot đến vị trí 4, nhưng lệnh thứ hai lùi 6 bước khiến vị trí rơi xuống -2. "
                    "Dù lệnh cuối cùng đưa robot quay lại vị trí 3, robot đã từng đi qua vùng nhỏ hơn 0 trước đó. "
                    "Vì hành trình vi phạm giới hạn an toàn, chương trình in NO."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "vi_tri = 0\n"
            "hop_le = True\n"
            "for _ in range(n):\n"
            "    phan = input().split()\n"
            "    huong = phan[0]\n"
            "    buoc = int(phan[1])\n"
            "    if huong == 'P':\n"
            "        vi_tri = vi_tri + buoc\n"
            "    else:\n"
            "        vi_tri = vi_tri - buoc\n"
            "    if vi_tri < 0:\n"
            "        hop_le = False\n"
            "if hop_le:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "n = int(input())\n"
            "lenh = []\n"
            "for _ in range(n):\n"
            "    phan = input().split()\n"
            "    lenh.append((phan[0], int(phan[1])))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\nP 5\nT 3\nP 2\nT 4", 1),
            ("3\nP 4\nT 6\nP 5", 1),
            ("1\nT 1", 1),
            ("1\nP 100", 1),
            ("6\nP 10\nT 10\nP 1\nT 1\nP 5\nT 5", 2),
            ("5\nP 1000000\nT 500000\nT 500000\nP 2\nT 3", 2),
            ("6\nP 1000000\nP 1000000\nT 999999\nT 1000000\nT 1\nP 10", 2),
            ("400\n" + "\n".join("P 500" if i % 2 == 0 else "T 400" for i in range(400)), 2),
            ("4000\n" + "\n".join("P 100" for _ in range(2000)) + "\n" + "\n".join("T 100" for _ in range(2000)), 2),
            ("4001\n" + "\n".join("P 100" for _ in range(2000)) + "\n" + "\n".join("T 100" for _ in range(2000)) + "\nT 1", 2),
        ],
    },
    # 3. MP039
    {
        "id": "MP039",
        "title": "Đếm bội số để đủ mười chữ số",
        "filename": "DEMCUUCHUSO.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đêm trước chuyến dã ngoại bán đảo Sơn Trà, Gia Huy học sinh Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê trằn trọc khó ngủ. "
            "Thay vì đếm cừu như mọi khi, cậu bày trò tự nhẩm lần lượt các bội liên tiếp của một số nguyên dương yêu thích. "
            "Sau mỗi bội số đọc thầm, Gia Huy ghi nhớ hết các chữ số từ 0 đến 9 vừa xuất hiện. "
            "Cậu tự hẹn khi nào gom đủ cả mười chữ số khác nhau thì sẽ đi ngủ ngay. "
            "Hãy tìm số lần nhân đã thực hiện và con số cuối cùng cậu đọc được."
        ),
        "requirement": (
            "Cho một số nguyên dương N. Ta lần lượt xét các bội liên tiếp 1*N, 2*N, 3*N, ..., k*N theo thứ tự k = 1, 2, 3, ... "
            "Sau mỗi bước k, ta ghi nhận toàn bộ các chữ số thập phân xuất hiện trong số k*N vào tập các chữ số đã nhìn thấy. "
            "Quá trình dừng lại ngay tại bước k nhỏ nhất mà tập chữ số đã nhìn thấy chứa đủ tất cả 10 chữ số 0, 1, 2, 3, 4, 5, 6, 7, 8, 9. "
            "Hãy in ra hai số nguyên dương cách nhau bởi một dấu cách: số lần nhân k và số cuối cùng k*N."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương N."
        ),
        "outputDesc": (
            "Một dòng gồm hai số nguyên dương k và k*N cách nhau bởi một dấu cách."
        ),
        "constraints": "1 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "1",
                "explanation": (
                    "Các bội liên tiếp đọc ra lần lượt là 1, 2, 3, 4, 5, 6, 7, 8, 9 và 10. "
                    "Đến bước thứ 9 ta mới thấy chín chữ số khác 0, phải tới bước k = 10 khi gặp số 10 thì chữ số 0 mới xuất hiện để đủ cả mười chữ số. "
                    "Do đó hai số cần tìm lần lượt là 10 và 10."
                ),
            },
            {
                "input": "1692",
                "explanation": (
                    "Lần nhân thứ nhất cho số 1692 ghi nhận bốn chữ số 1, 2, 6, 9; lần nhân thứ hai cho số 3384 bổ sung thêm 3, 4, 8. "
                    "Đến lần nhân thứ ba được 5076, ba chữ số còn thiếu là 0, 5, 7 đồng thời xuất hiện giúp hoàn thành đủ mười chữ số. "
                    "Vậy quá trình dừng tại k = 3 với số cuối cùng là 5076."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "da_thay = set()\n"
            "k = 0\n"
            "so_cuoi = 0\n"
            "while len(da_thay) < 10:\n"
            "    k = k + 1\n"
            "    so_cuoi = k * n\n"
            "    tam = so_cuoi\n"
            "    while tam > 0:\n"
            "        da_thay.add(tam % 10)\n"
            "        tam = tam // 10\n"
            "print(k, so_cuoi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1", 1),
            ("92", 1),
            ("2", 1),
            ("11", 1),
            ("5", 2),
            ("125", 2),
            ("200", 2),
            ("999", 2),
            ("10000", 2),
            ("99999", 2),
        ],
    },
    # 4. MP040
    {
        "id": "MP040",
        "title": "Tổng thời gian chờ máy in",
        "filename": "HANGDOIIN.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trước giờ thi Kể chuyện sách tại Thư viện Khoa học Tổng hợp Đà Nẵng bên bờ sông Hàn, phòng trực chỉ có một máy in hoạt động. "
            "Các thầy cô lần lượt gửi nhiều tệp kịch bản và phiếu chấm vào máy theo thứ tự thời gian nối tiếp nhau. "
            "Mỗi tài liệu có thời điểm gửi rõ ràng và cần một khoảng thời gian riêng để in xong trọn vẹn. "
            "Nếu máy đang bận, lệnh gửi sau phải xếp hàng chờ tới lượt mình. "
            "Ban tổ chức muốn biết tổng thời gian chờ đợi của toàn bộ các yêu cầu in."
        ),
        "requirement": (
            "Có N yêu cầu in tài liệu được gửi đến máy in theo thứ tự thời điểm không giảm t_1 <= t_2 <= ... <= t_N (tính bằng giây). "
            "Yêu cầu thứ i cần d_i giây để in hoàn tất. Máy in chỉ xử lý từng yêu cầu một theo đúng thứ tự từ 1 đến N và không ngắt quãng giữa chừng: "
            "nếu máy đang rảnh tại thời điểm t_i thì yêu cầu thứ i được in ngay (thời gian chờ bằng 0) và xong lúc t_i + d_i; "
            "nếu máy đang bận đến thời điểm F > t_i thì yêu cầu thứ i phải chờ F - t_i giây, bắt đầu in lúc F và xong lúc F + d_i. "
            "Hãy tính tổng thời gian chờ đợi (tính bằng giây) của cả N yêu cầu."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "N dòng tiếp theo, dòng thứ i chứa hai số nguyên không âm t_i và d_i cách nhau bởi dấu cách (t_1 <= t_2 <= ... <= t_N)."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng thời gian chờ đợi của cả N yêu cầu."
        ),
        "constraints": "1 <= N <= 10^5; 0 <= t_1 <= t_2 <= ... <= t_N <= 10^9; 1 <= d_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; t_i <= 10^4; d_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; t_i <= 10^9; d_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "3\n0 4\n2 3\n5 2",
                "explanation": (
                    "Yêu cầu thứ nhất đến lúc giây 0 nên in ngay đến hết giây 4 mà không phải chờ. "
                    "Yêu cầu thứ hai đến lúc giây 2 phải chờ 2 giây đến giây 4 mới bắt đầu in và hoàn thành lúc giây 7. "
                    "Yêu cầu thứ ba đến lúc giây 5 chờ thêm 2 giây đến giây 7 mới được in, nên tổng thời gian chờ của cả ba yêu cầu là 0 + 2 + 2 = 4 giây."
                ),
            },
            {
                "input": "4\n1 5\n3 2\n10 4\n11 3",
                "explanation": (
                    "Yêu cầu 1 in từ giây 1 đến 6 (chờ 0), khiến yêu cầu 2 đến lúc 3 phải chờ 3 giây và in xong lúc 8. "
                    "Yêu cầu 3 đến lúc 10 khi máy đã rảnh nên in ngay đến giây 14 (chờ 0), còn yêu cầu 4 đến lúc 11 phải chờ 3 giây tới giây 14. "
                    "Tổng thời gian chờ đợi của cả bốn yêu cầu bằng 0 + 3 + 0 + 3 = 6 giây."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "thoi_diem_ranh = 0\n"
            "tong_cho = 0\n"
            "for _ in range(n):\n"
            "    t, d = map(int, input().split())\n"
            "    if t >= thoi_diem_ranh:\n"
            "        thoi_diem_ranh = t + d\n"
            "    else:\n"
            "        tong_cho = tong_cho + (thoi_diem_ranh - t)\n"
            "        thoi_diem_ranh = thoi_diem_ranh + d\n"
            "print(tong_cho)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "yeu_cau = []\n"
            "for _ in range(n):\n"
            "    t, d = map(int, input().split())\n"
            "    yeu_cau.append((t, d))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n0 4\n2 3\n5 2", 1),
            ("4\n1 5\n3 2\n10 4\n11 3", 1),
            ("1\n15 20", 1),
            ("4\n0 10\n0 10\n0 10\n0 10", 1),
            ("5\n1 2\n5 3\n10 4\n20 5\n30 1", 2),
            ("5\n999999000 500000\n999999000 500000\n999999100 300000\n999999200 200000\n999999500 100000", 2),
            ("6\n2 8\n3 4\n5 1\n20 10\n22 5\n25 5", 2),
            ("500\n" + "\n".join(f"{i * 3} {(i % 7) + 2}" for i in range(500)), 2),
            ("3000\n" + "\n".join(f"{i * 5} 10" for i in range(3000)), 2),
            ("10000\n" + "\n".join(f"{i * 10} {(i % 25) + 1}" for i in range(10000)), 2),
        ],
    },
    # 5. MP041
    {
        "id": "MP041",
        "title": "Bước nhảy tăng dần chạm đích",
        "filename": "NHAYTANGDAN.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong ngày hội STEM ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, gian hàng trò chơi điện tử do học sinh khóa trên lập trình thu hút đông đảo bạn nhỏ. "
            "Chú thỏ bông trên màn hình xuất phát tại vạch số 0 nằm trên đường thẳng dài vô tận hai phía. "
            "Mỗi lượt bấm nút, chú thỏ nhảy quãng đường dài hơn bước ngay trước đúng một đơn vị và có thể chọn tiến hoặc lùi. "
            "Cờ chiến thắng cắm tại một vạch đích rất xa phía trước. "
            "Các bạn muốn biết cần ít nhất bao nhiêu bước để đáp trúng lá cờ."
        ),
        "requirement": (
            "Một nhân vật bắt đầu ở vị trí 0 trên trục số nguyên. "
            "Ở bước thứ k (k = 1, 2, 3, ...), nhân vật phải di chuyển đúng k đơn vị theo một trong hai chiều: "
            "tiến về phía dương (cộng k vào vị trí hiện tại) hoặc lùi về phía âm (trừ k khỏi vị trí hiện tại). "
            "Cho số nguyên dương X là tọa độ vạch đích. "
            "Hãy tìm số bước nhảy ít nhất k sao cho sau đúng k bước, nhân vật có thể dừng chính xác tại vị trí X."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa số nguyên dương X."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số bước nhảy ít nhất để chạm đúng vị trí X."
        ),
        "constraints": "1 <= X <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X <= 10^5.",
            "Subtest 2 (60%): 1 <= X <= 10^12.",
        ],
        "examples": [
            {
                "input": "2",
                "explanation": (
                    "Sau 1 bước chỉ đến được 1 hoặc -1, còn sau 2 bước chỉ đến được các vị trí 3, 1, -1 hoặc -3 nên chưa thể đứng tại 2. "
                    "Với 3 bước, nhân vật nhảy tiến 1 bước tới 1, lùi 2 bước về -1 rồi tiến 3 bước để đáp đúng vào vị trí 2. "
                    "Như vậy số bước ít nhất cần dùng là 3."
                ),
            },
            {
                "input": "5",
                "explanation": (
                    "Tổng độ dài 3 bước đầu là 6 và 4 bước đầu là 10 đều khác tính chẵn lẻ với 5 nên không cách đổi chiều nào đưa nhân vật tới đúng 5. "
                    "Đến bước thứ 5, tổng năm bước là 15 cùng lẻ với 5 và ta có thể đi 1 + 2 + 3 + 4 - 5 = 5. "
                    "Vì thế số bước nhảy ít nhất là 5."
                ),
            },
        ],
        "solution": (
            "x = int(input())\n"
            "trai = 1\n"
            "phai = 2000000\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    if giua * (giua + 1) // 2 >= x:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "k = trai\n"
            "while (k * (k + 1) // 2 - x) % 2 != 0:\n"
            "    k = k + 1\n"
            "print(k)"
        ),
        "starterCode": (
            "x = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2", 1),
            ("5", 1),
            ("1", 1),
            ("10", 1),
            ("100", 2),
            ("99999", 2),
            ("1000000", 2),
            ("123456789", 2),
            ("500000000000", 2),
            ("1000000000000", 2),
        ],
    },
    # 6. MP042
    {
        "id": "MP042",
        "title": "Hộp bi rút theo chu kỳ ba bước",
        "filename": "HOPBIRUTBI.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Tại khu trải nghiệm khoa học gần công viên APEC Đà Nẵng, chiếc máy rút bi thủy tinh vận hành tự động theo chu trình cố định. "
            "Trong thùng chứa lớn ban đầu có sẵn rất nhiều viên bi xanh dương và bi đỏ rực. "
            "Mỗi chu kỳ, cánh tay máy thực hiện lần lượt ba bước gắp bi theo đúng thứ tự, bỏ qua bước nào không đủ bi. "
            "Máy dừng hẳn khi trọn một chu kỳ không gắp thêm được viên nào nữa. "
            "Hoàng Nam muốn tính số chu kỳ chạy đủ cả ba bước và số bi mỗi màu còn dư."
        ),
        "requirement": (
            "Một hộp chứa A viên bi Xanh và B viên bi Đỏ. Máy rút bi hoạt động lặp đi lặp lại theo từng chu kỳ, mỗi chu kỳ gồm đúng 3 bước theo thứ tự cố định: "
            "bước 1 rút 2 bi Xanh (nếu hiện còn ít nhất 2 bi Xanh, ngược lại bỏ qua); "
            "bước 2 rút 2 bi Đỏ (nếu hiện còn ít nhất 2 bi Đỏ, ngược lại bỏ qua); "
            "bước 3 rút 1 bi Xanh và 1 bi Đỏ (nếu hiện còn ít nhất 1 bi Xanh và 1 bi Đỏ, ngược lại bỏ qua). "
            "Một chu kỳ được gọi là đầy đủ nếu cả 3 bước trong chu kỳ đó đều được thực hiện. "
            "Quá trình kết thúc ngay sau một chu kỳ không thực hiện được bước nào. "
            "Hãy in số chu kỳ đầy đủ và số bi Xanh, bi Đỏ còn dư khi dừng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương A và B cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng đầu tiên in một số nguyên không âm là tổng số chu kỳ đầy đủ đã thực hiện. "
            "Dòng thứ hai in hai số nguyên không âm cách nhau bởi một dấu cách lần lượt là số bi Xanh và số bi Đỏ còn dư."
        ),
        "constraints": "1 <= A, B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^5.",
            "Subtest 2 (60%): 1 <= A, B <= 10^12.",
        ],
        "examples": [
            {
                "input": "7 8",
                "explanation": (
                    "Hai chu kỳ đầu tiên đều thực hiện trọn cả ba bước, mỗi chu kỳ tiêu tốn 3 bi Xanh và 3 bi Đỏ nên sau đó còn lại 1 bi Xanh và 2 bi Đỏ. "
                    "Sang chu kỳ thứ ba, bước 1 bị bỏ qua, bước 2 rút 2 bi Đỏ làm hết bi Đỏ nên bước 3 cũng bị bỏ qua. "
                    "Từ đó không rút thêm được nữa, vậy có 2 chu kỳ đầy đủ và còn dư 1 bi Xanh, 0 bi Đỏ."
                ),
            },
            {
                "input": "4 10",
                "explanation": (
                    "Chu kỳ thứ nhất thực hiện đủ ba bước làm hộp còn 1 bi Xanh và 7 bi Đỏ. "
                    "Ở chu kỳ thứ hai, bước 1 bỏ qua, bước 2 rút 2 bi Đỏ (còn 1 và 5), bước 3 rút 1 Xanh và 1 Đỏ (còn 0 và 4). "
                    "Hai chu kỳ tiếp theo mỗi chu kỳ rút tiếp 2 bi Đỏ cho đến khi hết sạch, nên tổng có 1 chu kỳ đầy đủ và dư 0 0."
                ),
            },
        ],
        "solution": (
            "a, b = map(int, input().split())\n"
            "chu_ky_du = min(a // 3, b // 3)\n"
            "con_a = a - 3 * chu_ky_du\n"
            "con_b = b - 3 * chu_ky_du\n"
            "while con_a > 0 and con_b > 0:\n"
            "    if con_a >= 2:\n"
            "        con_a = con_a - 2\n"
            "    if con_b >= 2:\n"
            "        con_b = con_b - 2\n"
            "    if con_a >= 1 and con_b >= 1:\n"
            "        con_a = con_a - 1\n"
            "        con_b = con_b - 1\n"
            "if con_a == 0:\n"
            "    con_b = con_b % 2\n"
            "if con_b == 0:\n"
            "    con_a = con_a % 2\n"
            "print(chu_ky_du)\n"
            "print(con_a, con_b)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7 8", 1),
            ("4 10", 1),
            ("1 1", 1),
            ("2 1", 1),
            ("9 9", 2),
            ("100 3", 2),
            ("5 1000000", 2),
            ("999999999999 999999999998", 2),
            ("1000000000000 300000000001", 2),
            ("1000000000000 1000000000000", 2),
        ],
    },
    # 7. LH036
    {
        "id": "LH036",
        "title": "Tổng các ô trên viền bảng số",
        "filename": "TONGVIENBANG.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hưởng ứng tuần lễ lớp học xanh ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, lớp 5A làm một bảng ô vuông lớn bằng bìa cứng treo cuối phòng. "
            "Mỗi ô trên bảng đại diện cho một chậu cây nhỏ kèm con số điểm thi đua riêng của tổ chăm sóc. "
            "Cô giáo quyết định trao phần thưởng dựa trên tổng điểm của tất cả các chậu cây nằm dọc theo đường viền ngoài cùng của bảng. "
            "Những ô nằm tại các góc khung đương nhiên chỉ được cộng đúng một lần. "
            "Hãy giúp lớp tính tổng điểm phần viền đó."
        ),
        "requirement": (
            "Cho một bảng số hình chữ nhật gồm M hàng và N cột chứa các số nguyên không âm. "
            "Một ô được gọi là nằm trên viền ngoài cùng của bảng nếu nó thuộc hàng đầu tiên (hàng 1), hàng cuối cùng (hàng M), cột đầu tiên (cột 1) hoặc cột cuối cùng (cột N). "
            "Hãy tính tổng giá trị của tất cả các ô nằm trên viền ngoài cùng của bảng, đảm bảo mỗi ô chỉ được cộng đúng một lần (kể cả khi bảng chỉ có 1 hàng hoặc 1 cột)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng chứa N số nguyên không âm cách nhau bởi dấu cách mô tả bảng số."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng các ô trên viền ngoài cùng của bảng."
        ),
        "constraints": "1 <= M, N <= 100; giá trị mỗi ô từ 0 đến 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 10.",
            "Subtest 2 (60%): 1 <= M, N <= 100.",
        ],
        "examples": [
            {
                "input": "3 3\n1 2 3\n4 5 6\n7 8 9",
                "explanation": (
                    "Trong bảng vuông 3 hàng 3 cột, duy nhất ô chính giữa mang giá trị 5 là không chạm vào cạnh biên nào. "
                    "Tám ô còn lại trên viền ngoài gồm 1, 2, 3, 4, 6, 7, 8, 9. "
                    "Cộng tám ô này lại ta thu được tổng bằng 40."
                ),
            },
            {
                "input": "2 4\n3 1 4 2\n5 0 2 1",
                "explanation": (
                    "Vì bảng chỉ có đúng 2 hàng nên toàn bộ các ô ở hàng trên và hàng dưới đều nằm ngay trên đường viền ngoài cùng. "
                    "Tổng hàng đầu là 3 + 1 + 4 + 2 = 10 và tổng hàng thứ hai là 5 + 0 + 2 + 1 = 8. "
                    "Như vậy tổng tất cả các ô trên viền của bảng bằng 18."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "tong_vien = 0\n"
            "for r in range(m):\n"
            "    hang = list(map(int, input().split()))\n"
            "    for c in range(n):\n"
            "        if r == 0 or r == m - 1 or c == 0 or c == n - 1:\n"
            "            tong_vien = tong_vien + hang[c]\n"
            "print(tong_vien)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 3\n1 2 3\n4 5 6\n7 8 9", 1),
            ("2 4\n3 1 4 2\n5 0 2 1", 1),
            ("1 1\n99", 1),
            ("1 5\n4 7 2 8 6", 1),
            ("5 1\n10\n20\n30\n40\n50", 2),
            ("4 4\n1 1 1 1\n1 9 9 1\n1 9 9 1\n1 1 1 1", 2),
            ("5 6\n" + "\n".join(" ".join(str((r + 1) * (c + 2)) for c in range(6)) for r in range(5)), 2),
            ("20 20\n" + "\n".join(" ".join(str((r * 7 + c * 3) % 50) for c in range(20)) for r in range(20)), 2),
            ("50 40\n" + "\n".join(" ".join(str((r + c) % 100 + 1) for c in range(40)) for r in range(50)), 2),
            ("100 100\n" + "\n".join(" ".join("1000" if (r == 0 or r == 99 or c == 0 or c == 99) else "99999" for c in range(100)) for r in range(100)), 2),
        ],
    },
    # 8. LH037
    {
        "id": "LH037",
        "title": "Vạch sơn và diện tích sân bóng mini",
        "filename": "SANBONGMINI.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sân cỏ nhân tạo ở Trung tâm Thể thao phường Sơn Trà đang hoàn thiện để đón giải bóng đá nhi đồng hè thành phố Đà Nẵng. "
            "Mặt sân hình chữ nhật có chiều dài lớn hơn chiều rộng và luôn là số mét chẵn để chia đôi cân xứng. "
            "Đội thi công sơn trắng bốn đường biên xung quanh sân cùng một vạch giữa sân song song với chiều rộng nhằm chia sân thành hai nửa bằng nhau. "
            "Ban quản lý cần tính tổng chiều dài các đường sơn trắng và diện tích mỗi nửa sân."
        ),
        "requirement": (
            "Cho sân bóng mini hình chữ nhật có chiều dài D mét và chiều rộng R mét (D > R và D là số nguyên dương chẵn). "
            "Người ta kẻ vạch sơn dọc theo 4 cạnh biên ngoài cùng của sân và thêm đúng 1 vạch thẳng chia đôi sân theo chiều dài (vạch này dài đúng R mét, chia sân thành hai nửa hình chữ nhật bằng nhau). "
            "Hãy tính và in ra hai số nguyên dương cách nhau bởi dấu cách: "
            "tổng chiều dài tất cả các vạch sơn (mét) và diện tích của mỗi nửa sân (mét vuông)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương D và R cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng gồm hai số nguyên dương cách nhau bởi một dấu cách lần lượt là tổng chiều dài vạch sơn và diện tích mỗi nửa sân."
        ),
        "constraints": "2 <= R < D <= 10^6; D là số nguyên dương chẵn.",
        "subtests": [
            "Subtest 1 (40%): 2 <= R < D <= 1000.",
            "Subtest 2 (60%): 2 <= R < D <= 10^6.",
        ],
        "examples": [
            {
                "input": "20 12",
                "explanation": (
                    "Chu vi bốn cạnh biên của sân là 2 * (20 + 12) = 64 mét, cộng thêm vạch giữa dài 12 mét cho tổng chiều dài vạch sơn bằng 76 mét. "
                    "Mỗi nửa sân là hình chữ nhật kích thước 10 mét nhân 12 mét nên có diện tích bằng 120 mét vuông. "
                    "Hai số tương ứng thu được là 76 và 120."
                ),
            },
            {
                "input": "40 25",
                "explanation": (
                    "Hai cạnh dài góp 80 mét và ba đoạn rộng (hai biên ngang cộng vạch giữa) góp 75 mét, nên tổng độ dài vạch sơn là 155 mét. "
                    "Chiều dài mỗi nửa sân bằng 20 mét nhân với chiều rộng 25 mét tạo ra diện tích 500 mét vuông. "
                    "Vậy kết quả cần in gồm 155 và 500."
                ),
            },
        ],
        "solution": (
            "d, r = map(int, input().split())\n"
            "tong_vach = 2 * d + 3 * r\n"
            "dien_tich_nua = (d // 2) * r\n"
            "print(tong_vach, dien_tich_nua)"
        ),
        "starterCode": (
            "d, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("20 12", 1),
            ("40 25", 1),
            ("4 2", 1),
            ("100 50", 1),
            ("500 321", 2),
            ("1000 999", 2),
            ("12000 8500", 2),
            ("250000 123456", 2),
            ("999998 500000", 2),
            ("1000000 999999", 2),
        ],
    },
    # 9. LH038
    {
        "id": "LH038",
        "title": "Đếm số đảo cô lập trên bản đồ lưới",
        "filename": "DAOCOLAP.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tiết Địa lý ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, lớp Khánh Linh quan sát bản đồ vùng biển miền Trung được chia thành lưới ô vuông đều đặn. "
            "Mỗi ô trên lưới thể hiện mặt nước biển hoặc một mỏm đất nhô lên khỏi sóng. "
            "Các bạn rất thích thú với những mỏm đất nhỏ nằm đơn độc giữa biển, không chạm cạnh với bất kỳ ô đất nào ở bốn phía trên, dưới, trái, phải. "
            "Cả nhóm gọi chúng là đảo cô lập và muốn đếm thật chuẩn số lượng trên bản đồ."
        ),
        "requirement": (
            "Cho một bản đồ lưới kích thước M hàng, N cột gồm các ký tự '0' (biển) và '1' (đất liền). "
            "Một ô đất '1' tại vị trí (r, c) được gọi là đảo cô lập nếu không có ô đất '1' nào nằm trong tối đa 4 ô kề cạnh với nó "
            "(ô ngay phía trên, ngay phía dưới, ngay bên trái và ngay bên phải; không xét các ô chéo góc). "
            "Hãy đếm tổng số đảo cô lập xuất hiện trên bản đồ."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương M và N cách nhau bởi dấu cách. "
            "M dòng tiếp theo, mỗi dòng là một xâu có đúng N ký tự chỉ gồm '0' và '1'."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là số đảo cô lập trên bản đồ."
        ),
        "constraints": "1 <= M, N <= 100.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 15.",
            "Subtest 2 (60%): 1 <= M, N <= 100.",
        ],
        "examples": [
            {
                "input": "3 4\n1010\n0001\n1100",
                "explanation": (
                    "Các ô '1' ở hàng 1 cột 1, hàng 1 cột 3 và hàng 2 cột 4 đều có mọi ô kề cạnh là '0' nên cả ba đều là đảo cô lập. "
                    "Riêng hai ô '1' ở hàng 3 cột 1 và hàng 3 cột 2 nằm sát cạnh nhau nên không ô nào được tính là cô lập. "
                    "Như vậy toàn bản đồ có đúng 3 đảo cô lập."
                ),
            },
            {
                "input": "3 3\n110\n001\n100",
                "explanation": (
                    "Hai ô '1' trên hàng đầu tiên liền kề nhau theo chiều ngang nên bị loại bỏ khỏi danh sách cô lập. "
                    "Hai ô '1' ở hàng 2 cột 3 và hàng 3 cột 1 chỉ tiếp xúc với nước biển theo bốn hướng trên, dưới, trái, phải. "
                    "Tổng cộng trên bản đồ có 2 đảo cô lập."
                ),
            },
        ],
        "solution": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for _ in range(m):\n"
            "    luoi.append(input().strip())\n"
            "dem = 0\n"
            "for r in range(m):\n"
            "    for c in range(n):\n"
            "        if luoi[r][c] == '1':\n"
            "            co_lap = True\n"
            "            if r > 0 and luoi[r - 1][c] == '1':\n"
            "                co_lap = False\n"
            "            if r + 1 < m and luoi[r + 1][c] == '1':\n"
            "                co_lap = False\n"
            "            if c > 0 and luoi[r][c - 1] == '1':\n"
            "                co_lap = False\n"
            "            if c + 1 < n and luoi[r][c + 1] == '1':\n"
            "                co_lap = False\n"
            "            if co_lap:\n"
            "                dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "luoi = []\n"
            "for _ in range(m):\n"
            "    luoi.append(input().strip())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4\n1010\n0001\n1100", 1),
            ("3 3\n110\n001\n100", 1),
            ("1 1\n1", 1),
            ("1 6\n101101", 1),
            ("4 4\n1010\n0101\n1010\n0101", 2),
            ("4 4\n1111\n1111\n1111\n1111", 2),
            ("5 1\n1\n0\n1\n1\n0", 2),
            ("20 20\n" + "\n".join("".join("1" if (r + c) % 2 == 0 else "0" for c in range(20)) for r in range(20)), 2),
            ("50 50\n" + "\n".join("".join("1" if (r * 3 + c * 5) % 7 == 0 else "0" for c in range(50)) for r in range(50)), 2),
            ("100 100\n" + "\n".join("".join("1" if (r % 3 == 0 and c % 3 == 0) or (r == 50 and c < 20) else "0" for c in range(100)) for r in range(100)), 2),
        ],
    },
    # 10. LH039
    {
        "id": "LH039",
        "title": "Xoay bảng vuông chín mươi độ",
        "filename": "XOAYBANG90.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Tại triển lãm toán học phường Ngũ Hành Sơn, lớp Đức Anh trưng bày một tấm bảng gỗ hình vuông gắn đầy các thẻ số từ tính. "
            "Nhờ trục quay phía sau, người xem có thể xoay cả tấm bảng một góc đúng chín mươi độ theo chiều kim đồng hồ để tạo bố cục mới. "
            "Ban giám khảo đố khách tham quan tính nhẩm nhanh mà không chạm tay vào trục xoay. "
            "Cần tìm tổng các số ở hàng trên cùng và tổng các số ở cột ngoài cùng bên phải sau khi bảng xoay xong."
        ),
        "requirement": (
            "Cho bảng vuông kích thước N x N chứa các số nguyên không âm. "
            "Thực hiện xoay toàn bộ bảng một góc 90 độ theo chiều kim đồng hồ để thu được bảng vuông mới kích thước N x N. "
            "Hãy tính và in ra hai giá trị trên hai dòng riêng biệt: "
            "dòng thứ nhất là tổng tất cả các phần tử thuộc hàng đầu tiên (hàng trên cùng) của bảng sau khi xoay; "
            "dòng thứ hai là tổng tất cả các phần tử thuộc cột cuối cùng (cột bên phải ngoài cùng) của bảng sau khi xoay."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "N dòng tiếp theo, mỗi dòng chứa N số nguyên không âm cách nhau bởi dấu cách là các phần tử của bảng ban đầu."
        ),
        "outputDesc": (
            "Dòng đầu tiên in tổng các phần tử hàng đầu tiên sau khi xoay. "
            "Dòng thứ hai in tổng các phần tử cột cuối cùng sau khi xoay."
        ),
        "constraints": "2 <= N <= 50; giá trị mỗi phần tử từ 0 đến 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10.",
            "Subtest 2 (60%): 2 <= N <= 50.",
        ],
        "examples": [
            {
                "input": "3\n1 2 3\n4 5 6\n7 8 9",
                "explanation": (
                    "Sau khi xoay bảng 3 x 3 theo chiều kim đồng hồ 90 độ, ba hàng mới lần lượt là (7, 4, 1), (8, 5, 2) và (9, 6, 3). "
                    "Hàng đầu tiên gồm các số 7, 4, 1 có tổng bằng 12. "
                    "Cột cuối cùng gồm các số 1, 2, 3 có tổng bằng 6."
                ),
            },
            {
                "input": "2\n5 10\n3 8",
                "explanation": (
                    "Xoay bảng 2 x 2 thuận chiều kim đồng hồ 90 độ tạo thành hai hàng mới là (3, 5) và (8, 10). "
                    "Tổng các phần tử ở hàng đầu tiên là 3 + 5 = 8. "
                    "Tổng các phần tử ở cột cuối cùng là 5 + 10 = 15."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = []\n"
            "for _ in range(n):\n"
            "    a.append(list(map(int, input().split())))\n"
            "xoay = []\n"
            "for r in range(n):\n"
            "    hang_moi = []\n"
            "    for c in range(n):\n"
            "        hang_moi.append(a[n - 1 - c][r])\n"
            "    xoay.append(hang_moi)\n"
            "tong_hang_dau = sum(xoay[0])\n"
            "tong_cot_cuoi = 0\n"
            "for r in range(n):\n"
            "    tong_cot_cuoi = tong_cot_cuoi + xoay[r][n - 1]\n"
            "print(tong_hang_dau)\n"
            "print(tong_cot_cuoi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = []\n"
            "for _ in range(n):\n"
            "    a.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3\n1 2 3\n4 5 6\n7 8 9", 1),
            ("2\n5 10\n3 8", 1),
            ("2\n0 7\n0 9", 1),
            ("4\n2 4 6 8\n1 3 5 7\n9 0 2 4\n5 5 5 5", 1),
            ("5\n" + "\n".join(" ".join(str((r * 5 + c + 1) * 2) for c in range(5)) for r in range(5)), 2),
            ("10\n" + "\n".join(" ".join(str((r + 1) * 10 + c) for c in range(10)) for r in range(10)), 2),
            ("20\n" + "\n".join(" ".join(str((r * 13 + c * 7) % 1000) for c in range(20)) for r in range(20)), 2),
            ("30\n" + "\n".join(" ".join(str((r * 17 + c * 11) % 5000) for c in range(30)) for r in range(30)), 2),
            ("40\n" + "\n".join(" ".join(str(100000 if c == 0 else (50000 if r == 0 else 1)) for c in range(40)) for r in range(40)), 2),
            ("50\n" + "\n".join(" ".join(str((r * 31 + c * 19) % 100000) for c in range(50)) for r in range(50)), 2),
        ],
    },
    # 11. LH040
    {
        "id": "LH040",
        "title": "Chu vi hình ghép từ các ô vuông",
        "filename": "CHUVIHINHGHEP.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhóm mỹ thuật Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê cắt sẵn nhiều tấm bìa hình vuông đủ kích cỡ để dựng mô hình dãy nhà ven sông Hàn. "
            "Các bạn đặt tất cả những tấm bìa này sát cạnh nhau từ trái sang phải sao cho cạnh đáy nằm thẳng hàng trên cùng một mép bàn. "
            "Hai tấm đứng liền kề ghép kín khít theo phần cạnh đứng chung giữa chúng. "
            "Để dán dây đèn trang trí dọc đường viền bên ngoài cùng, nhóm cần tính thật chuẩn tổng chiều dài đường bao của cả mô hình."
        ),
        "requirement": (
            "Cho N hình vuông có độ dài cạnh lần lượt là a_1, a_2, ..., a_N xếp sát cạnh nhau theo thứ tự từ trái sang phải trên cùng một đường thẳng đáy nằm ngang "
            "(cạnh dưới của cả N hình vuông nằm trên cùng đường thẳng đáy, không có khe hở giữa hai hình vuông liên tiếp). "
            "Hãy tính chu vi đường bao ngoài cùng của toàn bộ hình phẳng ghép được (không tính các đoạn biên chung nằm bên trong giữa hai hình vuông kề nhau)."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là chu vi đường bao ngoài của hình ghép."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "2\n3 5",
                "explanation": (
                    "Tổng chu vi hai hình vuông rời nhau là 4 * 3 + 4 * 5 = 32 đơn vị. "
                    "Khi đặt sát cạnh nhau, hai hình có chung một đoạn thẳng đứng dài 3 đơn vị bị ẩn vào bên trong nên mất đi 2 * 3 = 6 đơn vị ở đường bao ngoài. "
                    "Chu vi ngoài cùng của hình ghép bằng 32 - 6 = 26."
                ),
            },
            {
                "input": "3\n4 2 4",
                "explanation": (
                    "Cạnh đáy dưới dài 4 + 2 + 4 = 10 và các cạnh nằm ngang phía trên cũng có tổng bằng 10. "
                    "Hai mép đứng ngoài cùng bên trái và bên phải lần lượt dài 4 và 4, cộng thêm hai bậc đứng chênh lệch ở giữa là |4 - 2| = 2 và |2 - 4| = 2. "
                    "Tổng chu vi đường bao ngoài thu được bằng 10 + 10 + 4 + 4 + 2 + 2 = 32."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "chu_vi = 4 * sum(a)\n"
            "for i in range(n - 1):\n"
            "    giao = a[i]\n"
            "    if a[i + 1] < giao:\n"
            "        giao = a[i + 1]\n"
            "    chu_vi = chu_vi - 2 * giao\n"
            "print(chu_vi)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2\n3 5", 1),
            ("3\n4 2 4", 1),
            ("1\n17", 1),
            ("5\n6 6 6 6 6", 1),
            ("6\n1 2 3 4 5 6", 2),
            ("6\n10 1 10 1 10 1", 2),
            ("5\n1000000 500000 1000000 250000 1000000", 2),
            ("500\n" + " ".join(str((i * 23) % 1000 + 1) for i in range(500)), 2),
            ("5000\n" + " ".join(str(1000000 if i % 2 == 0 else 1) for i in range(5000)), 2),
            ("20000\n" + " ".join(str(((i * 41 + 7) % 500000) + 1) for i in range(20000)), 2),
        ],
    },
    # 12. LH041
    {
        "id": "LH041",
        "title": "Đếm ô tô màu theo đường chéo",
        "filename": "TOMAUDUONGCHEO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại dự án lát gạch quảng trường khu đô thị Hòa Xuân phường Cẩm Lệ, kiến trúc sư thiết kế một sân vuông cỡ lớn chia thành nhiều hàng và cột bằng nhau. "
            "Các hàng đánh số từ trên xuống dưới và các cột đánh số từ trái sang phải, đều bắt đầu từ 1. "
            "Đội thợ lát gạch màu xanh lam cho mọi vị trí có tổng chỉ số hàng và cột không vượt quá một ngưỡng quy định. "
            "Hãy giúp công trình tính chính xác số viên gạch xanh lam cần chuẩn bị."
        ),
        "requirement": (
            "Cho bảng ô vuông kích thước N x N với các hàng đánh số từ 1 đến N (từ trên xuống dưới) và các cột đánh số từ 1 đến N (từ trái sang phải). "
            "Người ta tô màu tất cả các ô ở hàng r, cột c thỏa mãn điều kiện r + c <= K (với 2 <= K <= 2*N). "
            "Hãy đếm chính xác tổng số ô vuông được tô màu trên bảng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số ô được tô màu."
        ),
        "constraints": "1 <= N <= 10^9; 2 <= K <= 2 * N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 4",
                "explanation": (
                    "Trên bảng 3 x 3, các ô thỏa mãn r + c <= 4 gồm: hàng 1 có 3 ô (1,1), (1,2), (1,3); hàng 2 có 2 ô (2,1), (2,2); hàng 3 có 1 ô (3,1). "
                    "Các ô còn lại đều có tổng chỉ số từ 5 trở lên nên không được tô màu. "
                    "Cộng cả ba hàng lại ta đếm được 3 + 2 + 1 = 6 ô được tô màu."
                ),
            },
            {
                "input": "4 6",
                "explanation": (
                    "Bảng 4 x 4 có tất cả 16 ô vuông. "
                    "Những ô không được tô phải có r + c >= 7, chỉ gồm ba ô ở góc dưới bên phải là (3,4), (4,3) và (4,4). "
                    "Lấy tổng số ô trừ đi phần chưa tô cho ta 16 - 3 = 13 ô được tô màu."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "if k <= n + 1:\n"
            "    ket_qua = (k - 1) * k // 2\n"
            "else:\n"
            "    thieu = 2 * n - k\n"
            "    ket_qua = n * n - thieu * (thieu + 1) // 2\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4", 1),
            ("4 6", 1),
            ("1 2", 1),
            ("5 10", 1),
            ("10 2", 2),
            ("100 101", 2),
            ("100 150", 2),
            ("1000000 1000001", 2),
            ("1000000000 1500000000", 2),
            ("1000000000 2000000000", 2),
        ],
    },
    # 13. LH042
    {
        "id": "LH042",
        "title": "Cắt khối gỗ thành các hình lập phương",
        "filename": "CATKHOIGO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ở xưởng mộc truyền thống xã Hòa Vang, chú thợ vừa xẻ xong một khối gỗ mít hình hộp chữ nhật vuông vức. "
            "Chú dự định cưa trọn khối gỗ thành thật nhiều khối lập phương giống hệt nhau để sơn chữ cái tặng các trường mầm non Đà Nẵng. "
            "Để không lãng phí mẩu gỗ vụn nào mà khối đồ chơi vẫn thật lớn, chú muốn chọn độ dài cạnh lập phương nguyên dương lớn nhất có thể. "
            "Em hãy tính cạnh mỗi khối lập phương và tổng số khối cắt được."
        ),
        "requirement": (
            "Cho khối gỗ hình hộp chữ nhật có ba kích thước nguyên dương là A, B và C. "
            "Cần chia toàn bộ khối gỗ thành các khối lập phương giống hệt nhau có độ dài cạnh nguyên dương g lớn nhất có thể sao cho không thừa bất kỳ phần gỗ nào. "
            "Hãy in hai số nguyên dương cách nhau bởi dấu cách: độ dài cạnh g lớn nhất và tổng số khối lập phương cắt được."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng gồm hai số nguyên dương cách nhau bởi một dấu cách lần lượt là cạnh khối lập phương lớn nhất và tổng số khối lập phương thu được."
        ),
        "constraints": "1 <= A, B, C <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 10^6.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 12 18",
                "explanation": (
                    "Ước chung lớn nhất của ba kích thước 6, 12 và 18 là 6 nên cạnh lập phương lớn nhất có thể cắt là 6. "
                    "Theo ba chiều ta chia được lần lượt 1, 2 và 3 phần bằng nhau mà không dư gỗ. "
                    "Tổng số khối lập phương thu được bằng 1 * 2 * 3 = 6 khối."
                ),
            },
            {
                "input": "12 20 8",
                "explanation": (
                    "Cạnh lớn nhất cùng chia hết 12, 20 và 8 là 4. "
                    "Khối gỗ được chia thành 3 đoạn theo chiều dài, 5 đoạn theo chiều rộng và 2 đoạn theo chiều cao. "
                    "Nhân ba chiều lại ta có 3 * 5 * 2 = 30 khối lập phương cạnh 4."
                ),
            },
        ],
        "solution": (
            "a, b, c = map(int, input().split())\n"
            "x = a\n"
            "y = b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "z = c\n"
            "while z > 0:\n"
            "    x, z = z, x % z\n"
            "g = x\n"
            "so_khoi = (a // g) * (b // g) * (c // g)\n"
            "print(g, so_khoi)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("6 12 18", 1),
            ("12 20 8", 1),
            ("1 1 1", 1),
            ("7 11 13", 1),
            ("100 100 100", 2),
            ("240000 360000 600000", 2),
            ("1000000 500000 250000", 2),
            ("1000000000 1000000000 1000000000", 2),
            ("999999937 999999929 999999893", 2),
            ("720000000 480000000 360000000", 2),
        ],
    },
    # 14. TU036
    {
        "id": "TU036",
        "title": "Nhân đôi bài cao và bỏ bài thấp nhất",
        "filename": "NHANDOIBOTHAP.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối đợt ôn luyện Tin học ở Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê, mỗi học sinh hoàn thành một danh sách bài tập với điểm thưởng riêng. "
            "Trước khi chốt bảng tổng kết, thầy giáo phát cho mỗi em đúng hai tấm thẻ quyền năng đặc biệt. "
            "Thẻ thứ nhất cho phép nhân đôi điểm của một bài tùy chọn, thẻ thứ hai buộc bỏ qua không tính điểm của một bài khác. "
            "Bạn Nhật Minh muốn dùng hai tấm thẻ thật khéo để thu về tổng điểm lớn nhất."
        ),
        "requirement": (
            "Cho danh sách N bài tập (N >= 2) có điểm thưởng lần lượt là p_1, p_2, ..., p_N. "
            "Em cần thực hiện đồng thời đúng hai thao tác trên hai bài tập khác nhau: "
            "chọn một bài tập để nhân đôi điểm thưởng của nó và chọn một bài tập khác để loại bỏ (không tính vào tổng). "
            "Các bài tập còn lại giữ nguyên điểm ban đầu. "
            "Hãy tính tổng số điểm lớn nhất có thể đạt được."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N (N >= 2). "
            "Dòng thứ hai chứa N số nguyên dương p_1, p_2, ..., p_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng điểm lớn nhất có thể đạt được."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= p_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500; 1 <= p_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= p_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4\n5 8 3 10",
                "explanation": (
                    "Để tổng điểm lớn nhất, ta dùng thẻ nhân đôi cho bài cao nhất là 10 thành 20 và bỏ bài thấp nhất là 3. "
                    "Hai bài còn lại giữ nguyên 5 điểm và 8 điểm. "
                    "Tổng điểm lớn nhất đạt được bằng 5 + 8 + 20 = 33."
                ),
            },
            {
                "input": "3\n7 7 4",
                "explanation": (
                    "Ta chọn một trong hai bài 7 điểm để nhân đôi thành 14 điểm, giữ nguyên bài 7 điểm kia và bỏ bài 4 điểm. "
                    "Tổng điểm thu được là 14 + 7 = 21. "
                    "Mọi cách chọn hai bài khác đều cho tổng nhỏ hơn 21."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "p = list(map(int, input().split()))\n"
            "tong = 0\n"
            "lon_nhat = p[0]\n"
            "nho_nhat = p[0]\n"
            "for x in p:\n"
            "    tong = tong + x\n"
            "    if x > lon_nhat:\n"
            "        lon_nhat = x\n"
            "    if x < nho_nhat:\n"
            "        nho_nhat = x\n"
            "ket_qua = tong + lon_nhat - nho_nhat\n"
            "print(ket_qua)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "p = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n5 8 3 10", 1),
            ("3\n7 7 4", 1),
            ("2\n15 25", 1),
            ("5\n9 9 9 9 9", 1),
            ("6\n1 2 3 4 5 6", 2),
            ("5\n1000000 1 500000 1000000 1", 2),
            ("10\n42 17 88 9 63 25 91 14 77 30", 2),
            ("500\n" + " ".join(str((i * 19 + 5) % 1000 + 1) for i in range(500)), 2),
            ("5000\n" + " ".join(str(i + 1) for i in range(5000)), 2),
            ("20000\n" + " ".join(str(((i * 73 + 11) % 1000000) + 1) for i in range(20000)), 2),
        ],
    },
    # 15. TU037
    {
        "id": "TU037",
        "title": "Chọn ít quả táo nhất đạt đủ khối lượng",
        "filename": "CHONTAODUKG.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Sáng cuối tuần, Phương Nhi theo mẹ đi chợ Cồn ở Đà Nẵng mua táo đỏ về làm nước ép cho cả nhà. "
            "Trên sạp bày sẵn nhiều quả táo to nhỏ khác nhau và cô bán hàng đã cân sẵn khối lượng từng quả. "
            "Mẹ dặn Phương Nhi chọn ra một số quả sao cho tổng khối lượng đạt ít nhất mức cần thiết để đủ nước ép. "
            "Để đỡ tốn công gọt vỏ, Phương Nhi muốn lấy số lượng quả táo ít nhất mà vẫn đủ khối lượng mẹ yêu cầu."
        ),
        "requirement": (
            "Có N quả táo với khối lượng lần lượt là w_1, w_2, ..., w_N (tính bằng gam) và một mức khối lượng mục tiêu M gam. "
            "Dữ liệu luôn đảm bảo tổng khối lượng của cả N quả táo lớn hơn hoặc bằng M. "
            "Hãy tìm số lượng quả táo ít nhất cần chọn ra sao cho tổng khối lượng của các quả đã chọn lớn hơn hoặc bằng M."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và M cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên dương w_1, w_2, ..., w_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số quả táo ít nhất cần chọn."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= w_i <= 10^6; 1 <= M <= tổng các w_i.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 1 <= w_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= w_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 12\n3 7 2 6 4",
                "explanation": (
                    "Để số quả ít nhất, ta ưu tiên nhặt các quả nặng nhất trước gồm quả 7 gam và quả 6 gam. "
                    "Tổng khối lượng hai quả này đạt 13 gam, vượt qua mức mục tiêu 12 gam. "
                    "Không thể chọn chỉ 1 quả vì quả nặng nhất mới là 7 gam, nên kết quả bằng 2."
                ),
            },
            {
                "input": "4 15\n5 4 6 3",
                "explanation": (
                    "Hai quả nặng nhất là 6 gam và 5 gam mới đạt 11 gam, chưa đủ mốc 15 gam. "
                    "Nhặt thêm quả nặng thứ ba là 4 gam sẽ đưa tổng lên đúng 15 gam. "
                    "Vậy cần chọn ít nhất 3 quả táo."
                ),
            },
        ],
        "solution": (
            "n, m = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "w.sort(reverse=True)\n"
            "tong = 0\n"
            "so_qua = 0\n"
            "for khoi_luong in w:\n"
            "    tong = tong + khoi_luong\n"
            "    so_qua = so_qua + 1\n"
            "    if tong >= m:\n"
            "        break\n"
            "print(so_qua)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "w = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 12\n3 7 2 6 4", 1),
            ("4 15\n5 4 6 3", 1),
            ("1 50\n50", 1),
            ("5 10\n2 2 2 2 2", 1),
            ("6 100\n15 20 50 10 30 5", 2),
            ("5 1\n100 200 300 400 500", 2),
            ("8 2500000\n400000 800000 300000 900000 700000 200000 600000 100000", 2),
            ("500 200000\n" + " ".join(str((i * 29) % 1000 + 1) for i in range(500)), 2),
            ("5000 50000000\n" + " ".join(str((i % 20000) + 1) for i in range(5000)), 2),
            ("20000 5000000000\n" + " ".join(str(((i * 83 + 17) % 1000000) + 1) for i in range(20000)), 2),
        ],
    },
    # 16. TU038
    {
        "id": "TU038",
        "title": "Ít bước nhảy nhất tới ô cuối cùng",
        "filename": "NHAYITBUOC.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi ngoại khóa bên suối Mơ xã Hòa Ninh xã Hòa Vang, thầy thể dục tổ chức trò bật nhảy qua hàng phiến đá cuội xếp thẳng hàng. "
            "Trên mỗi phiến đá ghi rõ số phiến tối đa mà người chơi được phép nhảy tiến về phía trước trong một lần bật. "
            "Bạn Quốc Bảo đứng sẵn tại phiến đá đầu tiên và cần sang tới phiến đá cuối cùng nhanh nhất. "
            "Em hãy tính số bước bật nhảy ít nhất để Quốc Bảo hoàn thành chặng đường qua suối."
        ),
        "requirement": (
            "Có N ô đá xếp thẳng hàng đánh số từ 1 đến N (N >= 2), mỗi ô thứ i ghi số nguyên không âm a_i là tầm nhảy tối đa từ ô đó. "
            "Khi đang đứng ở ô i, người chơi có thể nhảy trong một bước tới bất kỳ ô j nào thỏa mãn i + 1 <= j <= min(N, i + a_i). "
            "Dữ liệu luôn đảm bảo có ít nhất một cách nhảy từ ô 1 tới được ô N. "
            "Hãy tìm số bước nhảy ít nhất để đi từ ô 1 đến ô N."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N (N >= 2). "
            "Dòng thứ hai chứa N số nguyên không âm a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là số bước nhảy ít nhất để đến ô N."
        ),
        "constraints": "2 <= N <= 10^4; 0 <= a_i <= 10^4; luôn có đường đi tới ô N.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200.",
            "Subtest 2 (60%): 2 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n2 3 1 1 4",
                "explanation": (
                    "Từ ô 1 có tầm nhảy 2, người chơi nhảy 1 bước tới ô 2. "
                    "Đứng ở ô 2 có tầm nhảy 3 nên chỉ cần thêm 1 bước nữa là chạm ngay tới ô cuối cùng là ô 5. "
                    "Như vậy tổng số bước nhảy ít nhất bằng 2."
                ),
            },
            {
                "input": "6\n1 2 1 2 1 1",
                "explanation": (
                    "Từ ô 1 bắt buộc phải nhảy tới ô 2, sau đó từ ô 2 nhảy tiến tối đa 2 ô sang ô 4. "
                    "Tại ô 4 có tầm nhảy 2 giúp nhảy thẳng tới ô 6 trong bước thứ ba. "
                    "Cả hành trình chỉ tốn ít nhất 3 bước nhảy."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "so_buoc = 0\n"
            "bien_hien_tai = 0\n"
            "xa_nhat = 0\n"
            "for i in range(n - 1):\n"
            "    if i + a[i] > xa_nhat:\n"
            "        xa_nhat = i + a[i]\n"
            "    if i == bien_hien_tai:\n"
            "        so_buoc = so_buoc + 1\n"
            "        bien_hien_tai = xa_nhat\n"
            "        if bien_hien_tai >= n - 1:\n"
            "            break\n"
            "print(so_buoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n2 3 1 1 4", 1),
            ("6\n1 2 1 2 1 1", 1),
            ("2\n1 0", 1),
            ("5\n4 1 1 1 0", 1),
            ("7\n2 3 0 1 4 0 1", 2),
            ("8\n1 1 1 1 1 1 1 1", 2),
            ("10\n3 2 1 0 4 1 1 1 1 0".replace("3 2 1 0 4", "4 2 1 0 3"), 2),
            ("200\n" + " ".join(str((i % 5) + 1) for i in range(200)), 2),
            ("2000\n" + " ".join(str((i % 13) + 2) for i in range(2000)), 2),
            ("10000\n" + " ".join(str(10 if i % 7 == 0 else 2) for i in range(10000)), 2),
        ],
    },
    # 17. TU039
    {
        "id": "TU039",
        "title": "Chia giá sách cho hai bạn cân bằng nhất",
        "filename": "CHIAGIASACH.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ sáu, Thùy Dương và Quang Vinh trực nhật thư viện Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê để lau bụi chiếc giá sách dài. "
            "Giá sách gồm nhiều ngăn nối tiếp từ trái sang phải, mỗi ngăn xếp sẵn một lượng truyện thiếu nhi khác nhau. "
            "Hai bạn chọn một vách ngăn làm ranh giới để Thùy Dương dọn hết phần bên trái còn Quang Vinh dọn hết phần bên phải. "
            "Hai bạn muốn chọn vị trí phân chia sao cho số sách giữa hai người cân bằng nhất."
        ),
        "requirement": (
            "Cho dãy N ngăn sách xếp liền nhau từ ngăn 1 đến ngăn N (N >= 2), ngăn thứ i có a_i quyển sách. "
            "Ta chọn một vị trí cắt k (1 <= k <= N - 1) để chia giá sách thành hai phần liên tiếp không rỗng: "
            "phần 1 gồm các ngăn từ 1 đến k có tổng T_1 quyển sách, phần 2 gồm các ngăn từ k + 1 đến N có tổng T_2 quyển sách. "
            "Hãy tìm vị trí k sao cho độ chênh lệch |T_1 - T_2| đạt giá trị nhỏ nhất. "
            "Nếu có nhiều vị trí k cùng cho độ chênh lệch nhỏ nhất, hãy chọn vị trí k nhỏ nhất. "
            "In ra hai số cách nhau bởi dấu cách: vị trí k tìm được và độ chênh lệch nhỏ nhất đó."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa số nguyên dương N (N >= 2). "
            "Dòng thứ hai chứa N số nguyên dương a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng gồm hai số nguyên không âm cách nhau bởi dấu cách: vị trí k và độ chênh lệch nhỏ nhất."
        ),
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 500; 1 <= a_i <= 1000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n3 4 2 5 4",
                "explanation": (
                    "Tổng số sách trên cả năm ngăn bằng 18 quyển. "
                    "Nếu chia sau ngăn thứ 3, bạn thứ nhất dọn 3 + 4 + 2 = 9 quyển và bạn thứ hai dọn 5 + 4 = 9 quyển. "
                    "Độ chênh lệch giữa hai bạn bằng 0 là nhỏ nhất có thể nên vị trí cần chọn là k = 3 với độ chênh lệch 0."
                ),
            },
            {
                "input": "4\n2 6 3 2",
                "explanation": (
                    "Tổng số sách là 13 quyển; thử lần lượt ba vị trí cắt ta được các độ chênh lệch |2 - 11| = 9, |8 - 5| = 3 và |11 - 2| = 9. "
                    "Vị trí cắt tốt nhất là sau ngăn thứ 2 với phần trái 8 quyển và phần phải 5 quyển. "
                    "Do đó hai số cần in ra là 2 và 3."
                ),
            },
        ],
        "solution": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong_het = sum(a)\n"
            "tong_trai = 0\n"
            "k_tot = 1\n"
            "lech_nho_nhat = tong_het + 1\n"
            "for i in range(n - 1):\n"
            "    tong_trai = tong_trai + a[i]\n"
            "    tong_phai = tong_het - tong_trai\n"
            "    lech = abs(tong_trai - tong_phai)\n"
            "    if lech < lech_nho_nhat:\n"
            "        lech_nho_nhat = lech\n"
            "        k_tot = i + 1\n"
            "print(k_tot, lech_nho_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n3 4 2 5 4", 1),
            ("4\n2 6 3 2", 1),
            ("2\n10 25", 1),
            ("4\n5 5 5 5", 1),
            ("5\n1 1 1 1 1", 2),
            ("6\n100 1 1 1 1 1", 2),
            ("5\n10 20 30 20 10", 2),
            ("500\n" + " ".join(str((i * 17) % 500 + 1) for i in range(500)), 2),
            ("5000\n" + " ".join(str(i + 1) for i in range(5000)), 2),
            ("20000\n" + " ".join(str(((i * 67 + 9) % 100000) + 1) for i in range(20000)), 2),
        ],
    },
    # 18. TU040
    {
        "id": "TU040",
        "title": "Tối ưu lợi nhuận làm hai loại bánh",
        "filename": "LOINHUANBANH.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Cuối tuần, tiệm bánh gần cầu Trần Thị Lý phường Hải Châu nướng hai loại bánh thơm lừng giao cho các quán ven sông Hàn. "
            "Trong kho hiện có sẵn lượng bột mì và sữa tươi được kiểm kê chính xác. "
            "Hai công thức bánh sử dụng tỷ lệ bột và sữa khác nhau, đồng thời mỗi chiếc bán ra cũng đem về mức lãi riêng. "
            "Chủ tiệm cần tính phương án nướng số lượng nguyên cho từng loại bánh sao cho tổng tiền lãi thu được là cao nhất."
        ),
        "requirement": (
            "Một tiệm bánh hiện có X kg bột mì và Y hộp sữa tươi để làm hai loại bánh (số lượng mỗi loại là số nguyên không âm): "
            "mỗi chiếc bánh loại A cần 2 kg bột mì và 1 hộp sữa tươi, mang lại tiền lãi P1 nghìn đồng; "
            "mỗi chiếc bánh loại B cần 1 kg bột mì và 2 hộp sữa tươi, mang lại tiền lãi P2 nghìn đồng. "
            "Tổng lượng bột mì và sữa tươi sử dụng không được vượt quá X và Y hiện có. "
            "Hãy tìm tổng số tiền lãi lớn nhất có thể thu được (tính theo nghìn đồng)."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương X, Y, P1, P2 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng tiền lãi lớn nhất có thể đạt được."
        ),
        "constraints": "1 <= X, Y <= 10^9; 1 <= P1, P2 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= X, Y <= 1000; 1 <= P1, P2 <= 1000.",
            "Subtest 2 (60%): 1 <= X, Y <= 10^9; 1 <= P1, P2 <= 10^6.",
        ],
        "examples": [
            {
                "input": "7 8 5 6",
                "explanation": (
                    "Nếu nướng 2 chiếc bánh A và 3 chiếc bánh B, tiệm dùng vừa hết 2 * 2 + 3 = 7 kg bột mì và 2 + 2 * 3 = 8 hộp sữa. "
                    "Tiền lãi thu về đạt 2 * 5 + 3 * 6 = 28 nghìn đồng. "
                    "Mọi cách phối hợp khác như chỉ làm 4 bánh B (24 nghìn) hay 3 bánh A và 1 bánh B (21 nghìn) đều thấp hơn 28."
                ),
            },
            {
                "input": "10 6 10 3",
                "explanation": (
                    "Bánh loại A lãi rất cao so với bánh loại B nên ta ưu tiên làm tối đa 5 chiếc bánh A, tiêu tốn 10 kg bột mì và 5 hộp sữa. "
                    "Lúc này hết bột mì nên làm 0 chiếc bánh B, tổng tiền lãi đạt 5 * 10 = 50 nghìn đồng. "
                    "Nếu bớt bánh A để làm thêm bánh B thì lợi nhuận sẽ giảm xuống còn tối đa 43 nghìn đồng."
                ),
            },
        ],
        "solution": (
            "x, y, p1, p2 = map(int, input().split())\n"
            "a_max = min(x // 2, y)\n"
            "a_giao = (2 * x - y) // 3\n"
            "ung_vien = [\n"
            "    0, 1, 2,\n"
            "    a_max - 2, a_max - 1, a_max,\n"
            "    a_giao - 3, a_giao - 2, a_giao - 1, a_giao, a_giao + 1, a_giao + 2, a_giao + 3\n"
            "]\n"
            "tot_nhat = 0\n"
            "for a in ung_vien:\n"
            "    if 0 <= a <= a_max:\n"
            "        b = min(x - 2 * a, (y - a) // 2)\n"
            "        lai = a * p1 + b * p2\n"
            "        if lai > tot_nhat:\n"
            "            tot_nhat = lai\n"
            "print(tot_nhat)"
        ),
        "starterCode": (
            "x, y, p1, p2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7 8 5 6", 1),
            ("10 6 10 3", 1),
            ("1 1 5 5", 1),
            ("2 2 7 9", 1),
            ("15 15 10 10", 2),
            ("100 250 12 30", 2),
            ("999 1000 100 101", 2),
            ("1000000000 1000000000 1000000 1000000", 2),
            ("999999998 500000003 750000 400000", 2),
            ("777777777 888888888 543210 654321", 2),
        ],
    },
    # 19. TU041
    {
        "id": "TU041",
        "title": "Xếp hàng giữ khoảng cách xa nhất",
        "filename": "KHOANGCACHXANHAT.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Chuẩn bị màn đồng diễn thể dục ở sân vận động Hòa Xuân Đà Nẵng, thầy tổng phụ trách sơn sẵn nhiều vạch tròn dọc theo đường chạy thẳng. "
            "Vị trí từng vạch đã đo sẵn từ mốc đầu sân nhưng ghi trong sổ chưa theo thứ tự tăng dần. "
            "Đội hình cần chọn đúng một số vạch cho các bạn học sinh đứng để vung tay thoải mái nhất. "
            "Thầy muốn khoảng cách giữa hai bạn đứng gần nhau nhất trong đội hình phải lớn nhất có thể."
        ),
        "requirement": (
            "Trên đường thẳng có N vị trí đánh dấu tại các tọa độ nguyên không âm x_1, x_2, ..., x_N đôi một khác nhau (có thể chưa được sắp xếp). "
            "Cần chọn đúng K vị trí trong số N vị trí đã cho (2 <= K <= N) để bố trí K học sinh đứng vào. "
            "Hãy tìm giá trị lớn nhất có thể của khoảng cách nhỏ nhất giữa hai học sinh bất kỳ trong K học sinh được chọn."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên không âm x_1, x_2, ..., x_N cách nhau bởi dấu cách (các số đôi một phân biệt)."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là khoảng cách nhỏ nhất lớn nhất có thể đạt được."
        ),
        "constraints": "2 <= K <= N <= 10^5; 0 <= x_i <= 10^9; các tọa độ x_i đôi một khác nhau.",
        "subtests": [
            "Subtest 1 (40%): 2 <= K <= N <= 200; 0 <= x_i <= 10^4.",
            "Subtest 2 (60%): 2 <= K <= N <= 10^5; 0 <= x_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 3\n1 2 8 4 9",
                "explanation": (
                    "Sau khi sắp xếp các vị trí theo thứ tự tăng dần ta được dãy 1, 2, 4, 8, 9. "
                    "Chọn 3 bạn đứng ở các tọa độ 1, 4 và 8 (hoặc 1, 4 và 9) thì khoảng cách giữa hai bạn kề nhau nhỏ nhất là 4 - 1 = 3. "
                    "Không có cách chọn 3 vị trí nào đạt khoảng cách tối thiểu từ 4 trở lên nên đáp án là 3."
                ),
            },
            {
                "input": "4 2\n10 3 25 14",
                "explanation": (
                    "Chỉ cần chọn đúng 2 vị trí nên ta đặt hai học sinh ở hai đầu xa nhau nhất là tọa độ 3 và tọa độ 25. "
                    "Khoảng cách giữa hai bạn bằng 25 - 3 = 22. "
                    "Đây chính là khoảng cách lớn nhất có thể đạt được."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "x.sort()\n"
            "thap = 1\n"
            "cao = x[n - 1] - x[0]\n"
            "dap_an = 1\n"
            "while thap <= cao:\n"
            "    giua = (thap + cao) // 2\n"
            "    da_xep = 1\n"
            "    vi_tri_truoc = x[0]\n"
            "    for i in range(1, n):\n"
            "        if x[i] - vi_tri_truoc >= giua:\n"
            "            da_xep = da_xep + 1\n"
            "            vi_tri_truoc = x[i]\n"
            "            if da_xep >= k:\n"
            "                break\n"
            "    if da_xep >= k:\n"
            "        dap_an = giua\n"
            "        thap = giua + 1\n"
            "    else:\n"
            "        cao = giua - 1\n"
            "print(dap_an)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3\n1 2 8 4 9", 1),
            ("4 2\n10 3 25 14", 1),
            ("3 3\n5 1 12", 1),
            ("6 4\n0 3 6 9 12 15", 1),
            ("7 3\n100 5 50 20 80 35 65", 2),
            ("5 3\n0 1000000000 500000000 250000000 750000000", 2),
            ("6 4\n1000000000 0 333333333 666666666 10 999999990", 2),
            ("200 25\n" + " ".join(str(i * 47 + (i % 7)) for i in range(200)), 2),
            ("3000 100\n" + " ".join(str((i * 123456) % 999999937) for i in range(3000)), 2),
            ("10000 500\n" + " ".join(str(i * 98765) for i in range(10000)), 2),
        ],
    },
    # 20. TT036
    {
        "id": "TT036",
        "title": "Tính phí gửi bưu kiện kèm bảo hiểm",
        "filename": "PHIBAOHIEM.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trước dịp Trung thu, cơ sở mỹ nghệ làng đá Non Nước phường Ngũ Hành Sơn đóng gói nhiều kiện quà giống nhau gửi bưu điện tới các tỉnh bạn. "
            "Bưu điện thu một mức cước cơ bản cố định cho từng kiện hàng. "
            "Ngoài ra, nếu giá trị khai báo của kiện hàng vượt mốc nửa triệu đồng thì phải đóng thêm phí bảo hiểm tính theo phần vượt mốc đó. "
            "Chủ cơ sở muốn biết tổng số tiền cước phải trả cho cả lô hàng hôm nay."
        ),
        "requirement": (
            "Cần gửi N kiện hàng có cùng giá trị khai báo là V đồng mỗi kiện. "
            "Cước phí của mỗi kiện hàng gồm phí cơ bản P đồng; nếu V > 500000 thì cộng thêm phí bảo hiểm bằng 2% của phần giá trị vượt quá 500000 đồng, "
            "tính theo phép chia lấy phần nguyên (V - 500000) * 2 // 100 (nếu V <= 500000 thì phí bảo hiểm bằng 0). "
            "Hãy tính tổng số tiền phải trả (đồng) cho toàn bộ N kiện hàng."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương N, P, V cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là tổng số tiền cước phải trả (đồng)."
        ),
        "constraints": "1 <= N <= 10^4; 1000 <= P <= 10^6; 1000 <= V <= 10^8.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1000 <= V <= 10^6.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1000 <= V <= 10^8.",
        ],
        "examples": [
            {
                "input": "3 25000 700000",
                "explanation": (
                    "Mỗi kiện có giá trị 700000 đồng, vượt mốc nửa triệu đúng 200000 đồng nên chịu phí bảo hiểm 200000 * 2 // 100 = 4000 đồng. "
                    "Cộng với phí cơ bản 25000 đồng, cước mỗi kiện bằng 29000 đồng. "
                    "Nhân cho 3 kiện hàng ta được tổng chi phí là 87000 đồng."
                ),
            },
            {
                "input": "4 18000 450000",
                "explanation": (
                    "Giá trị khai báo 450000 đồng chưa vượt quá 500000 đồng nên không phát sinh phí bảo hiểm. "
                    "Mỗi kiện chỉ cần trả đúng mức phí cơ bản 18000 đồng. "
                    "Tổng tiền gửi cả 4 kiện bằng 4 * 18000 = 72000 đồng."
                ),
            },
        ],
        "solution": (
            "n, p, v = map(int, input().split())\n"
            "bao_hiem = 0\n"
            "if v > 500000:\n"
            "    bao_hiem = (v - 500000) * 2 // 100\n"
            "tong_tien = n * (p + bao_hiem)\n"
            "print(tong_tien)"
        ),
        "starterCode": (
            "n, p, v = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 25000 700000", 1),
            ("4 18000 450000", 1),
            ("1 10000 500000", 1),
            ("5 20000 500099", 1),
            ("10 30000 500150", 2),
            ("100 50000 1000000", 2),
            ("250 15000 2500000", 2),
            ("1000 100000 10000000", 2),
            ("5000 250000 50000000", 2),
            ("10000 1000000 100000000", 2),
        ],
    },
    # 21. TT037
    {
        "id": "TT037",
        "title": "Nướng bánh quy tặng thầy cô",
        "filename": "NUONGBANHQUY.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Dịp 20 tháng 11, nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê tụ họp nhà Thảo Vy nướng bánh quy tặng thầy cô. "
            "Lò nướng gia đình nhỏ gọn nên mỗi lượt chỉ đặt vừa một khay với sức chứa bánh tối đa cố định. "
            "Mỗi lượt nướng đều tốn đúng khoảng thời gian chuẩn để bánh chín vàng đều, kể cả khi khay cuối chưa đầy. "
            "Nhóm muốn tính trước số lượt nướng ít nhất và tổng thời gian cần dùng."
        ),
        "requirement": (
            "Cần nướng ít nhất N chiếc bánh quy. Lò nướng chỉ chứa được đúng 1 khay mỗi lượt, mỗi khay xếp được tối đa K chiếc bánh và mỗi lượt nướng luôn tốn đúng T phút (dù khay cuối không xếp đầy K chiếc vẫn cần đủ T phút). "
            "Hãy tính và in ra hai số nguyên dương cách nhau bởi dấu cách: số lượt nướng ít nhất và tổng số phút nướng bánh."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương N, K, T cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một dòng gồm hai số nguyên dương cách nhau bởi một dấu cách lần lượt là số lượt nướng ít nhất và tổng số phút nướng."
        ),
        "constraints": "1 <= N, K, T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K, T <= 1000.",
            "Subtest 2 (60%): 1 <= N, K, T <= 10^6.",
        ],
        "examples": [
            {
                "input": "25 8 15",
                "explanation": (
                    "Ba lượt nướng đầu tiên tạo ra 3 * 8 = 24 chiếc bánh, vẫn còn thiếu 1 chiếc nên phải nướng thêm lượt thứ tư. "
                    "Mỗi lượt cần 15 phút nên 4 lượt nướng tốn tổng cộng 4 * 15 = 60 phút. "
                    "Vậy hai số cần tìm là 4 và 60."
                ),
            },
            {
                "input": "30 10 12",
                "explanation": (
                    "Số bánh 30 chia hết vừa tròn cho sức chứa 10 chiếc mỗi khay nên chỉ cần đúng 3 lượt nướng. "
                    "Tổng thời gian sử dụng lò bằng 3 * 12 = 36 phút. "
                    "Hai giá trị thu được lần lượt là 3 và 36."
                ),
            },
        ],
        "solution": (
            "n, k, t = map(int, input().split())\n"
            "so_luot = n // k\n"
            "if n % k != 0:\n"
            "    so_luot = so_luot + 1\n"
            "tong_phut = so_luot * t\n"
            "print(so_luot, tong_phut)"
        ),
        "starterCode": (
            "n, k, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("25 8 15", 1),
            ("30 10 12", 1),
            ("1 5 20", 1),
            ("10 1 7", 1),
            ("100 100 25", 2),
            ("101 100 25", 2),
            ("1000 33 18", 2),
            ("500000 123 45", 2),
            ("999999 1000 60", 2),
            ("1000000 1 1000000", 2),
        ],
    },
    # 22. TT038
    {
        "id": "TT038",
        "title": "So sánh hai cách mua vở khuyến mãi",
        "filename": "SOSANHMUAVO.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đầu tháng tám, cô tổng phụ trách Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê đến Nhà sách Đà Nẵng mua vở phát thưởng cho học sinh giỏi. "
            "Nhà sách đang có hai chương trình ưu đãi cho cùng loại vở nhưng khách chỉ được chọn một gói cho cả đơn hàng. "
            "Một gói giảm theo phần trăm trên tổng tiền, gói kia tặng thêm một quyển miễn phí mỗi khi mua đủ số lượng quy định. "
            "Hãy giúp cô chọn ra cách mua tiết kiệm hơn."
        ),
        "requirement": (
            "Cần có đúng N quyển vở cùng loại có đơn giá gốc G đồng/quyển. Cửa hàng có hai cách mua (chỉ chọn một): "
            "Cách 1: mua đủ N quyển và được giảm đúng D% trên tổng số tiền gốc (tính chính xác, không làm tròn); "
            "Cách 2: chương trình 'mua M tặng 1' — cứ trả tiền M quyển thì được nhận thêm 1 quyển miễn phí (tức trả tiền M quyển nhận M + 1 quyển), phần lẻ còn lại dưới M quyển không được tặng. "
            "Hãy so sánh số tiền phải trả của hai cách: "
            "in CACH 1 nếu Cách 1 rẻ hơn, in CACH 2 nếu Cách 2 rẻ hơn, hoặc in BANG NHAU nếu hai cách tốn số tiền bằng nhau."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương N, G, D, M cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "In một trong ba xâu: CACH 1, CACH 2 hoặc BANG NHAU."
        ),
        "constraints": "1 <= N <= 10^6; 1000 <= G <= 10^5; 1 <= D <= 99; 1 <= M <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000; 1 <= M <= 50.",
            "Subtest 2 (60%): 1 <= N <= 10^6; 1 <= M <= 1000.",
        ],
        "examples": [
            {
                "input": "10 10000 15 4",
                "explanation": (
                    "Với Cách 1, hóa đơn gốc 100000 đồng được giảm 15% nên phải trả 85000 đồng. "
                    "Với Cách 2 (mua 4 tặng 1), để có 10 quyển ta chỉ cần trả tiền cho 2 * 4 = 8 quyển tương ứng 80000 đồng. "
                    "Vì 80000 nhỏ hơn 85000 nên Cách 2 tiết kiệm hơn, ta in CACH 2."
                ),
            },
            {
                "input": "10 10000 25 4",
                "explanation": (
                    "Theo Cách 1 giảm 25%, tổng tiền phải thanh toán chỉ còn 75000 đồng. "
                    "Trong khi đó Cách 2 vẫn phải trả tiền cho 8 quyển vở là 80000 đồng. "
                    "Vì 75000 < 80000 nên chương trình in CACH 1."
                ),
            },
        ],
        "solution": (
            "n, g, d, m = map(int, input().split())\n"
            "so_nhom = n // (m + 1)\n"
            "phan_le = n % (m + 1)\n"
            "quyen_tra = so_nhom * m + phan_le\n"
            "tien_1 = n * g * (100 - d)\n"
            "tien_2 = quyen_tra * g * 100\n"
            "if tien_1 < tien_2:\n"
            "    print('CACH 1')\n"
            "elif tien_2 < tien_1:\n"
            "    print('CACH 2')\n"
            "else:\n"
            "    print('BANG NHAU')"
        ),
        "starterCode": (
            "n, g, d, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 10000 15 4", 1),
            ("10 10000 25 4", 1),
            ("10 10000 20 4", 1),
            ("3 8000 5 5", 1),
            ("5 12000 15 4", 2),
            ("100 15000 10 9", 2),
            ("100 15000 9 9", 2),
            ("100000 20000 50 1", 2),
            ("999999 50000 12 7", 2),
            ("1000000 100000 25 3", 2),
        ],
    },
    # 23. TT039
    {
        "id": "TT039",
        "title": "Quỹ quyên góp và phần tài trợ thêm",
        "filename": "QUYQUYENGOP.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Hưởng ứng phong trào Nuôi heo đất giúp bạn khó khăn ở Hòa Vang, các lớp của Trường Tiểu học Huỳnh Ngọc Huệ phường Thanh Khê thi đua quyên góp suốt một tháng. "
            "Ngày tổng kết, số tiền từng lớp gom được ghi rõ theo đơn vị nghìn đồng. "
            "Để khích lệ, nhà trường cam kết cứ lớp nào góp vượt một mức mốc quy định thì trường sẽ tài trợ thêm đúng một nửa phần vượt mốc. "
            "Hãy tính tổng số tiền toàn trường quyên góp được kể cả phần tài trợ."
        ),
        "requirement": (
            "Có N lớp học tham gia quyên góp, lớp thứ i quyên góp được a_i nghìn đồng. "
            "Cho mức mốc K nghìn đồng: với mỗi lớp có a_i > K, nhà trường tài trợ thêm đúng một nửa phần vượt mốc tính theo phần nguyên là (a_i - K) // 2 nghìn đồng; "
            "những lớp có a_i <= K không nhận thêm phần tài trợ. "
            "Hãy tính tổng số tiền toàn trường có được (nghìn đồng), bao gồm tiền tất cả các lớp quyên góp và toàn bộ phần nhà trường tài trợ thêm."
        ),
        "inputDesc": (
            "Dòng đầu tiên chứa hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng thứ hai chứa N số nguyên không âm a_1, a_2, ..., a_N cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên không âm duy nhất là tổng số tiền thu được (nghìn đồng)."
        ),
        "constraints": "1 <= N <= 10^5; 1 <= K <= 10^6; 0 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500; 0 <= a_i <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 100\n80 120 155 100",
                "explanation": (
                    "Tổng số tiền bốn lớp tự quyên góp bằng 80 + 120 + 155 + 100 = 455 nghìn đồng. "
                    "Lớp thứ hai vượt mốc 100 là 20 nên được tài trợ thêm 10 nghìn, lớp thứ ba vượt 55 nên được thêm 55 // 2 = 27 nghìn, còn hai lớp kia không vượt mốc. "
                    "Cộng cả phần tài trợ, tổng quỹ toàn trường đạt 455 + 10 + 27 = 492 nghìn đồng."
                ),
            },
            {
                "input": "3 50\n70 91 40",
                "explanation": (
                    "Ba lớp góp được tổng cộng 70 + 91 + 40 = 201 nghìn đồng. "
                    "Lớp thứ nhất vượt mốc 50 đúng 20 nên nhận thêm 10 nghìn, lớp thứ hai vượt 41 nên nhận thêm 20 nghìn, lớp thứ ba không vượt mốc. "
                    "Tổng số tiền cuối cùng đạt 201 + 10 + 20 = 231 nghìn đồng."
                ),
            },
        ],
        "solution": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "tong_quy = 0\n"
            "for tien in a:\n"
            "    tong_quy = tong_quy + tien\n"
            "    if tien > k:\n"
            "        tong_quy = tong_quy + (tien - k) // 2\n"
            "print(tong_quy)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4 100\n80 120 155 100", 1),
            ("3 50\n70 91 40", 1),
            ("1 100\n101", 1),
            ("5 200\n50 100 150 200 0", 1),
            ("5 1\n10 20 30 40 50", 2),
            ("6 500000\n1000000 500000 500001 999999 0 750000", 2),
            ("10 300\n301 302 303 304 305 299 298 300 400 501", 2),
            ("500 500\n" + " ".join(str((i * 43) % 1000) for i in range(500)), 2),
            ("5000 100000\n" + " ".join(str((i * 197) % 500000) for i in range(5000)), 2),
            ("20000 250000\n" + " ".join(str(((i * 997 + 53) % 1000000)) for i in range(20000)), 2),
        ],
    },
    # 24. TT040
    {
        "id": "TT040",
        "title": "Ba máy dệt vải hoàn thành đơn hàng",
        "filename": "BAMAYDETVAI.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Xưởng dệt Hòa Thọ phường Cẩm Lệ nhận đơn hàng lớn dệt vải đồng phục cho năm học mới của thành phố Đà Nẵng. "
            "Trong xưởng có ba máy dệt chạy song song và độc lập với năng suất khác nhau cho từng mét vải hoàn chỉnh. "
            "Mỗi mét vải chỉ được tính khi dệt xong trọn vẹn trên một máy, không ghép các đoạn dở dang giữa các máy. "
            "Quản đốc cần tìm số giây ít nhất để cả ba máy hoàn thành đủ đơn hàng."
        ),
        "requirement": (
            "Một xưởng dệt có 3 máy hoạt động đồng thời và độc lập. "
            "Máy thứ nhất cần T1 giây, máy thứ hai cần T2 giây và máy thứ ba cần T3 giây để dệt xong hoàn chỉnh 1 mét vải (không cộng dồn phần dở dang giữa các máy). "
            "Cần sản xuất ít nhất N mét vải hoàn chỉnh. "
            "Hãy tìm thời gian nguyên dương ít nhất (tính bằng giây) để tổng số mét vải hoàn chỉnh cả 3 máy dệt được lớn hơn hoặc bằng N."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa bốn số nguyên dương N, T1, T2, T3 cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Một số nguyên dương duy nhất là thời gian ít nhất (giây) để hoàn thành đơn hàng."
        ),
        "constraints": "1 <= N <= 10^12; 1 <= T1, T2, T3 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 1 <= T1, T2, T3 <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= T1, T2, T3 <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 2 3 6",
                "explanation": (
                    "Sau 11 giây, ba máy dệt hoàn chỉnh được lần lượt 5, 3 và 1 mét vải, tổng mới đạt 9 mét nên chưa đủ đơn hàng 10 mét. "
                    "Đến giây thứ 12, ba máy hoàn thành được 6 + 4 + 2 = 12 mét vải, vượt mức 10 mét yêu cầu. "
                    "Như vậy thời gian ngắn nhất để hoàn thành là 12 giây."
                ),
            },
            {
                "input": "7 4 5 10",
                "explanation": (
                    "Trong 14 giây đầu, các máy chỉ hoàn thiện được 3 + 2 + 1 = 6 mét vải. "
                    "Khi đồng hồ điểm 15 giây, máy thứ hai kịp dệt xong mét thứ ba giúp tổng sản lượng lên 3 + 3 + 1 = 7 mét. "
                    "Do đó cần ít nhất 15 giây để đáp ứng đơn hàng."
                ),
            },
        ],
        "solution": (
            "n, t1, t2, t3 = map(int, input().split())\n"
            "nhanh_nhat = min(t1, t2, t3)\n"
            "trai = 1\n"
            "phai = n * nhanh_nhat\n"
            "while trai < phai:\n"
            "    giua = (trai + phai) // 2\n"
            "    tong_met = (giua // t1) + (giua // t2) + (giua // t3)\n"
            "    if tong_met >= n:\n"
            "        phai = giua\n"
            "    else:\n"
            "        trai = giua + 1\n"
            "print(trai)"
        ),
        "starterCode": (
            "n, t1, t2, t3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 2 3 6", 1),
            ("7 4 5 10", 1),
            ("1 5 8 12", 1),
            ("3 7 7 7", 1),
            ("100 1 1000 1000", 2),
            ("100000 10 15 25", 2),
            ("1000000 100 200 300", 2),
            ("1000000000 123 456 789", 2),
            ("500000000000 999999 1000000 500000", 2),
            ("1000000000000 1000000 1000000 1000000", 2),
        ],
    },
    # 25. TT041
    {
        "id": "TT041",
        "title": "Kế hoạch trồng cây xanh nhân đôi hằng năm",
        "filename": "TRONGCAYDANANG.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Thành phố Đà Nẵng triển khai chiến dịch trồng cây xanh ven biển Mỹ Khê và các công viên trong nhiều năm liên tiếp. "
            "Năm đầu tiên trồng một số cây giống khởi đầu, từ năm thứ hai trở đi chỉ tiêu mỗi năm tăng gấp đôi năm trước. "
            "Tuy nhiên do quỹ đất có hạn nên mỗi năm chỉ trồng tối đa đến một mức trần cố định. "
            "Cơ quan môi trường cần tính tổng số cây trồng được sau cả giai đoạn và số năm đạt đúng mức trần."
        ),
        "requirement": (
            "Kế hoạch trồng cây kéo dài N năm liên tiếp: năm thứ nhất trồng A cây xanh. "
            "Từ năm thứ hai trở đi, mỗi năm trồng gấp đôi số cây của năm liền trước nhưng không vượt quá mức trần M cây mỗi năm (tức nếu gấp đôi vượt quá M thì năm đó chỉ trồng đúng M cây). "
            "Cho ba số nguyên dương N, A, M (với 1 <= A <= M). "
            "Hãy in hai dòng: dòng đầu tiên là tổng số cây xanh trồng được sau trọn N năm; dòng thứ hai là số năm trong giai đoạn N năm đó trồng đạt đúng mức trần M cây."
        ),
        "inputDesc": (
            "Một dòng duy nhất chứa ba số nguyên dương N, A, M cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng đầu tiên in tổng số cây trồng được sau N năm. "
            "Dòng thứ hai in số năm trồng đạt đúng mức trần M cây."
        ),
        "constraints": "1 <= N <= 10^12; 1 <= A <= M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000; 1 <= A <= M <= 10^4.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A <= M <= 10^9.",
        ],
        "examples": [
            {
                "input": "5 3 10",
                "explanation": (
                    "Số cây trồng qua 5 năm lần lượt là 3, 6, 10, 10 và 10 (từ năm thứ ba gấp đôi 6 thành 12 vượt trần 10 nên chỉ trồng 10 cây). "
                    "Tổng số cây sau 5 năm bằng 3 + 6 + 10 + 10 + 10 = 39 cây. "
                    "Trong đó có đúng 3 năm trồng đạt mức trần 10 cây."
                ),
            },
            {
                "input": "4 2 8",
                "explanation": (
                    "Bốn năm liên tiếp trồng lần lượt 2, 4, 8 và 8 cây xanh. "
                    "Cộng cả bốn năm ta thu được tổng cộng 22 cây xanh được trồng mới. "
                    "Có 2 năm đạt đúng mức trần 8 cây là năm thứ ba và năm thứ tư."
                ),
            },
        ],
        "solution": (
            "n, a, m = map(int, input().split())\n"
            "tong_cay = 0\n"
            "so_nam_tran = 0\n"
            "hien_tai = a\n"
            "nam_da_lam = 0\n"
            "while nam_da_lam < n and hien_tai < m:\n"
            "    tong_cay = tong_cay + hien_tai\n"
            "    nam_da_lam = nam_da_lam + 1\n"
            "    hien_tai = hien_tai * 2\n"
            "    if hien_tai > m:\n"
            "        hien_tai = m\n"
            "con_lai = n - nam_da_lam\n"
            "if con_lai > 0:\n"
            "    tong_cay = tong_cay + con_lai * m\n"
            "    so_nam_tran = con_lai\n"
            "print(tong_cay)\n"
            "print(so_nam_tran)"
        ),
        "starterCode": (
            "n, a, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3 10", 1),
            ("4 2 8", 1),
            ("1 5 5", 1),
            ("3 2 20", 1),
            ("10 7 7", 2),
            ("35 1 1000000000", 2),
            ("30 1 1000000000", 2),
            ("1000000 5 1000000", 2),
            ("1000000000000 1 1000000000", 2),
            ("1000000000000 999999999 1000000000", 2),
        ],
    },
]
