# -*- coding: utf-8 -*-
"""
Ngân hàng bài Tin học trẻ Bảng A1 (Tiểu học - Python)
Đợt 1 - Phần 2: 25 bài gốc (TG004, DL001..DL004, DT001..DT004, MP001..MP004,
LH001..LH004, TU001..TU004, TT001..TT004).
"""


def _gen_list_str(vals):
    return " ".join(str(v) for v in vals)


PROBLEMS = [
    # 26. TG004
    {
        "id": "TG004",
        "title": "Đồng hồ đối xứng",
        "filename": "GIODOIXUNG.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại sảnh chính Trường Tiểu học Huỳnh Ngọc Huệ có chiếc đồng hồ điện tử hiển thị giờ và phút theo dạng hai chữ số từ 00:00 đến 23:59. "
            "Trong giờ trực nhật, bé Minh Quân phát hiện nhiều thời điểm đọc xuôi hay đọc ngược bốn chữ số đều giống nhau, như 01:10, 12:21 hay 23:32. "
            "Quân gọi những thời điểm có hai chữ số giờ đảo ngược thành hai chữ số phút là thời điểm đối xứng và muốn đếm chúng trong ca trực."
        ),
        "requirement": (
            "Cho thời điểm bắt đầu h1:m1 và thời điểm kết thúc h2:m2 trong cùng một ngày. "
            "Hãy đếm xem trong khoảng thời gian từ h1:m1 đến h2:m2 (tính cả hai mốc) có bao nhiêu thời điểm đối xứng."
        ),
        "inputDesc": (
            "Gồm 2 dòng: dòng 1 chứa hai số tự nhiên h1 và m1 cách nhau bởi dấu cách; "
            "dòng 2 chứa hai số tự nhiên h2 và m2 cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số thời điểm đối xứng đếm được.",
        "constraints": "0 <= h1, h2 <= 23; 0 <= m1, m2 <= 59; thời điểm h1:m1 không muộn hơn h2:m2.",
        "subtests": [
            "Subtest 1 (40%): Khoảng thời gian không quá 5 giờ (h2 - h1 <= 5).",
            "Subtest 2 (60%): Không có ràng buộc thêm (có thể kéo dài cả ngày 24 giờ).",
        ],
        "examples": [
            {
                "input": "0 0\n2 30",
                "explanation": (
                    "Từ 00:00 đến 02:30, các thời điểm có hai chữ số giờ đảo ngược thành hai chữ số phút gồm 00:00, 01:10 và 02:20. "
                    "Mốc 02:20 vẫn nằm trước 02:30 nên được tính. "
                    "Tổng cộng có 3 thời điểm đối xứng."
                ),
            },
            {
                "input": "10 0\n15 55",
                "explanation": (
                    "Trong khoảng từ 10:00 đến 15:55, mỗi giờ từ 10 đến 15 đều có đúng một thời điểm đối xứng là 10:01, 11:11, 12:21, 13:31, 14:41 và 15:51. "
                    "Tất cả đều nằm trong khoảng thời gian đã cho nên đều hợp lệ. "
                    "Số lượng đếm được là 6."
                ),
            },
        ],
        "solution": (
            "# Đọc hai mốc thời gian bắt đầu và kết thúc\n"
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "# Quy đổi về số phút tính từ 00:00\n"
            "bat_dau = h1 * 60 + m1\n"
            "ket_thuc = h2 * 60 + m2\n"
            "dem = 0\n"
            "for phut in range(bat_dau, ket_thuc + 1):\n"
            "    gio = phut // 60\n"
            "    p = phut % 60\n"
            "    # Kiểm tra chữ số hàng chục/đơn vị của giờ và phút đối xứng nhau\n"
            "    if gio // 10 == p % 10 and gio % 10 == p // 10:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "h1, m1 = map(int, input().split())\n"
            "h2, m2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("0 0\n2 30", 1),
            ("10 0\n13 31", 1),
            ("6 0\n9 59", 1),
            ("20 0\n23 32", 1),
            ("0 0\n23 59", 2),
            ("0 1\n23 58", 2),
            ("1 10\n1 10", 2),
            ("23 32\n23 32", 2),
            ("5 50\n15 50", 2),
            ("12 20\n22 22", 2),
        ],
    },
    # 27. DL001
    {
        "id": "DL001",
        "title": "Thống kê điểm thi",
        "filename": "DIEMTHI.PY",
        "difficulty": "easy",
        "category": "danh-sach",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sau kỳ thi giao lưu Tin học trẻ cấp phường Thanh Khê, cô giáo Lan tập hợp bảng điểm của cả đội tuyển học sinh tiểu học vào một danh sách số tự nhiên. "
            "Để kịp báo cáo thành tích với ban giám hiệu và chuẩn bị phần thưởng cho những bạn xuất sắc nhất, cô muốn biết ngay điểm số cao nhất, điểm số thấp nhất và có bao nhiêu bạn cùng đạt mức điểm cao nhất đó. "
            "Em hãy viết chương trình giúp cô Lan thống kê thật nhanh và chính xác."
        ),
        "requirement": (
            "Nhập số lượng học sinh N và danh sách N điểm số tự nhiên. "
            "Hãy in ra 3 số trên cùng một dòng gồm điểm lớn nhất, điểm nhỏ nhất và số bạn đạt điểm lớn nhất."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số tự nhiên là điểm của từng học sinh, cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một dòng duy nhất gồm 3 số tự nhiên cách nhau bởi một dấu cách: điểm lớn nhất, điểm nhỏ nhất, số lượng điểm lớn nhất.",
        "constraints": "1 <= N <= 10^4; mỗi điểm số là số tự nhiên từ 0 đến 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n8 10 7 10 9",
                "explanation": (
                    "Trong năm điểm số 8, 10, 7, 10, 9 thì điểm cao nhất là 10 và điểm thấp nhất là 7. "
                    "Giá trị 10 xuất hiện ở vị trí thứ hai và thứ tư nên có 2 bạn đạt điểm cao nhất. "
                    "Ba số tương ứng là 10, 7 và 2."
                ),
            },
            {
                "input": "4\n6 6 6 6",
                "explanation": (
                    "Cả bốn bạn đều đạt cùng số điểm 6 nên điểm lớn nhất và điểm nhỏ nhất đều bằng 6. "
                    "Vì mọi bạn đều đạt điểm 6 nên số lượng bạn đạt điểm lớn nhất là 4. "
                    "Ba giá trị thu được lần lượt là 6, 6 và 4."
                ),
            },
        ],
        "solution": (
            "# Đọc số lượng học sinh và danh sách điểm\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "lon_nhat = ds[0]\n"
            "nho_nhat = ds[0]\n"
            "for x in ds:\n"
            "    if x > lon_nhat:\n"
            "        lon_nhat = x\n"
            "    if x < nho_nhat:\n"
            "        nho_nhat = x\n"
            "# Đếm số bạn đạt điểm lớn nhất\n"
            "so_ban = 0\n"
            "for x in ds:\n"
            "    if x == lon_nhat:\n"
            "        so_ban = so_ban + 1\n"
            "print(lon_nhat, nho_nhat, so_ban)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n8 10 7 10 9", 1),
            ("4\n6 6 6 6", 1),
            ("1\n15", 1),
            ("8\n0 5 12 0 12 12 3 9", 1),
            ("10\n100 90 80 70 60 50 40 30 20 10", 2),
            ("12\n0 0 0 0 0 0 0 0 0 0 0 0", 2),
            ("20\n" + _gen_list_str([1000 if i % 5 == 0 else (i * 37) % 999 for i in range(20)]), 2),
            ("200\n" + _gen_list_str([(i * 19 + 7) % 101 for i in range(200)]), 2),
            ("500\n" + _gen_list_str([950 if i in (0, 249, 499) else (i * 23) % 900 for i in range(500)]), 2),
            ("1000\n" + _gen_list_str([(i * 73 + 11) % 500 for i in range(1000)]), 2),
        ],
    },
    # 28. DL002
    {
        "id": "DL002",
        "title": "Chiều cao gần nhau nhất",
        "filename": "CHIEUCAO.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị cho lễ diễu hành đồng diễn tại công viên 29/3 ở Đà Nẵng, thầy phụ trách thể dục đo chiều cao tính theo mi-li-mét của N học sinh khối 5. "
            "Thầy cần chọn ra hai bạn ở hai vị trí khác nhau trong danh sách để cầm cờ mở màn sao cho chiều cao của hai bạn gần bằng nhau nhất có thể. "
            "Nếu có hai bạn cùng chiều cao thì độ chênh lệch sẽ bằng 0. "
            "Em hãy giúp thầy tìm ra độ chênh lệch chiều cao nhỏ nhất giữa hai bạn bất kỳ trong đội."
        ),
        "requirement": (
            "Cho danh sách N số tự nhiên biểu diễn chiều cao của N học sinh. "
            "Tìm giá trị tuyệt đối của hiệu nhỏ nhất giữa hai phần tử ở hai vị trí khác nhau."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số tự nhiên cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là hiệu tuyệt đối nhỏ nhất tìm được.",
        "constraints": "2 <= N <= 10^5; các phần tử có giá trị từ 0 đến 10^9.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n135 120 142 128 131",
                "explanation": (
                    "Khi xếp các chiều cao theo thứ tự tăng dần ta có 120, 128, 131, 135 và 142. "
                    "Khoảng cách giữa các cặp đứng cạnh nhau lần lượt là 8, 3, 4 và 7. "
                    "Độ chênh lệch nhỏ nhất là 3 giữa 128 và 131."
                ),
            },
            {
                "input": "4\n10 50 25 32",
                "explanation": (
                    "Bốn số khi sắp xếp tăng dần trở thành 10, 25, 32 và 50. "
                    "Hiệu giữa các số liền kề nhau lần lượt bằng 15, 7 và 18. "
                    "Như vậy độ chênh lệch nhỏ nhất giữa hai số là 7."
                ),
            },
        ],
        "solution": (
            "# Đọc N và sắp xếp danh sách tăng dần\n"
            "n = int(input())\n"
            "a = sorted(map(int, input().split()))\n"
            "# Sau khi sắp xếp, cặp gần nhau nhất luôn nằm ở hai vị trí kề nhau\n"
            "nho_nhat = a[1] - a[0]\n"
            "for i in range(2, n):\n"
            "    hieu = a[i] - a[i - 1]\n"
            "    if hieu < nho_nhat:\n"
            "        nho_nhat = hieu\n"
            "print(nho_nhat)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n135 120 142 128 131", 1),
            ("4\n10 50 25 32", 1),
            ("2\n100 250", 1),
            ("6\n45 12 88 12 99 30", 1),
            ("2\n0 1000000000", 2),
            ("5\n1000000000 999999991 500000000 999999995 10", 2),
            ("10\n90 80 70 60 50 40 30 20 15 5", 2),
            ("300\n" + _gen_list_str([(i * 10007 + 13) % 1000000 for i in range(300)]), 2),
            ("600\n" + _gen_list_str([i * 17 + (i % 7) for i in range(600, 0, -1)]), 2),
            ("1000\n" + _gen_list_str([(i * 99991 + 5) % 1000000000 for i in range(1000)]), 2),
        ],
    },
    # 29. DL003
    {
        "id": "DL003",
        "title": "Mã thẻ phổ biến nhất",
        "filename": "MATHE.PY",
        "difficulty": "medium",
        "category": "danh-sach",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Thư viện Khoa học Tổng hợp Đà Nẵng bên bờ sông Hàn có máy quét tự động ghi lại mã số thẻ của từng lượt bạn đọc nhỏ tuổi đến mượn sách trong tuần. "
            "Mỗi lần mượn sách, mã số thẻ của bạn đó lại xuất hiện thêm một lần trong bản ghi nhật ký. "
            "Cô thủ thư muốn vinh danh bạn đọc chăm chỉ nhất có số lần mượn nhiều nhất. "
            "Nếu có nhiều bạn cùng đạt số lần mượn cao nhất thì cô ưu tiên chọn bạn có mã số thẻ nhỏ nhất."
        ),
        "requirement": (
            "Cho danh sách N mã số thẻ. "
            "Hãy tìm mã thẻ xuất hiện nhiều lần nhất (nếu cùng số lần thì chọn mã nhỏ nhất) và in ra mã thẻ cùng số lần xuất hiện của nó trên hai dòng riêng biệt."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương là các mã số thẻ, cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Gồm 2 dòng: dòng 1 ghi mã thẻ xuất hiện nhiều lần nhất (nhỏ nhất nếu bằng nhau); "
            "dòng 2 ghi số lần xuất hiện của mã thẻ đó."
        ),
        "constraints": "1 <= N <= 10^5; mỗi mã thẻ là số nguyên dương không quá 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200 và các mã thẻ không vượt quá 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^5 và các mã thẻ không vượt quá 10^9.",
        ],
        "examples": [
            {
                "input": "7\n105 102 105 108 102 105 101",
                "explanation": (
                    "Trong 7 lượt quét thẻ, mã 105 xuất hiện 3 lần, mã 102 xuất hiện 2 lần, còn mã 108 và 101 mỗi mã xuất hiện 1 lần. "
                    "Mã 105 có số lần xuất hiện nhiều nhất là 3. "
                    "Do đó dòng đầu ghi 105 và dòng sau ghi 3."
                ),
            },
            {
                "input": "6\n20 15 20 15 30 10",
                "explanation": (
                    "Hai mã 20 và 15 đều xuất hiện 2 lần, nhiều hơn các mã 30 và 10 chỉ có 1 lần. "
                    "Vì quy tắc chọn mã nhỏ hơn khi số lần bằng nhau nên ta chọn mã 15 thay vì 20. "
                    "Hai dòng cần in lần lượt là 15 và 2."
                ),
            },
        ],
        "solution": (
            "# Đọc dữ liệu và đếm số lần xuất hiện của từng mã thẻ bằng từ điển\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "dem = {}\n"
            "for ma in ds:\n"
            "    if ma in dem:\n"
            "        dem[ma] = dem[ma] + 1\n"
            "    else:\n"
            "        dem[ma] = 1\n"
            "# Tìm mã có tần suất cao nhất, ưu tiên mã nhỏ hơn nếu bằng nhau\n"
            "ma_tot = ds[0]\n"
            "lan_tot = dem[ma_tot]\n"
            "for ma in dem:\n"
            "    so_lan = dem[ma]\n"
            "    if so_lan > lan_tot or (so_lan == lan_tot and ma < ma_tot):\n"
            "        lan_tot = so_lan\n"
            "        ma_tot = ma\n"
            "print(ma_tot)\n"
            "print(lan_tot)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7\n105 102 105 108 102 105 101", 1),
            ("6\n20 15 20 15 30 10", 1),
            ("1\n999", 1),
            ("5\n9 7 5 3 1", 1),
            ("8\n1000000000 500000000 1000000000 500000000 1 2 3 500000000", 2),
            ("6\n777 777 777 777 777 777", 2),
            ("10\n900000000 800000000 700000000 600000000 500000000 900000000 800000000 700000000 600000000 500000000", 2),
            ("200\n" + _gen_list_str([(i % 13) * 100000 + 7 for i in range(200)]), 2),
            ("500\n" + _gen_list_str([123456789 if i % 4 == 0 else (i % 17) * 1000 for i in range(500)]), 2),
            ("1000\n" + _gen_list_str([999999999 if i % 5 == 0 else (888888888 if i % 5 == 1 else i + 10) for i in range(1000)]), 2),
        ],
    },
    # 30. DL004
    {
        "id": "DL004",
        "title": "Chia đội kéo co",
        "filename": "CHIADOI.PY",
        "difficulty": "hard",
        "category": "danh-sach",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội thể thao bên bãi biển Mỹ Khê, N học sinh đứng thành một hàng ngang từ trái sang phải, mỗi bạn có một chỉ số sức khỏe nguyên dương. "
            "Ban tổ chức kẻ một vạch phấn chia hàng thành hai đội liên tiếp không rỗng: đội trái đứng trước vạch và đội phải đứng sau vạch. "
            "Độ hấp dẫn của trận kéo co bằng tích giữa tổng sức khỏe đội trái và tổng sức khỏe đội phải. "
            "Em hãy tìm độ hấp dẫn lớn nhất có thể."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. "
            "Hãy chia dãy tại một vị trí sao cho hai đoạn trái và phải đều khác rỗng và tích tổng hai đoạn đạt giá trị lớn nhất."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là tích lớn nhất giữa tổng đoạn trái và tổng đoạn phải.",
        "constraints": "2 <= N <= 10^5; mỗi phần tử có giá trị từ 1 đến 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 200.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4\n2 3 4 1",
                "explanation": (
                    "Ta có ba cách đặt vạch chia cho dãy 2, 3, 4, 1. "
                    "Chia sau phần tử đầu cho tổng hai đội là 2 và 8 với tích 16; chia sau phần tử thứ hai cho 5 và 5 với tích 25; chia sau phần tử thứ ba cho 9 và 1 với tích 9. "
                    "Giá trị tích lớn nhất đạt được là 25."
                ),
            },
            {
                "input": "3\n5 1 6",
                "explanation": (
                    "Cách chia thứ nhất tách thành 5 và 1, 6 tạo ra hai tổng 5 và 7 với tích bằng 35. "
                    "Cách chia thứ hai tách thành 5, 1 và 6 tạo ra hai tổng 6 và 6 với tích bằng 36. "
                    "Độ hấp dẫn lớn nhất là 36."
                ),
            },
        ],
        "solution": (
            "# Đọc N và danh sách chỉ số sức khỏe\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "tong_het = sum(a)\n"
            "tong_trai = 0\n"
            "tich_max = 0\n"
            "# Duyệt từng vị trí vạch chia từ sau phần tử 0 đến trước phần tử cuối\n"
            "for i in range(n - 1):\n"
            "    tong_trai = tong_trai + a[i]\n"
            "    tong_phai = tong_het - tong_trai\n"
            "    tich = tong_trai * tong_phai\n"
            "    if tich > tich_max:\n"
            "        tich_max = tich\n"
            "print(tich_max)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n2 3 4 1", 1),
            ("3\n5 1 6", 1),
            ("2\n7 9", 1),
            ("6\n10 1 1 1 1 1", 1),
            ("2\n1000000 1000000", 2),
            ("5\n1 1 1 1 1000000", 2),
            ("10\n1 2 3 4 5 6 7 8 9 10", 2),
            ("300\n" + _gen_list_str([1000000 - i * 100 for i in range(300)]), 2),
            ("500\n" + _gen_list_str([(i * 31 + 7) % 1000 + 1 for i in range(500)]), 2),
            ("1000\n" + _gen_list_str([500000 + (i % 100) * 1000 for i in range(1000)]), 2),
        ],
    },
    # 31. DT001
    {
        "id": "DT001",
        "title": "Góp tiền mua quà",
        "filename": "GOPQUA.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tuần, bốn người bạn thân An, Bình, Chi và Dũng cùng rủ nhau đi nhà sách trên đường Điện Biên Phủ ở Đà Nẵng để mua một bộ lắp ghép tặng bạn cùng lớp. "
            "Mỗi bạn mang theo một khoản tiền tiết kiệm riêng tính theo nghìn đồng, còn bộ lắp ghép có giá bán là P nghìn đồng. "
            "Bốn bạn muốn chọn ra đúng hai người góp chung tiền để vừa đủ mua bộ quà đó, tức là tổng số tiền của hai bạn lớn hơn hoặc bằng P. "
            "Hãy đếm xem có bao nhiêu cặp hai bạn khác nhau có thể góp đủ tiền."
        ),
        "requirement": (
            "Cho bốn số tự nhiên A, B, C, D là số tiền của bốn bạn và số tự nhiên P là giá món quà. "
            "Đếm số cặp gồm đúng hai bạn có tổng số tiền lớn hơn hoặc bằng P."
        ),
        "inputDesc": (
            "Dòng 1 ghi 4 số tự nhiên A, B, C, D cách nhau bởi dấu cách. "
            "Dòng 2 ghi số tự nhiên P."
        ),
        "outputDesc": "Một số tự nhiên duy nhất (từ 0 đến 6) là số cặp hai bạn góp đủ tiền.",
        "constraints": "0 <= A, B, C, D, P <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 0 <= A, B, C, D, P <= 100.",
            "Subtest 2 (60%): 0 <= A, B, C, D, P <= 10^6.",
        ],
        "examples": [
            {
                "input": "20 35 15 40\n55",
                "explanation": (
                    "Bốn bạn tạo thành 6 cặp với tổng tiền lần lượt là 20+35=55, 20+15=35, 20+40=60, 35+15=50, 35+40=75 và 15+40=55. "
                    "So sánh với giá 55, các cặp đủ tiền là (20, 35), (20, 40), (35, 40) và (15, 40). "
                    "Có tất cả 4 cặp thỏa mãn."
                ),
            },
            {
                "input": "10 25 30 15\n50",
                "explanation": (
                    "Xét 6 cặp cộng lại ta được các tổng 35, 40, 25, 55, 40 và 45. "
                    "Trong số này chỉ duy nhất cặp (25, 30) có tổng 55 lớn hơn hoặc bằng 50. "
                    "Số cặp góp đủ tiền là 1."
                ),
            },
        ],
        "solution": (
            "# Đọc số tiền của 4 bạn và giá bộ đồ chơi\n"
            "tien = list(map(int, input().split()))\n"
            "p = int(input())\n"
            "dem = 0\n"
            "# Duyệt hết 6 cặp hai bạn khác nhau\n"
            "for i in range(4):\n"
            "    for j in range(i + 1, 4):\n"
            "        if tien[i] + tien[j] >= p:\n"
            "            dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "a, b, c, d = map(int, input().split())\n"
            "p = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("20 35 15 40\n55", 1),
            ("10 25 30 15\n50", 1),
            ("5 5 5 5\n11", 1),
            ("50 50 50 50\n100", 1),
            ("0 0 0 0\n0", 2),
            ("100000 200000 300000 400000\n500000", 2),
            ("500000 500000 500000 499999\n1000000", 2),
            ("1000000 0 1000000 0\n1000000", 2),
            ("250000 750000 500000 500000\n1000000", 2),
            ("999999 1 999998 2\n1000000", 2),
        ],
    },
    # 32. DT002
    {
        "id": "DT002",
        "title": "Số thẻ có tổng chữ số",
        "filename": "DEMTONGCS.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong gian hàng trò chơi dân gian tại lễ hội chợ Cồn, ban tổ chức phát ra các tấm vé số mang số tự nhiên có đúng M chữ số với chữ số đầu tiên khác 0. "
            "Luật chơi quy định rằng những tấm vé nào có tổng tất cả các chữ số bằng đúng con số may mắn S do người dẫn chương trình quay ra sẽ nhận được một phần quà lưu niệm. "
            "Bé Bảo Ngọc rất tò mò muốn biết có bao nhiêu số tự nhiên hợp lệ giành được phần thưởng trong lượt quay này."
        ),
        "requirement": (
            "Cho hai số nguyên dương M và S. "
            "Hãy đếm số lượng số tự nhiên có đúng M chữ số (chữ số đầu tiên khác 0) sao cho tổng các chữ số của nó bằng đúng S."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương M và S cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số lượng số thỏa mãn điều kiện.",
        "constraints": "1 <= M <= 4; 1 <= S <= 36.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 2.",
            "Subtest 2 (60%): 1 <= M <= 4.",
        ],
        "examples": [
            {
                "input": "2 5",
                "explanation": (
                    "Các số có đúng 2 chữ số (từ 10 đến 99) có tổng hai chữ số bằng 5 là 14, 23, 32, 41 và 50. "
                    "Số 05 không được tính vì chữ số đầu tiên phải khác 0. "
                    "Tổng cộng có 5 số thỏa mãn."
                ),
            },
            {
                "input": "3 2",
                "explanation": (
                    "Xét các số có 3 chữ số từ 100 đến 999 với tổng các chữ số bằng 2. "
                    "Chỉ có ba số thỏa mãn là 101, 110 và 200. "
                    "Số lượng cần tìm là 3."
                ),
            },
        ],
        "solution": (
            "# Đọc số chữ số M và tổng chữ số S\n"
            "m, s = map(int, input().split())\n"
            "bat_dau = 10 ** (m - 1)\n"
            "ket_thuc = 10 ** m\n"
            "dem = 0\n"
            "for so in range(bat_dau, ket_thuc):\n"
            "    tam = so\n"
            "    tong = 0\n"
            "    while tam > 0:\n"
            "        tong = tong + (tam % 10)\n"
            "        tam = tam // 10\n"
            "    if tong == s:\n"
            "        dem = dem + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("2 5", 1),
            ("1 7", 1),
            ("2 18", 1),
            ("2 19", 1),
            ("3 2", 2),
            ("3 10", 2),
            ("3 27", 2),
            ("4 1", 2),
            ("4 15", 2),
            ("4 36", 2),
        ],
    },
    # 33. DT003
    {
        "id": "DT003",
        "title": "Ghép khung tam giác",
        "filename": "TAMGIAC.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong xưởng mộc mini tại Nhà thiếu nhi Đà Nẵng, thầy giáo chuẩn bị N thanh gỗ mỏng có độ dài nguyên dương đánh số từ 1 đến N. "
            "Các bạn nhỏ cần chọn ra ba thanh gỗ ở ba vị trí khác nhau để ghép thành một khung hình tam giác. "
            "Ba thanh gỗ ghép được thành tam giác khi tổng độ dài hai thanh bất kỳ luôn lớn hơn thanh còn lại. "
            "Hãy đếm xem có bao nhiêu bộ ba thanh gỗ khác nhau thỏa mãn."
        ),
        "requirement": (
            "Cho N số nguyên dương là độ dài của N thanh gỗ. "
            "Hãy đếm số bộ ba chỉ số (i, j, k) thỏa 1 <= i < j < k <= N sao cho ba thanh gỗ tương ứng ghép thành một tam giác."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi N số nguyên dương là độ dài các thanh gỗ, cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là số bộ ba thanh gỗ ghép được thành tam giác.",
        "constraints": "3 <= N <= 60; độ dài mỗi thanh gỗ từ 1 đến 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 15.",
            "Subtest 2 (60%): 3 <= N <= 60.",
        ],
        "examples": [
            {
                "input": "4\n3 4 5 8",
                "explanation": (
                    "Bốn thanh gỗ tạo thành 4 bộ ba là (3, 4, 5), (3, 4, 8), (3, 5, 8) và (4, 5, 8). "
                    "Kiểm tra điều kiện tổng hai cạnh nhỏ lớn hơn cạnh lớn nhất: 3+4 > 5 đúng, 3+4 > 8 sai, 3+5 > 8 sai và 4+5 > 8 đúng. "
                    "Vậy có đúng 2 bộ ba ghép thành tam giác."
                ),
            },
            {
                "input": "5\n2 3 4 5 6",
                "explanation": (
                    "Trong 10 bộ ba có thể chọn từ 5 thanh gỗ, ba bộ ba (2, 3, 5), (2, 3, 6) và (2, 4, 6) không thỏa mãn vì tổng hai thanh ngắn không lớn hơn thanh dài nhất. "
                    "Bảy bộ ba còn lại gồm (2, 3, 4), (2, 4, 5), (2, 5, 6), (3, 4, 5), (3, 4, 6), (3, 5, 6) và (4, 5, 6) đều tạo được tam giác. "
                    "Tổng số cách chọn là 7."
                ),
            },
        ],
        "solution": (
            "# Đọc N và sắp xếp độ dài các thanh gỗ tăng dần\n"
            "n = int(input())\n"
            "a = sorted(map(int, input().split()))\n"
            "dem = 0\n"
            "# Vì a[i] <= a[j] <= a[k], chỉ cần kiểm tra a[i] + a[j] > a[k]\n"
            "for i in range(n - 2):\n"
            "    for j in range(i + 1, n - 1):\n"
            "        tong_hai = a[i] + a[j]\n"
            "        for k in range(j + 1, n):\n"
            "            if tong_hai > a[k]:\n"
            "                dem = dem + 1\n"
            "            else:\n"
            "                break\n"
            "print(dem)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("4\n3 4 5 8", 1),
            ("5\n2 3 4 5 6", 1),
            ("3\n5 5 5", 1),
            ("4\n1 2 4 8", 1),
            ("10\n1 1 2 3 5 8 13 21 34 55", 2),
            ("10\n10 10 10 10 10 10 10 10 10 10", 2),
            ("25\n" + _gen_list_str([i * 3 + 2 for i in range(1, 26)]), 2),
            ("40\n" + _gen_list_str([(i * 17) % 100 + 5 for i in range(1, 41)]), 2),
            ("60\n" + _gen_list_str([1000000 - i * 1000 for i in range(60)]), 2),
            ("60\n" + _gen_list_str([500 + (i % 7) * 100 for i in range(60)]), 2),
        ],
    },
    # 34. DT004
    {
        "id": "DT004",
        "title": "Cặp số chia hết cho K",
        "filename": "CAPCHIAK.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi giao lưu Câu lạc bộ Toán học nhí phường Thanh Khê, cô giáo phát cho N học sinh các tấm thẻ đánh số từ 1 đến N. "
            "Cô chọn số nguyên dương K rồi mời hai bạn khác nhau ghép cặp nếu tổng hai số thẻ của họ chia hết cho K. "
            "Hai cặp chỉ khác thứ tự đứng của cùng hai bạn chỉ tính là một cặp. "
            "Với N có thể rất lớn, em hãy tính nhanh tổng số cặp hợp lệ."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. "
            "Hãy đếm số cặp số tự nhiên (i, j) thỏa mãn 1 <= i < j <= N sao cho tổng (i + j) chia hết cho K."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là tổng số cặp (i, j) thỏa mãn yêu cầu.",
        "constraints": "1 <= N <= 10^9; 2 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000 và 2 <= K <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^9 và 2 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 3",
                "explanation": (
                    "Với 5 thẻ đánh số từ 1 đến 5 và K bằng 3, ta kiểm tra các cặp có tổng chia hết cho 3. "
                    "Các cặp hợp lệ gồm (1, 2) tổng 3, (1, 5) tổng 6, (2, 4) tổng 6 và (4, 5) tổng 9. "
                    "Tổng cộng có 4 cặp thỏa mãn."
                ),
            },
            {
                "input": "6 4",
                "explanation": (
                    "Trong 6 thẻ từ 1 đến 6, các cặp hai số khác nhau có tổng là bội của 4 gồm (1, 3) tổng 4, (2, 6) tổng 8 và (3, 5) tổng 8. "
                    "Số 4 không có số khác nào trong dãy để cộng lại chia hết cho 4. "
                    "Vậy có tất cả 3 cặp."
                ),
            },
        ],
        "solution": (
            "# Đọc N và K\n"
            "n, k = map(int, input().split())\n"
            "thuong = n // k\n"
            "du = n % k\n"
            "# Số lượng số chia hết cho K trong đoạn 1..N\n"
            "c0 = thuong\n"
            "kq = c0 * (c0 - 1) // 2\n"
            "# Ghép số dư d với số dư k - d khi 1 <= d < k - d\n"
            "nua = (k - 1) // 2\n"
            "for d in range(1, nua + 1):\n"
            "    cd = thuong + (1 if d <= du else 0)\n"
            "    ck = thuong + (1 if (k - d) <= du else 0)\n"
            "    kq = kq + cd * ck\n"
            "# Nếu K chẵn, ghép các số cùng dư K // 2 với nhau\n"
            "if k % 2 == 0:\n"
            "    giua = k // 2\n"
            "    cm = thuong + (1 if giua <= du else 0)\n"
            "    kq = kq + cm * (cm - 1) // 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 3", 1),
            ("6 4", 1),
            ("1 2", 1),
            ("100 7", 1),
            ("1000 100", 2),
            ("100000 2", 2),
            ("1000000000 3", 2),
            ("1000000000 100000", 2),
            ("999999999 99991", 2),
            ("123456789 54321", 2),
        ],
    },
    # 35. MP001
    {
        "id": "MP001",
        "title": "Robot leo dốc Sơn Trà",
        "filename": "LEODOC.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ mang chú robot mặt trời thử nghiệm trên một con dốc dài H mét ở bán đảo Sơn Trà. "
            "Ban ngày có nắng, robot leo lên được A mét dọc theo dốc. "
            "Ban đêm mặt dốc trơn làm robot trượt lùi xuống B mét. "
            "Ngay khi robot đạt tới hoặc vượt mốc H mét vào ban ngày, robot bám vào trạm đích và dừng hẳn không trượt nữa. "
            "Hãy tính số ngày robot cần để lên tới đỉnh dốc."
        ),
        "requirement": (
            "Cho chiều dài con dốc H, quãng đường leo ban ngày A và quãng đường trượt ban đêm B. "
            "Tính số ngày robot cần để lần đầu tiên đạt tới hoặc vượt độ cao H."
        ),
        "inputDesc": "Một dòng duy nhất ghi 3 số nguyên dương H, A, B cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là số ngày robot leo lên tới đỉnh dốc.",
        "constraints": "1 <= H <= 10^6; 1 <= B < A <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= H <= 1000.",
            "Subtest 2 (60%): 1 <= H <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 4 2",
                "explanation": (
                    "Ngày 1 robot leo lên 4 mét rồi đêm trượt về 2 mét; ngày 2 leo tới 6 mét rồi trượt về 4 mét; ngày 3 leo tới 8 mét rồi trượt về 6 mét. "
                    "Sang ngày 4 robot leo thêm 4 mét lên đúng 10 mét và chạm đỉnh ngay. "
                    "Như vậy robot cần 4 ngày."
                ),
            },
            {
                "input": "11 5 2",
                "explanation": (
                    "Ngày 1 robot đạt 5 mét rồi đêm tụt xuống 3 mét, ngày 2 leo tới 8 mét rồi đêm tụt xuống 6 mét. "
                    "Đến ban ngày thứ 3, từ mốc 6 mét robot leo thêm 5 mét lên đúng 11 mét và hoàn thành. "
                    "Tổng thời gian là 3 ngày."
                ),
            },
        ],
        "solution": (
            "# Đọc chiều cao dốc H, bước leo ngày A và bước trượt đêm B\n"
            "h, a, b = map(int, input().split())\n"
            "if a >= h:\n"
            "    ngay = 1\n"
            "else:\n"
            "    # Trước ngày cuối cần đạt ít nhất H - A mét, mỗi chu kỳ tiến thêm A - B mét\n"
            "    con_lai = h - a\n"
            "    buoc = a - b\n"
            "    ngay = (con_lai + buoc - 1) // buoc + 1\n"
            "print(ngay)"
        ),
        "starterCode": (
            "h, a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 4 2", 1),
            ("11 5 2", 1),
            ("5 7 2", 1),
            ("100 10 9", 1),
            ("1000000 2 1", 2),
            ("1000000 1000 999", 2),
            ("1000000 1000000 1", 2),
            ("999999 500 200", 2),
            ("1 10 5", 2),
            ("500000 37 12", 2),
        ],
    },
    # 36. MP002
    {
        "id": "MP002",
        "title": "Chia kẹo theo vòng",
        "filename": "CHIAKEO.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Trong buổi dã ngoại tại công viên Biển Đông, chị phụ trách mang túi lớn gồm N viên kẹo chia cho K bạn nhỏ ngồi vòng tròn đánh số từ 1 đến K. "
            "Chị phát tăng dần theo từng lượt: lượt 1 phát 1 viên cho bạn 1, lượt 2 phát 2 viên cho bạn 2, cứ xoay vòng sau bạn K lại quay về bạn 1 và lượt thứ t phát t viên. "
            "Khi số kẹo còn lại không đủ cho lượt tiếp theo thì chị dừng ngay."
        ),
        "requirement": (
            "Cho số kẹo N và số bạn K. "
            "Hãy cho biết sau khi dừng chia, mỗi bạn từ 1 đến K nhận được tổng cộng bao nhiêu viên kẹo và trong túi còn thừa lại bao nhiêu viên."
        ),
        "inputDesc": "Một dòng duy nhất chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": (
            "Gồm 2 dòng: dòng 1 ghi K số tự nhiên cách nhau bởi dấu cách là số kẹo của từng bạn từ 1 đến K; "
            "dòng 2 ghi số kẹo còn dư trong túi."
        ),
        "constraints": "1 <= N <= 10^6; 1 <= K <= 20.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500 và 1 <= K <= 10.",
            "Subtest 2 (60%): 1 <= N <= 10^6 và 1 <= K <= 20.",
        ],
        "examples": [
            {
                "input": "12 3",
                "explanation": (
                    "Bốn lượt đầu lần lượt phát 1 viên cho bạn 1, 2 viên cho bạn 2, 3 viên cho bạn 3 và 4 viên cho bạn 1, dùng hết 10 viên kẹo. "
                    "Đến lượt 5 cần 5 viên nhưng túi chỉ còn 2 viên nên phải dừng lại. "
                    "Số kẹo ba bạn nhận được là 5, 2, 3 và còn dư 2 viên."
                ),
            },
            {
                "input": "20 4",
                "explanation": (
                    "Lượt 1 đến lượt 4 phát lần lượt 1, 2, 3, 4 viên cho bốn bạn, lượt 5 phát thêm 5 viên cho bạn 1, tổng đã phát 15 viên. "
                    "Lượt 6 cần 6 viên nhưng chỉ còn 5 viên nên dừng. "
                    "Bốn bạn có số kẹo là 6, 2, 3, 4 và túi còn thừa 5 viên."
                ),
            },
        ],
        "solution": (
            "# Đọc số kẹo N và số bạn K\n"
            "n, k = map(int, input().split())\n"
            "keo = [0] * k\n"
            "luot = 1\n"
            "con_lai = n\n"
            "# Lặp phát kẹo theo vòng tròn chừng nào còn đủ cho lượt tiếp theo\n"
            "while con_lai >= luot:\n"
            "    chi_so = (luot - 1) % k\n"
            "    keo[chi_so] = keo[chi_so] + luot\n"
            "    con_lai = con_lai - luot\n"
            "    luot = luot + 1\n"
            "dong_1 = \"\"\n"
            "for i in range(k):\n"
            "    if i > 0:\n"
            "        dong_1 = dong_1 + \" \"\n"
            "    dong_1 = dong_1 + str(keo[i])\n"
            "print(dong_1)\n"
            "print(con_lai)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("12 3", 1),
            ("20 4", 1),
            ("1 5", 1),
            ("15 5", 1),
            ("100 1", 2),
            ("1000 7", 2),
            ("500500 20", 2),
            ("999999 13", 2),
            ("1000000 20", 2),
            ("1000000 19", 2),
        ],
    },
    # 37. MP003
    {
        "id": "MP003",
        "title": "Tưới vườn hoa công viên",
        "filename": "TUOIHOA.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Dọc đường Bạch Đằng ven sông Hàn có N luống hoa cúc thẳng hàng đánh số từ 1 đến N. "
            "Bác công nhân đặt K vòi phun nước tự động tại các vị trí tăng dần từ x1 đến xK. "
            "Ở phút thứ 1, nước tưới ướt các luống có đặt vòi. "
            "Sang mỗi phút tiếp theo, vùng nước từ mỗi vòi lan thêm 1 luống sang trái và 1 luống sang phải. "
            "Em hãy tính số phút ít nhất để toàn bộ N luống hoa đều ướt."
        ),
        "requirement": (
            "Cho tổng số luống hoa N, số vòi nước K và K vị trí đặt vòi tăng dần. "
            "Tính thời gian tối thiểu tính bằng phút để tất cả các luống từ 1 đến N đều có nước."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và K cách nhau bởi dấu cách. "
            "Dòng 2 ghi K số nguyên dương tăng dần là vị trí các vòi nước."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là số phút ít nhất cần tưới.",
        "constraints": "1 <= K <= N <= 10^5; 1 <= x1 < x2 < ... < xK <= N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "7 2\n2 6",
                "explanation": (
                    "Ở phút 1 các luống 2 và 6 được tưới ướt; sang phút 2 nước lan ra các luống 1, 3, 5 và 7. "
                    "Riêng luống số 4 nằm chính giữa hai vòi phải đợi đến phút 3 mới có nước lan tới. "
                    "Vì vậy cần ít nhất 3 phút để tưới hết 7 luống."
                ),
            },
            {
                "input": "10 2\n4 9",
                "explanation": (
                    "Vòi tại vị trí 4 cần 4 phút mới lan tới luống đầu tiên số 1, trong khi vòi tại 9 chỉ cần 2 phút để tới luống cuối số 10. "
                    "Khoảng giữa hai vòi từ 4 đến 9 chỉ mất 3 phút là phủ kín hết các luống 5, 6, 7 và 8. "
                    "Do đó thời gian ngắn nhất để tưới hết vườn là 4 phút."
                ),
            },
        ],
        "solution": (
            "# Đọc N, K và danh sách vị trí đặt vòi tăng dần\n"
            "n, k = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "# Thời gian tưới tới đầu trái (luống 1) và đầu phải (luống N)\n"
            "phut_max = x[0]\n"
            "duoi_phai = n - x[k - 1] + 1\n"
            "if duoi_phai > phut_max:\n"
            "    phut_max = duoi_phai\n"
            "# Kiểm tra từng khoảng giữa hai vòi liên tiếp\n"
            "for i in range(1, k):\n"
            "    giua = (x[i] - x[i - 1]) // 2 + 1\n"
            "    if giua > phut_max:\n"
            "        phut_max = giua\n"
            "print(phut_max)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "x = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("7 2\n2 6", 1),
            ("10 2\n4 9", 1),
            ("1 1\n1", 1),
            ("5 5\n1 2 3 4 5", 1),
            ("100000 1\n1", 2),
            ("100000 1\n50000", 2),
            ("100000 2\n1 100000", 2),
            ("99999 2\n1 99999", 2),
            ("100000 5\n10000 30000 55000 80000 95000", 2),
            ("100000 100\n" + _gen_list_str([i * 1000 - 500 for i in range(1, 101)]), 2),
        ],
    },
    # 38. MP004
    {
        "id": "MP004",
        "title": "Xếp hàng ba nhóm",
        "filename": "XEPHANG3N.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Tại buổi đồng diễn ở sân vận động Hòa Xuân, N học sinh mang số báo danh từ 1 đến N được xếp thành ba nhóm nối tiếp nhau. "
            "Nhóm một gồm các số chia hết cho 5 xếp tăng dần. "
            "Nhóm hai gồm các số chia hết cho 3 nhưng không chia hết cho 5 xếp giảm dần. "
            "Nhóm ba gồm tất cả các số còn lại xếp tăng dần. "
            "Em hãy tìm số báo danh của bạn đứng ở vị trí thứ K trong hàng."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. "
            "Hãy tìm số báo danh đứng tại vị trí thứ K (đếm từ 1) sau khi sắp xếp các số từ 1 đến N thành ba nhóm theo quy tắc trên."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là số báo danh ở vị trí thứ K.",
        "constraints": "1 <= K <= N <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 10^4.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 4",
                "explanation": (
                    "Với 10 học sinh, nhóm 1 chia hết cho 5 tăng dần là 5, 10; nhóm 2 chia hết cho 3 không chia hết cho 5 giảm dần là 9, 6, 3; nhóm 3 còn lại là 1, 2, 4, 7, 8. "
                    "Ghép cả hàng ta được dãy 5, 10, 9, 6, 3, 1, 2, 4, 7, 8. "
                    "Người đứng ở vị trí thứ 4 mang số báo danh 6."
                ),
            },
            {
                "input": "10 8",
                "explanation": (
                    "Vẫn với hàng xếp 5, 10, 9, 6, 3, 1, 2, 4, 7, 8 của 10 bạn, hai nhóm đầu chiếm tổng cộng 5 vị trí. "
                    "Vị trí thứ 8 nằm ở phần tử thứ ba của nhóm 3 là 1, 2, 4, 7, 8. "
                    "Số báo danh cần tìm là 4."
                ),
            },
        ],
        "solution": (
            "# Đọc N và vị trí K\n"
            "n, k = map(int, input().split())\n"
            "# Tính số lượng phần tử của nhóm 1 và nhóm 2\n"
            "g1 = n // 5\n"
            "g2 = n // 3 - n // 15\n"
            "if k <= g1:\n"
            "    kq = k * 5\n"
            "elif k <= g1 + g2:\n"
            "    # Nhóm 2 giảm dần, quy đổi sang thứ tự tăng dần m (mỗi khối 15 có 4 số)\n"
            "    m = g2 - (k - g1) + 1\n"
            "    q = (m - 1) // 4\n"
            "    r = (m - 1) % 4\n"
            "    kq = 15 * q + (r + 1) * 3\n"
            "else:\n"
            "    # Nhóm 3 tăng dần, mỗi khối 15 có đúng 8 số không chia hết cho 3 và 5\n"
            "    du_nhom3 = [1, 2, 4, 7, 8, 11, 13, 14]\n"
            "    p = k - g1 - g2\n"
            "    q = (p - 1) // 8\n"
            "    r = (p - 1) % 8\n"
            "    kq = 15 * q + du_nhom3[r]\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 4", 1),
            ("10 8", 1),
            ("1 1", 1),
            ("30 10", 1),
            ("100 100", 2),
            ("1000000000000 1", 2),
            ("1000000000000 200000000000", 2),
            ("1000000000000 200000000001", 2),
            ("1000000000000 466666666667", 2),
            ("987654321012 765432109876", 2),
        ],
    },
    # 39. LH001
    {
        "id": "LH001",
        "title": "Lát gạch sân khấu",
        "filename": "LATGACH.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sân khấu hình chữ nhật ngoài trời của Trường Tiểu học Huỳnh Ngọc Huệ ban đầu có A hàng gạch vuông, mỗi hàng B viên gạch. "
            "Chuẩn bị đêm văn nghệ tại Đà Nẵng, nhà trường lát thêm N hàng gạch nữa với mỗi hàng vẫn gồm B viên. "
            "Thầy hiệu trưởng muốn sơn màu vàng toàn bộ các viên gạch nằm dọc theo đường viền ngoài cùng của sân khấu mới. "
            "Hãy tính tổng số gạch sau khi lát thêm và số gạch trên đường viền."
        ),
        "requirement": (
            "Cho ba số tự nhiên A, B, N. "
            "Hãy in trên một dòng hai số: tổng số viên gạch của sân khấu mới và số viên gạch nằm trên đường viền ngoài cùng."
        ),
        "inputDesc": "Một dòng duy nhất gồm 3 số tự nhiên A, B, N cách nhau bởi dấu cách.",
        "outputDesc": "Một dòng gồm 2 số tự nhiên cách nhau bởi dấu cách: tổng số viên gạch và số viên gạch đường viền.",
        "constraints": "2 <= A, B <= 10^4; 0 <= N <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B <= 50 và 0 <= N <= 50.",
            "Subtest 2 (60%): 2 <= A, B <= 10^4 và 0 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 4 2",
                "explanation": (
                    "Sau khi lát thêm 2 hàng, sân khấu có 3 + 2 = 5 hàng và mỗi hàng 4 viên nên tổng số gạch là 5 * 4 = 20 viên. "
                    "Đường viền ngoài cùng gồm 2 cạnh dài 5 viên và 2 cạnh rộng 4 viên, trừ đi 4 viên góc bị đếm lặp nên có 2 * (5 + 4) - 4 = 14 viên. "
                    "Hai số cần tìm là 20 và 14."
                ),
            },
            {
                "input": "4 5 1",
                "explanation": (
                    "Sân khấu mới có 4 + 1 = 5 hàng và 5 cột, tổng cộng 5 * 5 = 25 viên gạch. "
                    "Phần bên trong không chạm viền có kích thước 3 * 3 = 9 viên nên số gạch viền là 25 - 9 = 16 viên. "
                    "Hai số thu được là 25 và 16."
                ),
            },
        ],
        "solution": (
            "# Đọc số hàng ban đầu A, số cột B và số hàng lát thêm N\n"
            "a, b, n = map(int, input().split())\n"
            "tong_hang = a + n\n"
            "tong_gach = tong_hang * b\n"
            "# Số gạch đường viền ngoài cùng của hình chữ nhật kích thước tong_hang x b\n"
            "gach_vien = 2 * (tong_hang + b) - 4\n"
            "print(tong_gach, gach_vien)"
        ),
        "starterCode": (
            "a, b, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 4 2", 1),
            ("4 5 1", 1),
            ("2 2 0", 1),
            ("10 2 5", 1),
            ("100 200 50", 2),
            ("1000 1000 0", 2),
            ("5000 3000 2000", 2),
            ("10000 10000 10000", 2),
            ("2 10000 10000", 2),
            ("9999 8888 7777", 2),
        ],
    },
    # 40. LH002
    {
        "id": "LH002",
        "title": "Tô màu hai chữ thập",
        "filename": "CHUTHAP.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng trưng bày nghệ thuật của Bảo tàng Điêu khắc Chăm Đà Nẵng, các em học sinh được trải nghiệm trang trí trên một bảng ô vuông lớn gồm N hàng và N cột, đánh số từ 1 đến N. "
            "Bé Gia Hân chọn hai ô có tọa độ (a, b) và (x, y), rồi tô màu toàn bộ hàng và cột đi qua từng ô đã chọn. "
            "Nếu một ô vuông bị tô đi tô lại nhiều lần thì vẫn chỉ được tính là một ô đã tô màu. "
            "Em hãy tính tổng số ô vuông có màu trên bảng sau khi Gia Hân hoàn thành."
        ),
        "requirement": (
            "Cho kích thước bảng vuông N và tọa độ hai ô (a, b), (x, y). "
            "Tính tổng số ô được tô màu khi tô kín toàn bộ hàng a, cột b, hàng x và cột y."
        ),
        "inputDesc": (
            "Dòng 1 ghi số nguyên dương N. "
            "Dòng 2 ghi hai số nguyên dương a và b cách nhau bởi dấu cách. "
            "Dòng 3 ghi hai số nguyên dương x và y cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là tổng số ô được tô màu trên bảng.",
        "constraints": "1 <= N <= 10^4; 1 <= a, b, x, y <= N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^4.",
        ],
        "examples": [
            {
                "input": "5\n2 2\n4 5",
                "explanation": (
                    "Hai ô (2, 2) và (4, 5) nằm ở 2 hàng khác nhau và 2 cột khác nhau trên bảng 5x5. "
                    "Hai hàng tô được 10 ô, hai cột tô thêm 10 ô nhưng có 4 ô giao nhau giữa hai hàng và hai cột bị tính trùng. "
                    "Số ô được tô màu là 10 + 10 - 4 = 16."
                ),
            },
            {
                "input": "5\n2 1\n2 4",
                "explanation": (
                    "Hai ô (2, 1) và (2, 4) nằm trên cùng hàng 2 nên thực chất chỉ có 1 hàng và 2 cột được tô. "
                    "Hàng 2 gồm 5 ô, hai cột 1 và 4 gồm 10 ô, trừ đi 2 ô giao nhau là (2, 1) và (2, 4). "
                    "Tổng số ô có màu bằng 5 + 10 - 2 = 13."
                ),
            },
        ],
        "solution": (
            "# Đọc kích thước bảng N và tọa độ hai ô\n"
            "n = int(input())\n"
            "a, b = map(int, input().split())\n"
            "x, y = map(int, input().split())\n"
            "# Đếm số hàng phân biệt và số cột phân biệt được tô\n"
            "so_hang = 1 if a == x else 2\n"
            "so_cot = 1 if b == y else 2\n"
            "# Áp dụng công thức bù trừ cho giao điểm của các hàng và cột\n"
            "tong_o = so_hang * n + so_cot * n - so_hang * so_cot\n"
            "print(tong_o)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a, b = map(int, input().split())\n"
            "x, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5\n2 2\n4 5", 1),
            ("5\n2 1\n2 4", 1),
            ("5\n3 3\n3 3", 1),
            ("1\n1 1\n1 1", 1),
            ("100\n10 50\n90 50", 2),
            ("1000\n1 1\n1000 1000", 2),
            ("5000\n2500 2500\n2500 2500", 2),
            ("10000\n1 2\n3 4", 2),
            ("10000\n777 100\n777 9999", 2),
            ("10000\n100 888\n9999 888", 2),
        ],
    },
    # 41. LH003
    {
        "id": "LH003",
        "title": "Hai tấm thảm chồng nhau",
        "filename": "TAMTHAM.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Trên sân cỏ dưới chân núi Ngũ Hành Sơn, hai lớp 5A và 5B trải hai tấm thảm hình chữ nhật song song với trục tọa độ trên mặt lưới. "
            "Mỗi tấm thảm được xác định bởi tọa độ nguyên không âm của góc trái dưới và góc phải trên. "
            "Thầy quản trò muốn kiểm tra hai tấm thảm có chồng lên nhau tạo thành phần diện tích chung lớn hơn 0 hay không. "
            "Trường hợp chỉ chạm nhau ở cạnh hoặc góc không tính là chồng lấn."
        ),
        "requirement": (
            "Cho tọa độ góc trái dưới và góc phải trên của hai hình chữ nhật (x1, y1, x2, y2) và (x3, y3, x4, y4). "
            "In YES nếu hai hình chữ nhật có phần giao diện tích dương, ngược lại in NO."
        ),
        "inputDesc": (
            "Dòng 1 ghi bốn số tự nhiên x1, y1, x2, y2 của tấm thảm thứ nhất. "
            "Dòng 2 ghi bốn số tự nhiên x3, y3, x4, y4 của tấm thảm thứ hai."
        ),
        "outputDesc": "In YES nếu hai tấm thảm chồng lấn diện tích dương, ngược lại in NO.",
        "constraints": "0 <= x1 < x2 <= 10^6; 0 <= y1 < y2 <= 10^6; 0 <= x3 < x4 <= 10^6; 0 <= y3 < y4 <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): Các tọa độ không vượt quá 100.",
            "Subtest 2 (60%): Các tọa độ không vượt quá 10^6.",
        ],
        "examples": [
            {
                "input": "1 1 5 4\n3 2 7 6",
                "explanation": (
                    "Theo phương ngang, đoạn [1, 5] và đoạn [3, 7] giao nhau trên đoạn [3, 5] có chiều rộng bằng 2. "
                    "Theo phương dọc, đoạn [1, 4] và đoạn [2, 6] giao nhau trên đoạn [2, 4] có chiều cao bằng 2. "
                    "Phần chồng lấn có diện tích 2 * 2 = 4 dương nên in YES."
                ),
            },
            {
                "input": "0 0 4 4\n4 1 8 5",
                "explanation": (
                    "Hai tấm thảm có khoảng ngang là [0, 4] và [4, 8] nên chỉ chạm nhau đúng tại đường x = 4 với độ rộng phần giao bằng 0. "
                    "Vì diện tích phần chung bằng 0 không phải diện tích dương nên hai tấm thảm không chồng lấn. "
                    "Chương trình in NO."
                ),
            },
        ],
        "solution": (
            "# Đọc tọa độ hai tấm thảm hình chữ nhật\n"
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "x3, y3, x4, y4 = map(int, input().split())\n"
            "# Tính chiều rộng và chiều cao của phần giao\n"
            "rong = min(x2, x4) - max(x1, x3)\n"
            "cao = min(y2, y4) - max(y1, y3)\n"
            "if rong > 0 and cao > 0:\n"
            "    print(\"YES\")\n"
            "else:\n"
            "    print(\"NO\")"
        ),
        "starterCode": (
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "x3, y3, x4, y4 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 1 5 4\n3 2 7 6", 1),
            ("0 0 4 4\n4 1 8 5", 1),
            ("2 2 8 8\n3 3 5 5", 1),
            ("0 0 3 3\n3 3 6 6", 1),
            ("10 20 50 60\n10 20 50 60", 2),
            ("0 0 1000000 1000000\n999999 999999 1000000 1000000", 2),
            ("0 0 500000 500000\n500001 0 1000000 500000", 2),
            ("100 100 200 500\n50 200 300 300", 2),
            ("0 100 1000000 200\n500000 200 600000 900000", 2),
            ("500 500 1000 1000\n0 0 501 501", 2),
        ],
    },
    # 42. LH004
    {
        "id": "LH004",
        "title": "Bảng đèn LED cầu Rồng",
        "filename": "DENLED.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": True,
        "story": (
            "Gần cầu Rồng ở Đà Nẵng có màn hình LED khổng lồ gồm M hàng đánh số 1 đến M và N cột đánh số 1 đến N. "
            "Ban đầu tất cả bóng đèn đều sáng màu Xanh. "
            "Kỹ sư thực hiện hai bước: bước một đổi màu toàn bộ bóng ở các hàng lẻ từ Xanh sang Đỏ; bước hai đổi màu toàn bộ bóng ở các cột chẵn sao cho Xanh thành Đỏ còn Đỏ lại thành Xanh. "
            "Hãy đếm số bóng Xanh và số bóng Đỏ sau hai bước."
        ),
        "requirement": (
            "Cho kích thước màn hình M hàng và N cột. "
            "Sau hai bước đổi màu ở tất cả các hàng lẻ rồi đến tất cả các cột chẵn, hãy in số bóng Xanh ở dòng 1 và số bóng Đỏ ở dòng 2."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương M và N cách nhau bởi dấu cách.",
        "outputDesc": (
            "Gồm 2 dòng: dòng 1 ghi số lượng bóng màu Xanh; "
            "dòng 2 ghi số lượng bóng màu Đỏ."
        ),
        "constraints": "1 <= M, N <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 500.",
            "Subtest 2 (60%): 1 <= M, N <= 10^9.",
        ],
        "examples": [
            {
                "input": "3 3",
                "explanation": (
                    "Bảng 3x3 có 2 hàng lẻ (1, 3), 1 hàng chẵn (2), 2 cột lẻ (1, 3) và 1 cột chẵn (2). "
                    "Bóng giữ màu Xanh nằm ở giao hàng chẵn với cột lẻ (1*2 = 2 bóng) và giao hàng lẻ với cột chẵn do đổi màu hai lần (2*1 = 2 bóng), tổng là 4 bóng Xanh. "
                    "Phần còn lại 9 - 4 = 5 bóng có màu Đỏ."
                ),
            },
            {
                "input": "4 5",
                "explanation": (
                    "Với 4 hàng và 5 cột, ta có 2 hàng lẻ, 2 hàng chẵn, 3 cột lẻ và 2 cột chẵn. "
                    "Số bóng màu Xanh là 2*3 + 2*2 = 10 bóng. "
                    "Tổng màn hình có 20 bóng nên số bóng màu Đỏ cũng là 20 - 10 = 10 bóng."
                ),
            },
        ],
        "solution": (
            "# Đọc số hàng M và số cột N\n"
            "m, n = map(int, input().split())\n"
            "hang_le = (m + 1) // 2\n"
            "hang_chan = m // 2\n"
            "cot_le = (n + 1) // 2\n"
            "cot_chan = n // 2\n"
            "# Bóng màu Xanh bị đổi màu 0 lần (hàng chẵn, cột lẻ) hoặc 2 lần (hàng lẻ, cột chẵn)\n"
            "xanh = hang_chan * cot_le + hang_le * cot_chan\n"
            "do = m * n - xanh\n"
            "print(xanh)\n"
            "print(do)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("3 3", 1),
            ("4 5", 1),
            ("1 1", 1),
            ("2 2", 1),
            ("1 1000000000", 2),
            ("1000000000 1", 2),
            ("1000000000 1000000000", 2),
            ("999999999 999999999", 2),
            ("123456789 987654321", 2),
            ("1000000000 999999999", 2),
        ],
    },
    # 43. TU001
    {
        "id": "TU001",
        "title": "Mua bánh liên hoan",
        "filename": "MUABANH.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Chuẩn bị liên hoan cuối học kỳ, lớp trưởng Hoàng Nam cầm N nghìn đồng ra tiệm bánh gần chợ Hàn để mua thật nhiều bánh su kem cho cả lớp. "
            "Tiệm bánh bán theo ba mức đóng gói: hộp lớn 30 cái giá P1 nghìn đồng, hộp nhỏ 5 cái giá P2 nghìn đồng và bánh lẻ 1 cái giá P3 nghìn đồng. "
            "Giá bán luôn ưu đãi theo kích thước gói sao cho mua hộp lớn rẻ hơn hộp nhỏ tính trên mỗi cái bánh và mua hộp nhỏ rẻ hơn mua lẻ. "
            "Em hãy tính số cái bánh nhiều nhất mà Hoàng Nam có thể mua được."
        ),
        "requirement": (
            "Cho số tiền N và ba mức giá P1, P2, P3 (tính theo nghìn đồng) lần lượt cho hộp 30 cái, hộp 5 cái và 1 cái lẻ. "
            "Tìm số cái bánh tối đa có thể mua với không quá N nghìn đồng."
        ),
        "inputDesc": "Một dòng duy nhất gồm 4 số nguyên dương N, P1, P2, P3 cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số cái bánh nhiều nhất mua được.",
        "constraints": "1 <= N, P1, P2, P3 <= 10^5; đảm bảo P1 < 6 * P2 và P2 < 5 * P3.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "127 50 10 3",
                "explanation": (
                    "Với 127 nghìn đồng, Nam mua trước 2 hộp lớn hết 100 nghìn đồng được 60 cái bánh và còn dư 27 nghìn đồng. "
                    "Với 27 nghìn đồng còn lại, Nam mua thêm 2 hộp nhỏ hết 20 nghìn đồng được 10 cái, rồi dùng 6 nghìn đồng trong 7 nghìn cuối mua 2 cái lẻ. "
                    "Tổng cộng Nam mua được 60 + 10 + 2 = 72 cái bánh."
                ),
            },
            {
                "input": "85 60 12 4",
                "explanation": (
                    "Nam mua 1 hộp lớn 60 nghìn đồng được 30 cái bánh, còn thừa 25 nghìn đồng. "
                    "Số tiền dư đủ mua thêm 2 hộp nhỏ hết 24 nghìn đồng được 10 cái và còn lại 1 nghìn đồng không đủ mua bánh lẻ. "
                    "Tổng số bánh tối đa là 30 + 10 = 40 cái."
                ),
            },
        ],
        "solution": (
            "# Đọc số tiền N và giá các gói bánh P1, P2, P3\n"
            "n, p1, p2, p3 = map(int, input().split())\n"
            "# Vì mua gói lớn hơn luôn lợi hơn, ưu tiên mua hộp lớn, hộp nhỏ rồi đến lẻ\n"
            "hop_lon = n // p1\n"
            "du1 = n % p1\n"
            "hop_nho = du1 // p2\n"
            "du2 = du1 % p2\n"
            "banh_le = du2 // p3\n"
            "tong_banh = hop_lon * 30 + hop_nho * 5 + banh_le\n"
            "print(tong_banh)"
        ),
        "starterCode": (
            "n, p1, p2, p3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("127 50 10 3", 1),
            ("85 60 12 4", 1),
            ("5 100 20 6", 1),
            ("50 50 10 3", 1),
            ("100000 50 10 3", 2),
            ("100000 100 20 5", 2),
            ("99999 59 10 3", 2),
            ("100000 100000 50000 20000", 2),
            ("77777 120 25 6", 2),
            ("100000 30 6 2", 2),
        ],
    },
    # 44. TU002
    {
        "id": "TU002",
        "title": "Chèo thuyền trên sông Hàn",
        "filename": "THUYEN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Đoàn học sinh tiểu học phường Hòa Khê tổ chức hoạt động trải nghiệm chèo thuyền du ngoạn dọc sông Hàn. "
            "Cả đoàn có N bạn với cân nặng đã đo sẵn là các số nguyên dương. "
            "Mỗi chiếc thuyền chỉ chở được tối đa hai học sinh và tổng cân nặng của những người trên thuyền không được vượt quá tải trọng W. "
            "Biết rằng cân nặng của mỗi bạn đều không lớn hơn W. "
            "Em hãy giúp cô giáo tính xem cả đoàn cần thuê ít nhất bao nhiêu chiếc thuyền để tất cả cùng xuống nước một lượt."
        ),
        "requirement": (
            "Cho số học sinh N, tải trọng tối đa W của mỗi thuyền và danh sách cân nặng của N bạn. "
            "Tìm số lượng thuyền ít nhất cần dùng sao cho mỗi thuyền chở không quá 2 bạn và tổng cân nặng không vượt quá W."
        ),
        "inputDesc": (
            "Dòng 1 ghi hai số nguyên dương N và W cách nhau bởi dấu cách. "
            "Dòng 2 ghi N số nguyên dương là cân nặng của các học sinh, cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số nguyên dương duy nhất là số thuyền ít nhất cần thuê.",
        "constraints": "1 <= N <= 10^5; 1 <= w_i <= W <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 500.",
            "Subtest 2 (60%): 1 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5 60\n30 35 25 40 20",
                "explanation": (
                    "Xếp cân nặng tăng dần ta có 20, 25, 30, 35 và 40 với tải trọng thuyền là 60. "
                    "Ghép bạn nhẹ nhất 20 với bạn nặng nhất 40 thành một thuyền (tổng 60), ghép tiếp 25 với 35 thành thuyền thứ hai (tổng 60), còn bạn 30 đi thuyền thứ ba. "
                    "Số thuyền ít nhất cần dùng là 3."
                ),
            },
            {
                "input": "4 50\n30 35 40 25",
                "explanation": (
                    "Bốn bạn có cân nặng 25, 30, 35 và 40 trong khi mỗi thuyền chịu tối đa 50. "
                    "Ngay cả hai bạn nhẹ nhất là 25 và 30 cộng lại cũng bằng 55 vượt quá 50 nên không thể ghép cặp nào. "
                    "Mỗi bạn phải đi riêng nên cần ít nhất 4 thuyền."
                ),
            },
        ],
        "solution": (
            "# Đọc N, tải trọng W và sắp xếp cân nặng tăng dần\n"
            "n, w = map(int, input().split())\n"
            "a = sorted(map(int, input().split()))\n"
            "# Dùng hai con trỏ ghép bạn nhẹ nhất với bạn nặng nhất có thể\n"
            "trai = 0\n"
            "phai = n - 1\n"
            "thuyen = 0\n"
            "while trai <= phai:\n"
            "    if trai < phai and a[trai] + a[phai] <= w:\n"
            "        trai = trai + 1\n"
            "    phai = phai - 1\n"
            "    thuyen = thuyen + 1\n"
            "print(thuyen)"
        ),
        "starterCode": (
            "n, w = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 60\n30 35 25 40 20", 1),
            ("4 50\n30 35 40 25", 1),
            ("1 40\n40", 1),
            ("6 100\n50 50 50 50 50 50", 1),
            ("10 100\n90 80 70 60 50 40 30 20 10 100", 2),
            ("7 1000000\n500000 500001 499999 500000 1000000 1 999999", 2),
            ("200 100\n" + _gen_list_str([(i * 13 + 5) % 100 + 1 for i in range(200)]), 2),
            ("500 1000\n" + _gen_list_str([200 + (i * 37) % 800 for i in range(500)]), 2),
            ("800 500\n" + _gen_list_str([250 for i in range(800)]), 2),
            ("1000 1000000\n" + _gen_list_str([(i * 9973) % 1000000 + 1 for i in range(1000)]), 2),
        ],
    },
    # 45. TU003
    {
        "id": "TU003",
        "title": "Đổi tiền ít tờ nhất",
        "filename": "DOITIEN.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Tại quầy bán vé tham quan cầu tình yêu ven sông Hàn, cô nhân viên thu ngân cần đổi đúng N nghìn đồng tiền lẻ cho du khách để tiện trả tiền gửi xe và mua nước. "
            "Ngăn kéo của quầy chỉ còn ba loại tờ tiền mệnh giá 50 nghìn đồng, 20 nghìn đồng và 10 nghìn đồng với số lượng rất dồi dào. "
            "Biết rằng số tiền N luôn chia hết cho 10. "
            "Để ví tiền của khách gọn nhẹ nhất, cô muốn đổi sao cho tổng số tờ tiền là ít nhất có thể."
        ),
        "requirement": (
            "Cho số tiền N nghìn đồng chia hết cho 10. "
            "Hãy tìm cách đổi thành các tờ 50 nghìn, 20 nghìn và 10 nghìn với tổng số tờ ít nhất và in ba số lượng tương ứng trên một dòng."
        ),
        "inputDesc": "Một dòng duy nhất ghi số nguyên dương N (chia hết cho 10).",
        "outputDesc": "Một dòng gồm 3 số tự nhiên cách nhau bởi dấu cách: số tờ 50 nghìn, số tờ 20 nghìn và số tờ 10 nghìn.",
        "constraints": "10 <= N <= 10^6; N chia hết cho 10.",
        "subtests": [
            "Subtest 1 (40%): 10 <= N <= 1000.",
            "Subtest 2 (60%): 10 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "130",
                "explanation": (
                    "Đổi 130 nghìn đồng, ta lấy tối đa 2 tờ 50 nghìn được 100 nghìn, còn dư 30 nghìn đồng. "
                    "Phần 30 nghìn đổi thành 1 tờ 20 nghìn và 1 tờ 10 nghìn để tổng số tờ là ít nhất. "
                    "Ba số lượng tờ tiền lần lượt là 2, 1 và 1."
                ),
            },
            {
                "input": "90",
                "explanation": (
                    "Với 90 nghìn đồng, dùng 1 tờ 50 nghìn còn lại 40 nghìn đồng. "
                    "Số tiền 40 nghìn vừa khéo đổi bằng 2 tờ 20 nghìn và không cần tờ 10 nghìn nào. "
                    "Ba số cần in là 1, 2 và 0."
                ),
            },
        ],
        "solution": (
            "# Đọc số tiền N nghìn đồng\n"
            "n = int(input())\n"
            "to50 = n // 50\n"
            "con_lai = n % 50\n"
            "to20 = con_lai // 20\n"
            "to10 = (con_lai % 20) // 10\n"
            "print(to50, to20, to10)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("130", 1),
            ("90", 1),
            ("10", 1),
            ("40", 1),
            ("50", 2),
            ("80", 2),
            ("1000", 2),
            ("12340", 2),
            ("999990", 2),
            ("1000000", 2),
        ],
    },
    # 46. TU004
    {
        "id": "TU004",
        "title": "Cân bằng ba chồng sách",
        "filename": "CHONGSACH.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong tủ sách góc học tập của lớp 5C Trường Tiểu học Huỳnh Ngọc Huệ có ba chồng sách truyện cao thấp không đều, chứa lần lượt A, B và C quyển sách. "
            "Bé Khánh Linh muốn xếp lại cho thật ngay ngắn để độ cao giữa hai chồng bất kỳ chênh nhau không quá 1 quyển sách. "
            "Mỗi bước di chuyển, Linh chỉ bê đúng 1 quyển sách từ một chồng bất kỳ đặt sang một chồng khác. "
            "Khi số sách của kho thư viện lên tới rất lớn, em hãy tính số bước chuyển ít nhất cần thực hiện."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B, C là số sách của ba chồng. "
            "Tìm số bước chuyển ít nhất (mỗi bước chuyển 1 quyển từ chồng này sang chồng khác) để số sách giữa ba chồng lệch nhau tối đa 1 quyển."
        ),
        "inputDesc": "Một dòng duy nhất chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "Một số tự nhiên duy nhất là số bước chuyển sách ít nhất.",
        "constraints": "1 <= A, B, C <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 1000.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^12.",
        ],
        "examples": [
            {
                "input": "1 1 8",
                "explanation": (
                    "Tổng số sách là 10 quyển nên trạng thái cân bằng nhất gồm ba chồng có 3, 3 và 4 quyển. "
                    "Chồng 8 quyển cần chuyển đi 4 quyển: 2 quyển sang chồng thứ nhất và 2 quyển sang chồng thứ hai. "
                    "Số bước chuyển ít nhất là 4."
                ),
            },
            {
                "input": "2 4 5",
                "explanation": (
                    "Tổng cộng có 11 quyển sách, khi cân bằng ba chồng sẽ có 3, 4 và 4 quyển. "
                    "Ta chỉ cần lấy đúng 1 quyển từ chồng 5 đặt sang chồng 2 để thu được ba chồng 3, 4, 4. "
                    "Vì vậy chỉ mất 1 bước."
                ),
            },
        ],
        "solution": (
            "# Đọc số sách của ba chồng và sắp xếp tăng dần\n"
            "a, b, c = map(int, input().split())\n"
            "ds = sorted([a, b, c])\n"
            "tong = a + b + c\n"
            "q = tong // 3\n"
            "r = tong % 3\n"
            "# Xác định mục tiêu tăng dần cho ba chồng (r chồng q+1, phần còn lại q)\n"
            "if r == 0:\n"
            "    m0, m1, m2 = q, q, q\n"
            "elif r == 1:\n"
            "    m0, m1, m2 = q, q, q + 1\n"
            "else:\n"
            "    m0, m1, m2 = q, q + 1, q + 1\n"
            "# Mỗi bước giảm 1 ở chồng dư và tăng 1 ở chồng thiếu nên chia đôi tổng độ lệch\n"
            "buoc = (abs(ds[0] - m0) + abs(ds[1] - m1) + abs(ds[2] - m2)) // 2\n"
            "print(buoc)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("1 1 8", 1),
            ("2 4 5", 1),
            ("5 5 5", 1),
            ("4 3 4", 1),
            ("1 5 6", 2),
            ("100 200 300", 2),
            ("1 1 1000000000000", 2),
            ("1000000000000 1000000000000 1", 2),
            ("123456789012 987654321098 555555555555", 2),
            ("999999999998 999999999999 1000000000000", 2),
        ],
    },
    # 47. TT001
    {
        "id": "TT001",
        "title": "Tiền nước sinh hoạt",
        "filename": "TIENNUOC.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tháng, gia đình bé Gia Bảo ở phường Thanh Khê nhận thông báo chỉ số nước sạch đã tiêu thụ là S mét khối. "
            "Công ty cấp nước Đà Nẵng tính tiền theo ba bậc thang lũy tiến để khuyến khích mọi nhà tiết kiệm: 50 mét khối đầu tiên tính đơn giá G1 đồng mỗi mét khối, 50 mét khối tiếp theo tính giá G2 đồng mỗi mét khối, và toàn bộ phần vượt quá 100 mét khối tính giá G3 đồng mỗi mét khối. "
            "Em hãy viết chương trình giúp Gia Bảo tính đúng tổng số tiền nước cả tháng."
        ),
        "requirement": (
            "Cho lượng nước tiêu thụ S và ba mức giá G1, G2, G3 theo bậc thang 50, 50 và phần trên 100. "
            "Hãy tính tổng số tiền nước phải trả tính bằng đồng."
        ),
        "inputDesc": (
            "Dòng 1 ghi số tự nhiên S là lượng nước tiêu thụ. "
            "Dòng 2 ghi ba số nguyên dương G1, G2, G3 cách nhau bởi dấu cách."
        ),
        "outputDesc": "Một số tự nhiên duy nhất là tổng số tiền nước phải thanh toán.",
        "constraints": "0 <= S <= 10^5; 1 <= G1 <= G2 <= G3 <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 0 <= S <= 100.",
            "Subtest 2 (60%): 0 <= S <= 10^5.",
        ],
        "examples": [
            {
                "input": "70\n6000 8000 10000",
                "explanation": (
                    "Lượng nước 70 mét khối gồm 50 mét khối ở bậc 1 tính giá 6000 đồng được 300000 đồng và 20 mét khối ở bậc 2 tính giá 8000 đồng được 160000 đồng. "
                    "Không có phần nào vượt quá 100 mét khối nên không dùng giá bậc 3. "
                    "Tổng số tiền phải trả là 300000 + 160000 = 460000 đồng."
                ),
            },
            {
                "input": "120\n5000 7000 9000",
                "explanation": (
                    "Với 120 mét khối, 50 mét khối đầu hết 250000 đồng, 50 mét khối tiếp theo hết 350000 đồng và 20 mét khối vượt mức 100 hết 180000 đồng. "
                    "Cộng ba phần lại ta thu được 250000 + 350000 + 180000 = 780000 đồng. "
                    "Tổng hóa đơn là 780000."
                ),
            },
        ],
        "solution": (
            "# Đọc lượng nước S và ba mức đơn giá bậc thang\n"
            "s = int(input())\n"
            "g1, g2, g3 = map(int, input().split())\n"
            "if s <= 50:\n"
            "    tien = s * g1\n"
            "elif s <= 100:\n"
            "    tien = 50 * g1 + (s - 50) * g2\n"
            "else:\n"
            "    tien = 50 * g1 + 50 * g2 + (s - 100) * g3\n"
            "print(tien)"
        ),
        "starterCode": (
            "s = int(input())\n"
            "g1, g2, g3 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("70\n6000 8000 10000", 1),
            ("120\n5000 7000 9000", 1),
            ("0\n6000 8000 10000", 1),
            ("50\n4000 6000 8000", 1),
            ("100\n5000 7000 9000", 2),
            ("101\n5000 7000 9000", 2),
            ("25\n10000 15000 20000", 2),
            ("1000\n6000 9000 12000", 2),
            ("100000\n100000 100000 100000", 2),
            ("99999\n5500 7500 11500", 2),
        ],
    },
    # 48. TT002
    {
        "id": "TT002",
        "title": "Khuyến mãi mua vở",
        "filename": "MUAVO.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Đầu năm học mới, một nhà sách gần cầu Trần Thị Lý mở chương trình khuyến mãi mua K quyển vở ô li thì được tặng miễn phí thêm 1 quyển cùng loại. "
            "Lớp 4B cần mang về lớp đúng N quyển vở để phát đủ cho tất cả các bạn. "
            "Cứ mỗi bộ K + 1 quyển mang về, lớp chỉ cần trả tiền cho K quyển và nhận 1 quyển tặng kèm; phần vở lẻ còn lại ít hơn K + 1 quyển phải trả tiền toàn bộ. "
            "Em hãy tính số quyển vở phải trả tiền ít nhất và số quyển được tặng kèm."
        ),
        "requirement": (
            "Cho tổng số quyển vở N cần mang về và số K của chương trình mua K tặng 1. "
            "In trên một dòng hai số: số quyển vở phải trả tiền ít nhất và số quyển vở được tặng kèm."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "Một dòng gồm 2 số tự nhiên cách nhau bởi dấu cách: số vở phải trả tiền và số vở được tặng.",
        "constraints": "1 <= N, K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N, K <= 100.",
            "Subtest 2 (60%): 1 <= N, K <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 3",
                "explanation": (
                    "Với chương trình mua 3 tặng 1, mỗi nhóm 4 quyển mang về gồm 3 quyển trả tiền và 1 quyển tặng. "
                    "Trong 10 quyển có 2 nhóm tròn (tặng 2 quyển) và dư 2 quyển lẻ phải trả tiền cả hai. "
                    "Vậy lớp trả tiền 8 quyển và được tặng 2 quyển."
                ),
            },
            {
                "input": "17 4",
                "explanation": (
                    "Mỗi bộ khuyến mãi mua 4 tặng 1 gồm 5 quyển vở. "
                    "Chia 17 cho 5 được 3 bộ trọn vẹn nên nhận được 3 quyển tặng, còn lại 17 - 3 = 14 quyển phải thanh toán. "
                    "Hai số tương ứng là 14 và 3."
                ),
            },
        ],
        "solution": (
            "# Đọc số vở cần lấy N và mức khuyến mãi K\n"
            "n, k = map(int, input().split())\n"
            "# Mỗi bộ (K + 1) quyển mang về có đúng 1 quyển được tặng\n"
            "duoc_tang = n // (k + 1)\n"
            "phai_tra = n - duoc_tang\n"
            "print(phai_tra, duoc_tang)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 3", 1),
            ("17 4", 1),
            ("3 3", 1),
            ("4 3", 1),
            ("1 1", 2),
            ("100 1", 2),
            ("999999 2", 2),
            ("1000000 999999", 2),
            ("1000000 1000000", 2),
            ("1000000 7", 2),
        ],
    },
    # 49. TT003
    {
        "id": "TT003",
        "title": "Đổi vỏ hộp sữa",
        "filename": "DOISUA.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Căng tin Trường Tiểu học Huỳnh Ngọc Huệ phối hợp cùng hãng sữa phát động phong trào thu gom vỏ hộp giấy để bảo vệ môi trường xanh sạch đẹp cho thành phố Đà Nẵng. "
            "Ban đầu nhóm của bé Thùy Trang mua N hộp sữa tươi để uống. "
            "Theo thể lệ đổi thưởng, cứ gom đủ K vỏ hộp rỗng thì nhóm lại đổi được 1 hộp sữa mới nguyên, và sau khi uống xong hộp sữa mới này lại có thêm 1 vỏ hộp để tiếp tục gom cho những lần đổi sau. "
            "Hãy tính tổng số hộp sữa nhiều nhất mà nhóm uống được."
        ),
        "requirement": (
            "Cho số hộp sữa mua ban đầu N và số vỏ hộp K cần để đổi 1 hộp sữa mới. "
            "Tính tổng số hộp sữa tối đa có thể uống được sau khi đổi vỏ nhiều lần cho đến khi không đủ vỏ để đổi nữa."
        ),
        "inputDesc": "Một dòng duy nhất ghi hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là tổng số hộp sữa tối đa uống được.",
        "constraints": "1 <= N <= 10^6; 2 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 1000.",
            "Subtest 2 (60%): 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 3",
                "explanation": (
                    "Nhóm uống 10 hộp ban đầu và có 10 vỏ, mang 9 vỏ đổi được 3 hộp mới còn dư 1 vỏ. "
                    "Uống xong 3 hộp mới, tổng vỏ hiện có là 1 + 3 = 4 vỏ, tiếp tục đổi được thêm 1 hộp nữa và còn 2 vỏ không đủ đổi. "
                    "Tổng số hộp sữa đã uống là 10 + 3 + 1 = 14."
                ),
            },
            {
                "input": "15 4",
                "explanation": (
                    "Sau khi uống 15 hộp đầu, 15 vỏ đổi được 3 hộp mới và thừa 3 vỏ. "
                    "Uống tiếp 3 hộp mới nâng số vỏ lên 6, đổi được thêm 1 hộp nữa rồi còn 3 vỏ nên dừng lại. "
                    "Cả nhóm uống được tổng cộng 15 + 3 + 1 = 19 hộp sữa."
                ),
            },
        ],
        "solution": (
            "# Đọc số hộp mua ban đầu N và số vỏ K cần để đổi 1 hộp mới\n"
            "n, k = map(int, input().split())\n"
            "tong_sua = n\n"
            "vo_hop = n\n"
            "# Lặp đổi vỏ chừng nào số vỏ vẫn còn đủ K\n"
            "while vo_hop >= k:\n"
            "    doi_duoc = vo_hop // k\n"
            "    tong_sua = tong_sua + doi_duoc\n"
            "    vo_hop = (vo_hop % k) + doi_duoc\n"
            "print(tong_sua)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("10 3", 1),
            ("15 4", 1),
            ("5 10", 1),
            ("2 2", 1),
            ("1 2", 2),
            ("1000 2", 2),
            ("1000000 2", 2),
            ("1000000 3", 2),
            ("1000000 1000000", 2),
            ("999999 7", 2),
        ],
    },
    # 50. TT004
    {
        "id": "TT004",
        "title": "Đóng thùng hàng cứu trợ",
        "filename": "DONGTHUNG.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong đợt quyên góp ủng hộ các bạn học sinh vùng cao sau bão, đội tình nguyện tại Đà Nẵng cần đóng gói toàn bộ hàng hóa vào các thùng các-tông giống hệt nhau, mỗi thùng chứa tối đa C ki-lô-gam. "
            "Kho hàng hiện có A kiện lớn nặng đúng 2 ki-lô-gam mỗi kiện và B kiện nhỏ nặng đúng 1 ki-lô-gam mỗi kiện. "
            "Các kiện hàng không thể tách nhỏ ra khi xếp vào thùng. "
            "Để tiết kiệm chi phí vận chuyển qua đèo Hải Vân, em hãy tính số thùng các-tông ít nhất cần dùng để xếp hết tất cả kiện hàng."
        ),
        "requirement": (
            "Cho số kiện 2 ki-lô-gam là A, số kiện 1 ki-lô-gam là B và sức chứa mỗi thùng là C ki-lô-gam. "
            "Hãy tìm số thùng ít nhất để đóng gói hết toàn bộ A + B kiện hàng."
        ),
        "inputDesc": "Một dòng duy nhất gồm 3 số tự nhiên A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "Một số nguyên dương duy nhất là số thùng ít nhất cần dùng.",
        "constraints": "0 <= A, B <= 10^12; A + B >= 1; 2 <= C <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 0 <= A, B <= 1000 và 2 <= C <= 1000.",
            "Subtest 2 (60%): 0 <= A, B <= 10^12 và 2 <= C <= 10^12.",
        ],
        "examples": [
            {
                "input": "5 4 3",
                "explanation": (
                    "Mỗi thùng 3 ki-lô-gam chỉ xếp được tối đa 1 kiện 2 ki-lô-gam nên 5 kiện 2 ki-lô-gam cần ít nhất 5 thùng. "
                    "Mỗi thùng đó còn trống đúng 1 ki-lô-gam, tổng cộng còn 5 ki-lô-gam chỗ trống đủ để đặt hết 4 kiện 1 ki-lô-gam. "
                    "Vì thế chỉ cần dùng ít nhất 5 thùng."
                ),
            },
            {
                "input": "4 7 5",
                "explanation": (
                    "Mỗi thùng 5 ki-lô-gam chứa tối đa 2 kiện 2 ki-lô-gam, nên 4 kiện 2 ki-lô-gam cần 2 thùng và dư ra 2 ki-lô-gam chỗ trống cho 2 kiện 1 ki-lô-gam. "
                    "Vẫn còn 5 kiện 1 ki-lô-gam chưa xếp, vừa đủ đặt gọn vào thêm 1 thùng nữa. "
                    "Tổng số thùng ít nhất là 2 + 1 = 3."
                ),
            },
        ],
        "solution": (
            "# Đọc số kiện 2kg (A), số kiện 1kg (B) và sức chứa thùng (C)\n"
            "a, b, c = map(int, input().split())\n"
            "# Số kiện 2kg tối đa trong mỗi thùng\n"
            "suc_2 = c // 2\n"
            "# Số thùng tối thiểu để chứa hết A kiện 2kg\n"
            "thung_2 = (a + suc_2 - 1) // suc_2\n"
            "# Khoảng trống (tính theo kg) còn thừa trong các thùng này để nhét kiện 1kg\n"
            "cho_trong = thung_2 * c - 2 * a\n"
            "if b <= cho_trong:\n"
            "    kq = thung_2\n"
            "else:\n"
            "    con_lai = b - cho_trong\n"
            "    kq = thung_2 + (con_lai + c - 1) // c\n"
            "print(kq)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới\n"
        ),
        "tests": [
            ("5 4 3", 1),
            ("4 7 5", 1),
            ("0 7 3", 1),
            ("6 0 4", 1),
            ("5 0 3", 2),
            ("5 6 3", 2),
            ("1000000000000 0 3", 2),
            ("1000000000000 1000000000000 3", 2),
            ("1000000000000 1000000000000 1000000000000", 2),
            ("987654321012 123456789098 99999999999", 2),
        ],
    },
]
