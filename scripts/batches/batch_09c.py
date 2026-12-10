# -*- coding: utf-8 -*-
"""
Đợt 9c: 28 bài gốc tiếp theo của ngân hàng Tin học trẻ Bảng A (Python)
Bổ sung đủ 7 bài mới cho mỗi dạng trong 4 dạng cuối:
- luoi-hinh (LH046..LH052)
- mo-phong  (MP046..MP052)
- thuc-te   (TT046..TT052)
- toi-uu    (TU046..TU052)
"""

PROBLEMS = [
    # ==================== NHÓM LUOI-HINH (7 BÀI) ====================

    # 1. LH046
    {
        "id": "LH046",
        "title": "Kiểm tra khung gỗ tam giác vuông",
        "filename": "TAMGIACVUONG.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "yes_no",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật, câu lạc bộ Khoa học vui Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Hải Châu tổ chức buổi lắp ghép giá sách mini bằng các thanh "
            "gỗ thông tái chế. Bạn Minh Khang nhặt ra ba thanh gỗ thẳng có độ "
            "dài nguyên dương lần lượt là A, B và C mi-li-mét để đóng làm ke "
            "chống góc bàn. Theo thiết kế kỹ thuật, chiếc ke chỉ đứng vững khi "
            "ba thanh ghép vừa khít thành một tam giác vuông chuẩn. Minh Khang "
            "muốn kiểm tra nhanh bộ ba thanh gỗ này có đạt yêu cầu hay không "
            "trước khi đóng đinh cố định."
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và C biểu thị độ dài ba đoạn thẳng. "
            "Hãy kiểm tra xem ba đoạn thẳng đó có thể ghép thành một tam giác "
            "vuông hay không; in YES nếu có, ngược lại in NO."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu ba độ dài lập thành tam giác vuông, ngược lại in NO.",
        "constraints": "1 <= A, B, C <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= A, B, C <= 10^5.",
        ],
        "examples": [
            {
                "input": "3 4 5",
                "explanation": (
                    "Sắp xếp ba cạnh tăng dần ta được 3, 4 và 5. "
                    "Kiểm tra định lý Py-ta-go thấy 3^2 + 4^2 = 9 + 16 = 25, đúng bằng 5^2. "
                    "Do đó ba thanh gỗ ghép thành tam giác vuông nên in YES."
                ),
            },
            {
                "input": "5 6 8",
                "explanation": (
                    "Ba độ dài theo thứ tự tăng dần là 5, 6 và 8. "
                    "Tổng bình phương hai cạnh ngắn bằng 25 + 36 = 61, khác bình phương cạnh dài nhất là 64. "
                    "Ba thanh gỗ không tạo thành góc vuông nên đáp án là NO."
                ),
            },
        ],
        "steps": [
            "Đọc ba độ dài A, B, C và đưa vào một danh sách rồi sắp xếp theo thứ tự tăng dần thành x <= y <= z.",
            "Tính tổng bình phương hai cạnh nhỏ hơn là x * x + y * y và bình phương cạnh lớn nhất là z * z.",
            "Nếu hai giá trị bằng nhau (vì ba cạnh đều dương nên chắc chắn thỏa bất đẳng thức tam giác) thì in YES, ngược lại in NO.",
        ],
        "solution": (
            "# Sắp xếp 3 cạnh tăng dần rồi kiểm tra hệ thức Py-ta-go\n"
            "a, b, c = map(int, input().split())\n"
            "canh = [a, b, c]\n"
            "canh.sort()\n"
            "if canh[0] * canh[0] + canh[1] * canh[1] == canh[2] * canh[2]:\n"
            "    print('YES')\n"
            "else:\n"
            "    print('NO')"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 4 5", 1),
            ("5 6 8", 1),
            ("13 5 12", 1),
            ("20 20 20", 1),
            ("65 72 97", 2),
            ("30000 40000 50000", 2),
            ("48000 55000 73000", 2),
            ("99999 99998 100000", 2),
            ("1155 1540 1925", 2),
            ("60000 80000 100000", 2),
        ],
    },

    # 2. LH047
    {
        "id": "LH047",
        "title": "Đường chéo và tổng góc đa giác lồi",
        "filename": "DAGIACLOI.PY",
        "difficulty": "easy",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ câu lạc bộ Toán tư duy ở Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Thanh Khê, cô giáo mang đến bộ thước mô hình nhiều đa "
            "giác lồi làm bằng mica trong suốt. Bạn Bảo Trâm rất hứng thú khi "
            "thử căng dây chỉ nối các đỉnh không kề nhau trên mỗi tấm mica để "
            "tạo hoa văn sao cánh đối xứng. Khi số cạnh N tăng lên rất lớn "
            "trong bài tập mở rộng, việc đếm thủ công từng sợi dây và đo từng "
            "góc trở nên bất khả thi. Hãy tính giúp Bảo Trâm số đường chéo "
            "cùng tổng các góc trong của đa giác lồi N cạnh."
        ),
        "requirement": (
            "Cho số nguyên dương N là số cạnh của một đa giác lồi. "
            "Hãy tính số đường chéo và tổng số đo các góc trong (tính theo độ) "
            "của đa giác đó."
        ),
        "inputDesc": "Gồm một dòng chứa duy nhất số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách: số đường chéo và tổng các góc trong (độ).",
        "constraints": "3 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100.",
            "Subtest 2 (60%): 3 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "4",
                "explanation": (
                    "Một tứ giác lồi có 4 đỉnh nên số đường chéo bằng 4 * (4 - 3) // 2 = 2. "
                    "Tổng các góc trong của tứ giác bằng (4 - 2) * 180 = 360 độ. "
                    "Hai giá trị thu được lần lượt là 2 và 360."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Với lục giác lồi 6 cạnh, từ mỗi đỉnh kẻ được 3 đường chéo nên tổng số đường chéo là 6 * 3 // 2 = 9. "
                    "Tổng số đo các góc trong được tính bằng (6 - 2) * 180 = 720 độ. "
                    "Cặp số cần tìm là 9 và 720."
                ),
            },
        ],
        "steps": [
            "Đọc số cạnh N của đa giác lồi.",
            "Tính số đường chéo bằng công thức N * (N - 3) // 2 vì mỗi đỉnh nối được với N - 3 đỉnh không kề và mỗi đường chéo được đếm hai lần.",
            "Tính tổng các góc trong theo công thức (N - 2) * 180 rồi in cả hai kết quả trên cùng một dòng.",
        ],
        "solution": (
            "# Áp dụng công thức số đường chéo và tổng góc trong của đa giác lồi N cạnh\n"
            "n = int(input())\n"
            "so_cheo = n * (n - 3) // 2\n"
            "tong_goc = (n - 2) * 180\n"
            "print(so_cheo, tong_goc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3", 1),
            ("4", 1),
            ("6", 1),
            ("100", 1),
            ("101", 2),
            ("360", 2),
            ("1000", 2),
            ("12345", 2),
            ("50000", 2),
            ("100000", 2),
        ],
    },

    # 3. LH048
    {
        "id": "LH048",
        "title": "Tổng phần tử tam giác trên bảng vuông",
        "filename": "TAMGIACTREN.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để chuẩn bị cho hội chợ sách mùa hè gần cầu Rồng, đội sao đỏ "
            "Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê kẻ một bảng ô vuông "
            "kích thước N hàng và N cột trên sân gạch lát hoa. Trong mỗi ô "
            "vuông, các bạn đặt một số lượng nhãn vở nguyên dương để chia quà "
            "cho từng lớp. Ban tổ chức quyết định thu gom toàn bộ nhãn vở nằm "
            "ở nửa tam giác phía trên bảng, tính luôn cả đường chéo chính từ "
            "góc trên trái xuống góc dưới phải. Bạn Gia Bảo cần biết tổng số "
            "nhãn vở được gom lại."
        ),
        "requirement": (
            "Cho bảng vuông kích thước N x N gồm các số tự nhiên a_ij "
            "(hàng i và cột j đánh số từ 1 đến N). Hãy tính tổng tất cả các "
            "phần tử thỏa mãn i <= j."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "N dòng tiếp theo, mỗi dòng gồm N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng các phần tử thuộc tam giác trên kể cả đường chéo chính.",
        "constraints": "1 <= N <= 200; 1 <= a_ij <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 1 <= N <= 200; 1 <= a_ij <= 10^4.",
        ],
        "examples": [
            {
                "input": "2\n1 2\n3 4",
                "explanation": (
                    "Ở hàng 1 ta lấy cả hai ô từ cột 1 đến cột 2 là 1 và 2. "
                    "Ở hàng 2 ta chỉ lấy từ cột 2 trở đi là ô mang giá trị 4. "
                    "Cộng lại thu được 1 + 2 + 4 = 7."
                ),
            },
            {
                "input": "3\n2 1 3\n4 5 2\n6 7 8",
                "explanation": (
                    "Hàng 1 đóng góp 2 + 1 + 3 = 6, hàng 2 lấy từ cột 2 nên đóng góp 5 + 2 = 7. "
                    "Hàng 3 chỉ lấy phần tử trên đường chéo chính là 8. "
                    "Tổng toàn bộ vùng tam giác trên là 6 + 7 + 8 = 21."
                ),
            },
        ],
        "steps": [
            "Đọc kích thước N và khởi tạo biến tong bằng 0.",
            "Duyệt chỉ số hàng i từ 0 đến N - 1, đọc danh sách N số của hàng thứ i.",
            "Ở hàng i, duyệt chỉ số cột j từ i đến N - 1 và cộng dồn giá trị phần tử hang[j] vào tong.",
            "Sau khi duyệt đủ N hàng, in ra giá trị tong.",
        ],
        "solution": (
            "# Đọc từng hàng và cộng dồn các phần tử từ cột j >= i\n"
            "n = int(input())\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    hang = list(map(int, input().split()))\n"
            "    for j in range(i, n):\n"
            "        tong += hang[j]\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "bang = []\n"
            "for _ in range(n):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1\n42", 1),
            ("2\n1 2\n3 4", 1),
            ("3\n2 1 3\n4 5 2\n6 7 8", 1),
            (
                "5\n"
                + "\n".join(
                    " ".join(str((i * 7 + j * 3) % 50 + 1) for j in range(5))
                    for i in range(5)
                ),
                1,
            ),
            (
                "12\n"
                + "\n".join(
                    " ".join(str((i * 13 + j * 11) % 500 + 1) for j in range(12))
                    for i in range(12)
                ),
                2,
            ),
            (
                "20\n"
                + "\n".join(
                    " ".join(str((i * 29 + j * 17) % 1000 + 1) for j in range(20))
                    for i in range(20)
                ),
                2,
            ),
            (
                "30\n"
                + "\n".join(
                    " ".join(str((i * 31 + j * 19) % 4000 + 1) for j in range(30))
                    for i in range(30)
                ),
                2,
            ),
            (
                "40\n"
                + "\n".join(
                    " ".join(str((i * 43 + j * 23) % 9000 + 1) for j in range(40))
                    for i in range(40)
                ),
                2,
            ),
            (
                "50\n"
                + "\n".join(
                    " ".join(str(10000) for j in range(50))
                    for i in range(50)
                ),
                2,
            ),
            (
                "60\n"
                + "\n".join(
                    " ".join(str((i * 97 + j * 53) % 10000 + 1) for j in range(60))
                    for i in range(60)
                ),
                2,
            ),
        ],
    },

    # 4. LH049
    {
        "id": "LH049",
        "title": "Chuyển vị bảng điểm thi đua",
        "filename": "CHUYENVIMT.PY",
        "difficulty": "medium",
        "category": "luoi-hinh",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Cuối tháng, lớp 5A Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê "
            "tổng hợp bảng điểm thi đua gồm M hàng tương ứng M tổ và N cột "
            "tương ứng N tiêu chí đánh giá. Tuy nhiên, khi dán lên bảng tin dọc "
            "ở hành lang lớp học, bảng ngang lại quá rộng nên không vừa khung "
            "kính. Cô chủ nhiệm gợi ý bạn Thảo Nhi xoay chuyển bảng bằng cách "
            "đổi toàn bộ hàng thành cột và cột thành hàng để trình bày gọn gàng "
            "hơn. Hãy lập bảng điểm mới sau khi chuyển vị."
        ),
        "requirement": (
            "Cho bảng chữ nhật gồm M hàng và N cột chứa các số nguyên dương. "
            "Hãy tạo và in ra bảng chuyển vị có kích thước N hàng và M cột, "
            "trong đó phần tử ở hàng j cột i của bảng mới chính là phần tử "
            "hàng i cột j của bảng ban đầu."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương M và N. "
            "M dòng tiếp theo, mỗi dòng gồm N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "Gồm N dòng, mỗi dòng in M số nguyên cách nhau bởi dấu cách là bảng chuyển vị.",
        "constraints": "2 <= M, N <= 50; 1 <= a_ij <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= M, N <= 5; 1 <= a_ij <= 100.",
            "Subtest 2 (60%): 2 <= M, N <= 50; 1 <= a_ij <= 10^5.",
        ],
        "examples": [
            {
                "input": "2 3\n1 2 3\n4 5 6",
                "explanation": (
                    "Cột 1 của bảng ban đầu gồm 1 và 4 trở thành hàng 1 của bảng mới. "
                    "Tương tự, cột 2 gồm 2 và 5 trở thành hàng 2, còn cột 3 gồm 3 và 6 trở thành hàng 3. "
                    "Bảng sau chuyển vị có 3 hàng và 2 cột."
                ),
            },
            {
                "input": "3 2\n10 20\n30 40\n50 60",
                "explanation": (
                    "Bảng ban đầu có 3 hàng và 2 cột nên bảng chuyển vị sẽ có 2 hàng và 3 cột. "
                    "Hàng 1 mới gom các số ở cột 1 là 10, 30, 50 và hàng 2 mới gom các số ở cột 2 là 20, 40, 60."
                ),
            },
        ],
        "steps": [
            "Đọc hai kích thước M, N và lưu toàn bộ M dòng dữ liệu vào danh sách hai chiều bang.",
            "Duyệt chỉ số cột j từ 0 đến N - 1 để tạo từng hàng của bảng chuyển vị.",
            "Với mỗi j, duyệt chỉ số hàng i từ 0 đến M - 1, thu thập các giá trị bang[i][j] thành một dòng mới rồi in ra.",
        ],
        "solution": (
            "# Lưu bảng M x N rồi duyệt theo từng cột để in thành các hàng mới\n"
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(input().split())\n"
            "for j in range(n):\n"
            "    dong_moi = []\n"
            "    for i in range(m):\n"
            "        dong_moi.append(bang[i][j])\n"
            "    print(' '.join(dong_moi))"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "bang = []\n"
            "for _ in range(m):\n"
            "    bang.append(list(map(int, input().split())))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3\n1 2 3\n4 5 6", 1),
            ("3 2\n10 20\n30 40\n50 60", 1),
            ("2 2\n7 8\n9 10", 1),
            (
                "4 5\n"
                + "\n".join(
                    " ".join(str((i * 5 + j + 1) * 2) for j in range(5))
                    for i in range(4)
                ),
                1,
            ),
            (
                "6 8\n"
                + "\n".join(
                    " ".join(str((i * 19 + j * 7) % 1000 + 1) for j in range(8))
                    for i in range(6)
                ),
                2,
            ),
            (
                "10 7\n"
                + "\n".join(
                    " ".join(str((i * 31 + j * 13) % 5000 + 1) for j in range(7))
                    for i in range(10)
                ),
                2,
            ),
            (
                "15 15\n"
                + "\n".join(
                    " ".join(str((i * 41 + j * 29) % 20000 + 1) for j in range(15))
                    for i in range(15)
                ),
                2,
            ),
            (
                "20 25\n"
                + "\n".join(
                    " ".join(str((i * 53 + j * 37) % 50000 + 1) for j in range(25))
                    for i in range(20)
                ),
                2,
            ),
            (
                "30 20\n"
                + "\n".join(
                    " ".join(str((i * 67 + j * 43) % 99999 + 1) for j in range(20))
                    for i in range(30)
                ),
                2,
            ),
            (
                "40 40\n"
                + "\n".join(
                    " ".join(str((i * 79 + j * 61) % 100000 + 1) for j in range(40))
                    for i in range(40)
                ),
                2,
            ),
        ],
    },

    # 5. LH050
    {
        "id": "LH050",
        "title": "Đếm khối lập phương trong và ngoài khối hộp",
        "filename": "KHOIHOPGO.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Xưởng mộc thủ công của bác Tư ở phường Cẩm Lệ nhận gia công một "
            "khối hộp gỗ đặc kích thước A x B x C xăng-ti-mét rồi sơn màu đỏ "
            "lên toàn bộ sáu mặt ngoài. Sau khi lớp sơn khô hẳn, thợ mộc cưa "
            "khối hộp lớn thành các viên lập phương nhỏ cạnh 1 xăng-ti-mét để "
            "làm bộ đồ chơi xếp hình cho học sinh tiểu học. Cháu gái của bác "
            "là bé Ngọc Hân tò mò muốn biết có bao nhiêu viên gỗ nằm hoàn toàn "
            "bên trong không dính sơn và bao nhiêu viên nằm ở lớp vỏ mặt ngoài."
        ),
        "requirement": (
            "Cho ba kích thước nguyên dương A, B, C của một khối hộp chữ nhật "
            "được cắt thành A * B * C hình lập phương đơn vị 1 x 1 x 1. "
            "Hãy tính số khối lập phương đơn vị nằm hoàn toàn bên trong và số "
            "khối lập phương đơn vị nằm trên bề mặt ngoài của khối hộp."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách: số khối bên trong và số khối ở mặt ngoài.",
        "constraints": "2 <= A, B, C <= 10^7.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B, C <= 100.",
            "Subtest 2 (60%): 2 <= A, B, C <= 10^7.",
        ],
        "examples": [
            {
                "input": "3 4 5",
                "explanation": (
                    "Tổng số khối nhỏ là 3 * 4 * 5 = 60. "
                    "Bỏ đi lớp vỏ dày 1 ở cả hai đầu mỗi chiều thì phần lõi bên trong có kích thước 1 x 2 x 3, gồm 6 khối. "
                    "Phần mặt ngoài gồm 60 - 6 = 54 khối."
                ),
            },
            {
                "input": "4 4 4",
                "explanation": (
                    "Khối lập phương lớn chứa tất cả 4 * 4 * 4 = 64 viên nhỏ. "
                    "Lõi bên trong là khối 2 x 2 x 2 gồm 8 viên không dính sơn. "
                    "Số viên nằm ở lớp vỏ ngoài bằng 64 - 8 = 56."
                ),
            },
        ],
        "steps": [
            "Đọc ba kích thước A, B, C của khối hộp gỗ.",
            "Tính tổng số khối lập phương đơn vị bằng A * B * C.",
            "Tính số khối nằm hoàn toàn bên trong bằng (A - 2) * (B - 2) * (C - 2) (vì A, B, C >= 2 nên không âm).",
            "Lấy tổng số khối trừ đi số khối bên trong để ra số khối trên mặt ngoài rồi in cả hai số.",
        ],
        "solution": (
            "# Tính thể tích phần lõi (A-2)*(B-2)*(C-2) và phần vỏ mặt ngoài\n"
            "a, b, c = map(int, input().split())\n"
            "tong = a * b * c\n"
            "ben_trong = (a - 2) * (b - 2) * (c - 2)\n"
            "mat_ngoai = tong - ben_trong\n"
            "print(ben_trong, mat_ngoai)"
        ),
        "starterCode": (
            "a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 2 2", 1),
            ("2 5 7", 1),
            ("3 4 5", 1),
            ("100 90 80", 1),
            ("1000 1000 1000", 2),
            ("12345 6789 4321", 2),
            ("100000 200000 3", 2),
            ("500000 500000 500000", 2),
            ("9999999 8888888 7777777", 2),
            ("10000000 10000000 10000000", 2),
        ],
    },

    # 6. LH051
    {
        "id": "LH051",
        "title": "Diện tích phần giao ba hình chữ nhật",
        "filename": "GIAO3HCN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Sân Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê vừa lắp "
            "đặt ba tấm lưới che nắng hình chữ nhật ở ba tầng cao khác nhau "
            "có cạnh song song với hai trục tường sân. Vào buổi trưa đứng bóng, "
            "vùng sân nằm dưới đồng thời cả ba tấm lưới là nơi mát mẻ nhất "
            "để các bạn ngồi đọc truyện tranh. Thầy phụ trách đo được tọa độ "
            "góc trái dưới và góc phải trên của từng tấm lưới trên bản vẽ sân "
            "trường. Hãy tính diện tích vùng bóng râm chung của cả ba tấm lưới."
        ),
        "requirement": (
            "Cho ba hình chữ nhật có các cạnh song song với hai trục tọa độ, "
            "mỗi hình được xác định bởi góc trái dưới (x1, y1) và góc phải "
            "trên (x2, y2). Hãy tính diện tích phần giao chung của cả ba hình "
            "chữ nhật (in 0 nếu chúng không có phần diện tích chung)."
        ),
        "inputDesc": (
            "Gồm 3 dòng, mỗi dòng chứa bốn số nguyên x1, y1, x2, y2 cách nhau "
            "bởi dấu cách mô tả một hình chữ nhật."
        ),
        "outputDesc": "In ra một số nguyên là diện tích phần giao chung của cả 3 hình chữ nhật.",
        "constraints": "0 <= x1 < x2 <= 10^9; 0 <= y1 < y2 <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 0 <= x1 < x2 <= 1 000; 0 <= y1 < y2 <= 1 000.",
            "Subtest 2 (60%): 0 <= x1 < x2 <= 10^9; 0 <= y1 < y2 <= 10^9.",
        ],
        "examples": [
            {
                "input": "0 0 10 10\n2 3 8 9\n4 1 12 7",
                "explanation": (
                    "Trên trục hoành, ba đoạn [0, 10], [2, 8] và [4, 12] giao nhau tại [4, 8] có chiều dài 4. "
                    "Trên trục tung, ba đoạn [0, 10], [3, 9] và [1, 7] giao nhau tại [3, 7] có chiều cao 4. "
                    "Diện tích phần giao chung bằng 4 * 4 = 16."
                ),
            },
            {
                "input": "1 2 9 8\n3 1 11 7\n2 4 6 10",
                "explanation": (
                    "Hoành độ chung nằm từ max(1, 3, 2) = 3 đến min(9, 11, 6) = 6 nên chiều rộng bằng 3. "
                    "Tung độ chung nằm từ max(2, 1, 4) = 4 đến min(8, 7, 10) = 7 nên chiều cao bằng 3. "
                    "Nhân hai kích thước lại ta được diện tích giao bằng 9."
                ),
            },
        ],
        "steps": [
            "Đọc tọa độ bốn góc (x1, y1, x2, y2) của cả ba hình chữ nhật.",
            "Tìm biên trái chung trai = max(x1 của 3 hình) và biên phải chung phai = min(x2 của 3 hình).",
            "Tìm biên dưới chung duoi = max(y1 của 3 hình) và biên trên chung tren = min(y2 của 3 hình).",
            "Nếu trai < phai và duoi < tren thì in (phai - trai) * (tren - duoi), ngược lại in 0.",
        ],
        "solution": (
            "# Tìm miền giao trên trục hoành và trục tung của cả 3 hình chữ nhật\n"
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "trai = x1\n"
            "duoi = y1\n"
            "phai = x2\n"
            "tren = y2\n"
            "for _ in range(2):\n"
            "    a, b, c, d = map(int, input().split())\n"
            "    if a > trai:\n"
            "        trai = a\n"
            "    if b > duoi:\n"
            "        duoi = b\n"
            "    if c < phai:\n"
            "        phai = c\n"
            "    if d < tren:\n"
            "        tren = d\n"
            "if trai < phai and duoi < tren:\n"
            "    print((phai - trai) * (tren - duoi))\n"
            "else:\n"
            "    print(0)"
        ),
        "starterCode": (
            "h1 = list(map(int, input().split()))\n"
            "h2 = list(map(int, input().split()))\n"
            "h3 = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("0 0 10 10\n2 3 8 9\n4 1 12 7", 1),
            ("1 2 9 8\n3 1 11 7\n2 4 6 10", 1),
            ("0 0 5 5\n5 0 10 5\n2 2 8 8", 1),
            ("10 20 100 200\n50 60 150 180\n40 190 90 250", 1),
            ("0 0 1000000000 1000000000\n0 0 1000000000 1000000000\n0 0 1000000000 1000000000", 2),
            ("100000 200000 900000000 800000000\n300000 100000 700000000 950000000\n500000 400000 850000000 600000000", 2),
            ("0 0 500000000 500000000\n250000000 250000000 750000000 750000000\n600000000 600000000 900000000 900000000", 2),
            ("123456789 98765432 999999999 888888888\n234567890 111111111 876543210 777777777\n345678901 222222222 765432109 666666666", 2),
            ("100 100 1000000000 200\n500000000 100 900000000 500\n600000000 150 800000000 300", 2),
            ("0 0 999999999 999999999\n1 1 1000000000 1000000000\n999999998 999999998 1000000000 1000000000", 2),
        ],
    },

    # 7. LH052
    {
        "id": "LH052",
        "title": "Khoảng cách ngắn nhất tới khu vườn hình chữ nhật",
        "filename": "KCMANHATTANHCN.PY",
        "difficulty": "hard",
        "category": "luoi-hinh",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Công viên sinh thái ở phường Ngũ Hành Sơn có một vườn hoa hình "
            "chữ nhật trải dài từ hoành độ X1 đến X2 và từ tung độ Y1 đến Y2 "
            "trên lưới đường đi vuông góc. Bạn Hoàng Quân đang đứng tại vị trí "
            "tọa độ (PX, PY) và chỉ có thể di chuyển theo hướng ngang hoặc hướng "
            "dọc song song các trục lưới. Chỉ cần chạm tới mép hàng rào hoặc "
            "nằm sẵn bên trong vườn hoa là Hoàng Quân đã hoàn thành chặng đi. "
            "Hãy xác định quãng đường ngắn nhất bạn cần di chuyển."
        ),
        "requirement": (
            "Cho hình chữ nhật [X1, X2] x [Y1, Y2] và điểm (PX, PY). "
            "Hãy tìm khoảng cách Manhattan ngắn nhất từ điểm (PX, PY) tới một "
            "điểm bất kỳ thuộc hình chữ nhật (kể cả biên và phần bên trong)."
        ),
        "inputDesc": (
            "Dòng đầu chứa bốn số nguyên X1, Y1, X2, Y2. "
            "Dòng thứ hai chứa hai số nguyên PX, PY."
        ),
        "outputDesc": "In ra một số nguyên duy nhất là khoảng cách Manhattan ngắn nhất cần tìm.",
        "constraints": "0 <= X1 < X2 <= 10^12; 0 <= Y1 < Y2 <= 10^12; 0 <= PX, PY <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 0 <= X1 < X2 <= 1 000; 0 <= Y1 < Y2 <= 1 000; 0 <= PX, PY <= 1 000.",
            "Subtest 2 (60%): 0 <= X1 < X2 <= 10^12; 0 <= Y1 < Y2 <= 10^12; 0 <= PX, PY <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 3 6 8\n9 1",
                "explanation": (
                    "Điểm (9, 1) nằm bên phải đoạn [2, 6] nên cần đi ngang ít nhất 9 - 6 = 3 đơn vị. "
                    "Theo phương dọc, tung độ 1 nằm dưới đoạn [3, 8] nên cần đi lên thêm 3 - 1 = 2 đơn vị. "
                    "Tổng khoảng cách ngắn nhất bằng 3 + 2 = 5."
                ),
            },
            {
                "input": "10 10 20 25\n4 15",
                "explanation": (
                    "Hoành độ 4 nhỏ hơn biên trái 10 nên độ lệch ngang bằng 10 - 4 = 6. "
                    "Tung độ 15 đã nằm gọn trong đoạn [10, 25] nên độ lệch dọc bằng 0. "
                    "Quãng đường ngắn nhất từ điểm tới hình chữ nhật là 6."
                ),
            },
        ],
        "steps": [
            "Đọc tọa độ bốn biên X1, Y1, X2, Y2 của hình chữ nhật và tọa độ điểm PX, PY.",
            "Tính khoảng cách theo trục hoành dx: nếu PX < X1 thì dx = X1 - PX, nếu PX > X2 thì dx = PX - X2, ngược lại dx = 0.",
            "Tính tương tự khoảng cách theo trục tung dy đối với đoạn [Y1, Y2].",
            "In tổng dx + dy là khoảng cách Manhattan ngắn nhất.",
        ],
        "solution": (
            "# Tách riêng độ lệch theo trục hoành và trục tung rồi cộng lại\n"
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "px, py = map(int, input().split())\n"
            "dx = max(0, x1 - px, px - x2)\n"
            "dy = max(0, y1 - py, py - y2)\n"
            "print(dx + dy)"
        ),
        "starterCode": (
            "x1, y1, x2, y2 = map(int, input().split())\n"
            "px, py = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 6 8\n9 1", 1),
            ("10 10 20 25\n4 15", 1),
            ("5 5 20 20\n12 18", 1),
            ("0 0 100 100\n100 50", 1),
            ("1000000 2000000 5000000 6000000\n0 0", 2),
            ("100000000000 200000000000 300000000000 400000000000\n900000000000 800000000000", 2),
            ("0 0 1000000000000 1000000000000\n500000000000 500000000000", 2),
            ("400000000000 100000000000 600000000000 900000000000\n123456789012 555555555555", 2),
            ("10 20 30 40\n1000000000000 1000000000000", 2),
            ("999999999000 999999999000 1000000000000 1000000000000\n0 999999999500", 2),
        ],
    },

    # ==================== NHÓM MO-PHONG (7 BÀI) ====================

    # 8. MP046
    {
        "id": "MP046",
        "title": "Hành khách trên tuyến xe buýt trường học",
        "filename": "XEBUYTTRAM.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Mỗi sáng đầu tuần, tuyến xe buýt đưa đón học sinh xuất phát từ "
            "bến xe phường Hòa Xuân trong tình trạng chưa có hành khách nào "
            "và lần lượt dừng tại N điểm đón trả trên đường tới trường. Tại "
            "mỗi trạm dừng thứ i, trước tiên có d_i bạn bước xuống xe, ngay "
            "sau đó có u_i bạn mới bước lên xe. Chú tài xế cần báo cáo lại "
            "số hành khách đông nhất từng có mặt cùng lúc trên xe trong suốt "
            "hành trình và số bạn còn ngồi trên xe sau khi rời trạm cuối cùng."
        ),
        "requirement": (
            "Cho số trạm N và cặp số (d_i, u_i) tại mỗi trạm là số khách xuống "
            "trước rồi số khách lên sau (xe xuất phát trống và số khách luôn "
            "không âm). Hãy tìm số khách lớn nhất từng có trên xe và số khách "
            "còn lại sau trạm thứ N."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "N dòng tiếp theo, dòng thứ i ghi hai số nguyên không âm d_i và u_i."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách: số khách đông nhất và số khách còn lại sau trạm cuối.",
        "constraints": "1 <= N <= 10^5; 0 <= d_i, u_i <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 0 <= d_i, u_i <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 0 <= d_i, u_i <= 1000.",
        ],
        "examples": [
            {
                "input": "3\n0 10\n4 6\n5 2",
                "explanation": (
                    "Sau trạm 1 trên xe có 10 khách. "
                    "Ở trạm 2 có 4 khách xuống còn 6 rồi 6 khách lên thành 12 khách. "
                    "Ở trạm 3 có 5 khách xuống còn 7 rồi 2 khách lên thành 9 khách, nên số lớn nhất là 12 và còn lại 9."
                ),
            },
            {
                "input": "4\n0 8\n3 5\n6 1\n2 4",
                "explanation": (
                    "Số khách trên xe sau từng trạm lần lượt là 8, 10, 5 và 7. "
                    "Thời điểm đông nhất xe chở 10 hành khách tại trạm thứ hai. "
                    "Khi rời trạm cuối cùng, trên xe vẫn còn 7 hành khách."
                ),
            },
        ],
        "steps": [
            "Đọc số trạm N, khởi tạo số khách hiện tại dang_co = 0 và kỷ lục lớn nhất lon_nhat = 0.",
            "Lặp qua từng trạm, đọc số khách xuống d và số khách lên u rồi cập nhật dang_co = dang_co - d + u.",
            "Nếu dang_co > lon_nhat thì cập nhật lon_nhat = dang_co.",
            "Sau khi đi hết N trạm, in ra lon_nhat và dang_co.",
        ],
        "solution": (
            "# Mô phỏng lần lượt số khách xuống rồi lên qua từng trạm\n"
            "n = int(input())\n"
            "dang_co = 0\n"
            "lon_nhat = 0\n"
            "for _ in range(n):\n"
            "    xuong, len_xe = map(int, input().split())\n"
            "    dang_co = dang_co - xuong + len_xe\n"
            "    if dang_co > lon_nhat:\n"
            "        lon_nhat = dang_co\n"
            "print(lon_nhat, dang_co)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n0 10\n4 6\n5 2", 1),
            ("4\n0 8\n3 5\n6 1\n2 4", 1),
            ("1\n0 25", 1),
            ("5\n0 40\n40 0\n0 30\n10 20\n40 0", 1),
            (
                "200\n"
                + "\n".join(
                    f"{0 if i == 0 else (i % 5) * 10} {(i % 7) * 12 + 5}"
                    for i in range(200)
                ),
                2,
            ),
            (
                "500\n"
                + "\n".join(
                    f"{0 if i == 0 else 20} {35 if i < 250 else 10}"
                    for i in range(500)
                ),
                2,
            ),
            (
                "800\n"
                + "\n".join(
                    f"{0 if i == 0 else 50} {50}"
                    for i in range(800)
                ),
                2,
            ),
            (
                "1000\n"
                + "\n".join(
                    f"{0 if i == 0 else (i % 4) * 15} {((i + 1) % 5) * 20 + 10}"
                    for i in range(1000)
                ),
                2,
            ),
            (
                "1200\n"
                + "\n".join(
                    f"{0 if i == 0 else 100} {1000 if i < 600 else 100}"
                    for i in range(1200)
                ),
                2,
            ),
            (
                "1500\n"
                + "\n".join(
                    f"{0 if i == 0 else 200} {200 + (i % 3) * 50}"
                    for i in range(1500)
                ),
                2,
            ),
        ],
    },

    # 9. MP047
    {
        "id": "MP047",
        "title": "Số lần robot quay lại vạch xuất phát",
        "filename": "CHAMMOCC0.PY",
        "difficulty": "easy",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại phòng STEM Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê, nhóm bạn "
            "Tuấn Kiệt thử nghiệm chú robot lắp ráp chạy dọc một thanh ray thẳng "
            "có đánh vạch mốc 0 ở chính giữa. Ban đầu robot đứng yên tại đúng "
            "vạch 0, sau đó lần lượt thực hiện chuỗi lệnh gồm hai ký tự L để lùi "
            "sang trái một đơn vị và R để tiến sang phải một đơn vị. Tuấn Kiệt "
            "muốn đếm xem sau khi thực hiện các lệnh, có bao nhiêu lần robot "
            "quay lại chạm đúng vạch 0."
        ),
        "requirement": (
            "Cho xâu S chỉ gồm hai loại ký tự 'L' và 'R'. Robot xuất phát tại "
            "vị trí 0; gặp 'L' vị trí giảm 1, gặp 'R' vị trí tăng 1. Hãy đếm "
            "số lần robot dừng đúng tại vị trí 0 sau khi thực hiện các bước "
            "(không tính vị trí 0 ban đầu trước bước thứ nhất)."
        ),
        "inputDesc": "Gồm một dòng chứa xâu S chỉ gồm các ký tự in hoa 'L' và 'R'.",
        "outputDesc": "In ra một số nguyên là số lần robot chạm lại vạch 0.",
        "constraints": "1 <= |S| <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= |S| <= 200.",
            "Subtest 2 (60%): 1 <= |S| <= 10^5.",
        ],
        "examples": [
            {
                "input": "RLRRL",
                "explanation": (
                    "Sau năm bước di chuyển, vị trí của robot lần lượt là 1, 0, 1, 2 và 1. "
                    "Chỉ có duy nhất bước thứ hai đưa robot trở về đúng vạch 0. "
                    "Do đó số lần đếm được là 1."
                ),
            },
            {
                "input": "RLLRRL",
                "explanation": (
                    "Vị trí robot qua sáu bước lần lượt là 1, 0, -1, 0, 1 và 0. "
                    "Robot chạm vạch 0 tại các bước thứ hai, thứ tư và thứ sáu. "
                    "Tổng cộng có 3 lần robot quay lại mốc 0."
                ),
            },
        ],
        "steps": [
            "Đọc chuỗi lệnh S, khởi tạo tọa độ vi_tri = 0 và biến đếm so_lan = 0.",
            "Duyệt lần lượt từng ký tự trong xâu S: nếu là 'R' thì tăng vi_tri thêm 1, nếu là 'L' thì giảm vi_tri đi 1.",
            "Ngay sau mỗi bước di chuyển, kiểm tra nếu vi_tri == 0 thì tăng so_lan thêm 1.",
            "Kết thúc vòng lặp, in giá trị so_lan.",
        ],
        "solution": (
            "# Cập nhật vị trí sau mỗi ký tự lệnh và đếm số lần trở về 0\n"
            "s = input().strip()\n"
            "vi_tri = 0\n"
            "so_lan = 0\n"
            "for ch in s:\n"
            "    if ch == 'R':\n"
            "        vi_tri += 1\n"
            "    else:\n"
            "        vi_tri -= 1\n"
            "    if vi_tri == 0:\n"
            "        so_lan += 1\n"
            "print(so_lan)"
        ),
        "starterCode": (
            "s = input().strip()\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("RLRRL", 1),
            ("RLLRRL", 1),
            ("RRRRR", 1),
            ("LR" * 40, 1),
            ("RRLL" * 150, 2),
            ("RLLR" * 250, 2),
            ("R" * 500 + "L" * 500, 2),
            ("LRRLLRRL" * 200, 2),
            ("L" * 300 + "R" * 600 + "L" * 300, 2),
            ("RL" * 1000, 2),
        ],
    },

    # 10. MP048
    {
        "id": "MP048",
        "title": "Phân loại sách chẵn lẻ vào hai ngăn",
        "filename": "HAINGANSACH.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "multi_line",
        "largeLimit": False,
        "story": (
            "Thư viện xanh của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê vừa "
            "tiếp nhận một lô N cuốn truyện thiếu nhi mới, mỗi cuốn đều được "
            "dán một mã số nguyên dương riêng. Để học sinh dễ tra cứu nhanh, "
            "cô thủ thư nhờ bạn Khánh Vy tách toàn bộ lô sách sang hai ngăn "
            "kệ riêng biệt: ngăn thứ nhất chỉ xếp những cuốn có mã số chẵn, "
            "ngăn thứ hai xếp những cuốn có mã số lẻ. Khi đưa lên từng ngăn, "
            "thứ tự trước sau của các cuốn sách vẫn phải giữ nguyên như ban đầu."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương là mã sách (đảm bảo luôn có ít nhất "
            "một mã chẵn và một mã lẻ). Hãy in danh sách các mã chẵn ở dòng "
            "thứ nhất và các mã lẻ ở dòng thứ hai theo đúng thứ tự xuất hiện."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": (
            "Dòng thứ nhất in các mã sách chẵn, dòng thứ hai in các mã sách lẻ; "
            "các số trên cùng dòng cách nhau bởi một dấu cách."
        ),
        "constraints": "2 <= N <= 10^4; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 50; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^4; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n12 7 4 9 18",
                "explanation": (
                    "Lọc các mã chia hết cho 2 theo đúng thứ tự ta được 12, 4 và 18 xếp vào ngăn 1. "
                    "Các mã còn lại là số lẻ gồm 7 và 9 được xếp vào ngăn 2. "
                    "Hai dòng xuất ra lần lượt chứa hai dãy mã này."
                ),
            },
            {
                "input": "6\n3 8 15 20 11 6",
                "explanation": (
                    "Những số chẵn xuất hiện lần lượt trong dãy là 8, 20 và 6. "
                    "Những số lẻ xuất hiện lần lượt là 3, 15 và 11. "
                    "Giữ nguyên thứ tự ban đầu ta thu được hai hàng sách tương ứng."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng sách N và danh sách các mã sách a.",
            "Tạo hai danh sách rỗng ngan_chan và ngan_le.",
            "Duyệt lần lượt từng mã x trong a: nếu x chia hết cho 2 thì thêm dạng chuỗi của x vào ngan_chan, ngược lại thêm vào ngan_le.",
            "In danh sách ngan_chan trên dòng đầu và ngan_le trên dòng thứ hai, cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Duyệt theo chỉ số tách mã chẵn vào ngăn 1 và mã lẻ vào ngăn 2\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "ngan_chan = []\n"
            "ngan_le = []\n"
            "for i in range(n):\n"
            "    ma = ds[i]\n"
            "    if ma % 2 == 0:\n"
            "        ngan_chan.append(ma)\n"
            "    else:\n"
            "        ngan_le.append(ma)\n"
            "print(*ngan_chan)\n"
            "print(*ngan_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n12 7 4 9 18", 1),
            ("6\n3 8 15 20 11 6", 1),
            ("2\n1 2", 1),
            ("10\n2 4 6 8 10 1 3 5 7 9", 1),
            ("100\n" + " ".join(str((i * 17 + 5) % 10000 + 1) for i in range(100)), 2),
            ("250\n" + " ".join(str(i * 3 + 2) for i in range(250)), 2),
            ("400\n" + " ".join(str((i * 53 + 11) % 500000 + 1) for i in range(400)), 2),
            ("600\n" + " ".join(str(1000000 - i) for i in range(600)), 2),
            ("800\n" + " ".join(str((i * 97 + 4) % 999999 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str((i * 131 + 7) % 1000000 + 1) for i in range(1000)), 2),
        ],
    },

    # 11. MP049
    {
        "id": "MP049",
        "title": "Số bước nhảy tới vòng lặp đầu tiên",
        "filename": "NHAYVONGLAP.PY",
        "difficulty": "medium",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong ngày hội trò chơi dân gian tại Trường Tiểu học Huỳnh Ngọc Huệ, "
            "xã Bà Nà, các anh chị phụ trách vẽ N ô tròn đánh số từ 1 đến N "
            "trên sân cỏ. Trong mỗi ô số i có vẽ sẵn một mũi tên chỉ thẳng "
            "tới ô số p_i. Bạn Quốc Anh đứng ở ô số 1 và liên tục nhảy theo "
            "chỉ dẫn của mũi tên dưới chân. Cuộc chơi kết thúc ngay ở bước "
            "nhảy đầu tiên đưa Quốc Anh quay lại một ô mà bạn đã từng đặt "
            "chân trước đó. Hãy tính tổng số bước nhảy Quốc Anh thực hiện."
        ),
        "requirement": (
            "Cho N ô đánh số từ 1 đến N, mỗi ô i có mũi tên trỏ sang ô p_i. "
            "Xuất phát từ ô 1, mỗi bước di chuyển từ ô hiện tại u sang ô p_u "
            "cho đến khi lần đầu tiên đi vào một ô đã từng đứng qua (tính cả ô 1). "
            "Hãy đếm tổng số bước nhảy đã thực hiện."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "Dòng thứ hai ghi N số nguyên dương p_1, p_2, ..., p_N cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng số bước nhảy cho tới khi gặp lại ô đã đi qua.",
        "constraints": "1 <= N <= 10^5; 1 <= p_i <= N.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= p_i <= N.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= p_i <= N.",
        ],
        "examples": [
            {
                "input": "4\n2 3 1 4",
                "explanation": (
                    "Xuất phát tại ô 1, bước 1 nhảy sang ô 2, bước 2 nhảy sang ô 3. "
                    "Ở bước 3, mũi tên từ ô 3 chỉ về lại ô 1 vốn đã đứng từ đầu nên trò chơi dừng lại. "
                    "Tổng số bước nhảy thực hiện là 3."
                ),
            },
            {
                "input": "6\n3 6 5 2 4 5",
                "explanation": (
                    "Hành trình các bước nhảy lần lượt đi qua: 1 -> 3 -> 5 -> 4 -> 2 -> 6 -> 5. "
                    "Đến bước nhảy thứ 6 thì quay lại ô 5 đã từng đi qua trước đó. "
                    "Như vậy bạn đã thực hiện tất cả 6 bước nhảy."
                ),
            },
        ],
        "steps": [
            "Đọc số ô N và danh sách đích nhảy p (chèn thêm một phần tử đệm ở đầu để đánh chỉ số từ 1 đến N).",
            "Khởi tạo mảng đánh dấu da_den kích thước N + 1 gồm các giá trị False, đặt ô hiện tại o = 1 và số bước buoc = 0.",
            "Chừng nào da_den[o] còn là False, đánh dấu da_den[o] = True, nhảy sang o = p[o] và tăng buoc thêm 1.",
            "Khi gặp ô đã đánh dấu True thì dừng vòng lặp và in buoc.",
        ],
        "solution": (
            "# Đánh dấu các ô đã đi qua bằng mảng boolean để dừng ngay khi lặp lại\n"
            "n = int(input())\n"
            "p = [0] + list(map(int, input().split()))\n"
            "da_den = [False] * (n + 1)\n"
            "o = 1\n"
            "buoc = 0\n"
            "while not da_den[o]:\n"
            "    da_den[o] = True\n"
            "    o = p[o]\n"
            "    buoc += 1\n"
            "print(buoc)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "p = [0] + list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n2 3 1 4", 1),
            ("6\n3 6 5 2 4 5", 1),
            ("1\n1", 1),
            ("5\n1 3 4 5 2", 1),
            ("300\n" + " ".join(str(i + 2 if i < 299 else 1) for i in range(300)), 2),
            ("500\n" + " ".join(str(i + 2 if i < 499 else 250) for i in range(500)), 2),
            ("700\n" + " ".join(str(((i * 7 + 3) % 700) + 1) for i in range(700)), 2),
            ("1000\n" + " ".join(str(i + 2 if i < 999 else 1000) for i in range(1000)), 2),
            ("1200\n" + " ".join(str(((i + 37) % 1200) + 1) for i in range(1200)), 2),
            ("1500\n" + " ".join(str(((i * 11 + 5) % 1500) + 1) for i in range(1500)), 2),
        ],
    },

    # 12. MP050
    {
        "id": "MP050",
        "title": "Lượng nước trong bể chứa sau K giờ",
        "filename": "BENUOCKGIO.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Khu vườn thực nghiệm nông nghiệp ở xã Hòa Vang có một bể chứa "
            "dung tích tối đa C lít và hiện đang có sẵn V lít nước. Hệ thống "
            "tưới tự động hoạt động theo từng giờ: mỗi giờ máy bơm nạp thêm "
            "A lít vào bể (nếu vượt sức chứa C thì phần dư tự tràn ra ngoài "
            "nên mực nước chỉ đạt tối đa C), sau đó van tưới xả ra B lít nước "
            "(nếu nước trong bể không đủ B lít thì xả hết về 0). Hãy xác định "
            "lượng nước còn trong bể sau đúng K giờ vận hành."
        ),
        "requirement": (
            "Cho dung tích bể C, lượng nước ban đầu V, lượng bơm mỗi giờ A, "
            "lượng xả mỗi giờ B và số giờ K. Mỗi giờ lượng nước thay đổi theo "
            "đúng trình tự: cur = min(C, cur + A), tiếp theo cur = max(0, cur - B). "
            "Hãy tính lượng nước còn lại trong bể sau K giờ."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên C, V, A, B, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là lượng nước (lít) còn trong bể sau K giờ.",
        "constraints": "0 <= V <= C <= 10^12; 1 <= A, B <= 10^9; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 0 <= V <= C <= 10^4; 1 <= A, B <= 1 000; 1 <= K <= 10^4.",
            "Subtest 2 (60%): 0 <= V <= C <= 10^12; 1 <= A, B <= 10^9; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "20 5 8 3 4",
                "explanation": (
                    "Giờ 1 bơm lên 13 rồi xả 3 còn 10 lít; giờ 2 bơm lên 18 rồi xả 3 còn 15 lít. "
                    "Giờ 3 bơm vượt quá 20 nên đầy 20 rồi xả 3 còn 17 lít. "
                    "Giờ 4 tiếp tục đầy 20 rồi xả 3 nên sau 4 giờ bể vẫn còn 17 lít."
                ),
            },
            {
                "input": "30 22 4 7 3",
                "explanation": (
                    "Giờ 1 từ 22 bơm lên 26 rồi xả 7 còn 19 lít. "
                    "Giờ 2 bơm lên 23 rồi xả 7 còn 16 lít, và giờ 3 bơm lên 20 rồi xả 7 còn 13 lít. "
                    "Lượng nước cuối cùng trong bể là 13 lít."
                ),
            },
        ],
        "steps": [
            "Đọc năm số C, V, A, B, K và thực hiện mô phỏng trực tiếp giờ đầu tiên: cur = max(0, min(C, V + A) - B).",
            "Nhận xét rằng từ giờ thứ hai trở đi, nếu A == B thì lượng nước giữ nguyên không đổi ở mức cur.",
            "Nếu A > B thì mỗi giờ nước tăng thêm A - B nhưng không bao giờ vượt mức bão hòa max(0, C - B).",
            "Nếu A < B thì nước không bao giờ chạm tràn C nữa nên mỗi giờ giảm B - A nhưng không xuống dưới 0; tính kết quả trực tiếp trong O(1).",
        ],
        "solution": (
            "# Mô phỏng giờ đầu tiên, sau đó dùng công thức O(1) cho K - 1 giờ còn lại\n"
            "c, v, a, b, k = map(int, input().split())\n"
            "cur = v + a\n"
            "if cur > c:\n"
            "    cur = c\n"
            "cur -= b\n"
            "if cur < 0:\n"
            "    cur = 0\n"
            "if k > 1:\n"
            "    if a > b:\n"
            "        muc_tran = c - b\n"
            "        if muc_tran < 0:\n"
            "            muc_tran = 0\n"
            "        cur += (k - 1) * (a - b)\n"
            "        if cur > muc_tran:\n"
            "            cur = muc_tran\n"
            "    elif a < b:\n"
            "        cur -= (k - 1) * (b - a)\n"
            "        if cur < 0:\n"
            "            cur = 0\n"
            "print(cur)"
        ),
        "starterCode": (
            "c, v, a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("20 5 8 3 4", 1),
            ("30 22 4 7 3", 1),
            ("15 12 6 6 5000", 1),
            ("10 2 20 15 100", 1),
            ("1000000000000 0 1000000000 999999999 500000000000", 2),
            ("1000000000000 500000000000 300000000 100000000 10000", 2),
            ("1000000000000 999999999999 100000000 500000000 2000", 2),
            ("1000000000000 999999999999 100000000 500000000 1000000000000", 2),
            ("500000000 400000000 900000000 900000000 1000000000000", 2),
            ("800000000000 123456789012 750000000 250000000 1500", 2),
        ],
    },

    # 13. MP051
    {
        "id": "MP051",
        "title": "San bằng hai chồng bi theo quy tắc trừ",
        "filename": "BUOCEUCLID.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Sau giờ học ở phường Hải Châu, hai anh em Đức Anh và Gia Hưng "
            "bày ra trò chơi cân bằng hai chồng bi thủy tinh có số lượng lần "
            "lượt là A viên và B viên. Ở mỗi lượt, hai bạn chọn chồng đang "
            "nhiều bi hơn rồi bớt đi đúng bằng số bi của chồng ít hơn. Trò "
            "chơi cứ tiếp diễn cho tới khi số bi ở hai chồng hoàn toàn bằng "
            "nhau. Với những số lượng cực lớn trên bảng tính, hãy tìm tổng số "
            "lượt đã thực hiện và số bi còn lại ở mỗi chồng lúc dừng."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và B. Mỗi bước, thay số lớn hơn bằng "
            "hiệu của số lớn hơn trừ số nhỏ hơn, lặp lại cho đến khi A == B. "
            "Hãy in ra tổng số bước đã thực hiện và giá trị chung của hai số khi dừng."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách: tổng số bước và số bi còn ở mỗi chồng.",
        "constraints": "1 <= A, B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 10^4.",
            "Subtest 2 (60%): 1 <= A, B <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 4",
                "explanation": (
                    "Bước 1 đổi (10, 4) thành (6, 4), bước 2 đổi thành (2, 4). "
                    "Bước 3 lấy 4 trừ 2 được (2, 2) nên dừng lại. "
                    "Tổng số bước bằng 3 và mỗi chồng còn 2 viên bi."
                ),
            },
            {
                "input": "17 5",
                "explanation": (
                    "Lấy 17 trừ 5 liên tiếp ba lần còn (2, 5). "
                    "Tiếp theo lấy 5 trừ 2 hai lần còn (2, 1), cuối cùng lấy 2 trừ 1 một lần được (1, 1). "
                    "Toàn bộ quá trình tốn 3 + 2 + 1 = 6 bước và dừng ở 1 viên mỗi chồng."
                ),
            },
        ],
        "steps": [
            "Đọc hai số nguyên dương A, B và khởi tạo biến đếm số bước buoc = 0.",
            "Chừng nào A != B, giả sử số lớn hơn là x và số nhỏ hơn là y: thay vì trừ từng lần, dùng phép chia nguyên x // y để gộp nhiều bước liên tiếp.",
            "Nếu x chia hết cho y thì chỉ cần thực hiện x // y - 1 bước rồi dừng với hai số đều bằng y; ngược lại cộng x // y bước và thay x bằng x % y.",
            "Khi A == B thì dừng vòng lặp và in ra buoc cùng giá trị A.",
        ],
        "solution": (
            "# Gộp các bước trừ liên tiếp bằng phép chia nguyên theo ý tưởng Euclid\n"
            "a, b = map(int, input().split())\n"
            "buoc = 0\n"
            "while a != b:\n"
            "    if a > b:\n"
            "        if a % b == 0:\n"
            "            buoc += a // b - 1\n"
            "            a = b\n"
            "        else:\n"
            "            buoc += a // b\n"
            "            a = a % b\n"
            "    else:\n"
            "        if b % a == 0:\n"
            "            buoc += b // a - 1\n"
            "            b = a\n"
            "        else:\n"
            "            buoc += b // a\n"
            "            b = b % a\n"
            "print(buoc, a)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 4", 1),
            ("17 5", 1),
            ("7 7", 1),
            ("9999 3", 1),
            ("1000000000000 1", 2),
            ("1000000000000 1000000000000", 2),
            ("999999999989 123456789012", 2),
            ("75025000000 46368000000", 2),
            ("679891637638 420196140727", 2),
            ("840000000000 360000000000", 2),
        ],
    },

    # 14. MP052
    {
        "id": "MP052",
        "title": "Đưa mã năng lượng về 0 nhanh nhất",
        "filename": "GIAMNKVE0.PY",
        "difficulty": "hard",
        "category": "mo-phong",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong cuộc thi lập trình sáng tạo ở phường Thanh Khê, bạn Đăng "
            "Khôi lập trình mô phỏng một viên pin năng lượng có chỉ số ban "
            "đầu bằng N và hệ số xả nhanh bằng K. Ở mỗi bước xử lý, bộ điều "
            "khiển tự động kiểm tra: nếu chỉ số hiện tại chia hết cho K thì "
            "chia nguyên chỉ số đó cho K, còn nếu không chia hết thì giảm "
            "chỉ số đi đúng 1 đơn vị. Đăng Khôi muốn tính thật nhanh số bước "
            "cần thiết để đưa chỉ số năng lượng về đúng 0."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K (K >= 2). Ở mỗi bước: nếu N chia "
            "hết cho K thì thay N bằng N // K, ngược lại giảm N đi 1 đơn vị. "
            "Hãy tính tổng số bước cần thực hiện để đưa N về đúng 0."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng số bước để đưa N về 0.",
        "constraints": "1 <= N <= 10^15; 2 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^5; 2 <= K <= 100.",
            "Subtest 2 (60%): 1 <= N <= 10^15; 2 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "10 3",
                "explanation": (
                    "Từ 10 không chia hết cho 3 nên giảm 1 thành 9 (1 bước), sau đó 9 chia 3 còn 3 (bước 2). "
                    "Tiếp theo 3 chia 3 còn 1 (bước 3), rồi giảm 1 về 0 (bước 4). "
                    "Tổng số bước thực hiện bằng 4."
                ),
            },
            {
                "input": "25 4",
                "explanation": (
                    "Giảm 25 xuống 24 tốn 1 bước rồi chia 4 được 6 (tổng 2 bước). "
                    "Từ 6 giảm 2 lần xuống 4 rồi chia 4 được 1 (thêm 3 bước), cuối cùng giảm 1 về 0 (thêm 1 bước). "
                    "Toàn bộ quá trình cần 2 + 3 + 1 = 6 bước."
                ),
            },
        ],
        "steps": [
            "Đọc hai số N, K và khởi tạo tổng số bước buoc = 0.",
            "Chừng nào N > 0: nếu N < K thì không thể chia cho K thêm nữa nên cộng thẳng N vào buoc và đặt N = 0.",
            "Nếu N >= K, thay vì trừ 1 từng lần cho tới bội của K, ta nhảy thẳng r = N % K bước trừ 1 cộng thêm 1 bước chia K rồi gán N = N // K.",
            "Khi N về 0 thì in ra giá trị buoc.",
        ],
        "solution": (
            "# Nhảy gộp N % K bước trừ 1 rồi thực hiện 1 bước chia K trong O(log_K N)\n"
            "n, k = map(int, input().split())\n"
            "buoc = 0\n"
            "while n > 0:\n"
            "    if n < k:\n"
            "        buoc += n\n"
            "        n = 0\n"
            "    else:\n"
            "        buoc += (n % k) + 1\n"
            "        n //= k\n"
            "print(buoc)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 3", 1),
            ("25 4", 1),
            ("1 5", 1),
            ("99999 7", 1),
            ("1000000000000000 2", 2),
            ("1000000000000000 10", 2),
            ("999999999999999 1000000000", 2),
            ("123456789012345 997", 2),
            ("555555555555555 3", 2),
            ("987654321098765 100000000", 2),
        ],
    },

    # ==================== NHÓM THUC-TE (7 BÀI) ====================

    # 15. TT046
    {
        "id": "TT046",
        "title": "Đổi điểm tích lũy nhận phiếu siêu thị",
        "filename": "DOIDIEMSIEUTHI.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Cuối tuần, mẹ dẫn bạn Phương Linh đi mua đồ dùng học tập tại "
            "siêu thị gần cầu sông Hàn thuộc phường An Hải. Thẻ thành viên "
            "của gia đình hiện đang tích lũy được P điểm thưởng. Theo chương "
            "trình tri ân tháng này, cứ gom đủ D điểm sẽ đổi được một phiếu "
            "mua hàng trị giá V nghìn đồng, số điểm lẻ chưa đủ D sẽ giữ lại "
            "trong thẻ. Phương Linh muốn tính ngay số phiếu đổi được, tổng "
            "giá trị các phiếu đó và số điểm còn dư lại."
        ),
        "requirement": (
            "Cho ba số nguyên dương P, D và V. Cứ mỗi D điểm đổi được 1 phiếu "
            "trị giá V nghìn đồng. Hãy tính số phiếu tối đa đổi được, tổng "
            "giá trị phiếu (nghìn đồng) và số điểm còn dư sau khi đổi."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương P, D, V cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên cách nhau bởi dấu cách: số phiếu, tổng giá trị phiếu và số điểm dư.",
        "constraints": "1 <= P <= 10^6; 1 <= D <= 10^4; 1 <= V <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 1 000; 1 <= D <= 100; 1 <= V <= 1 000.",
            "Subtest 2 (60%): 1 <= P <= 10^6; 1 <= D <= 10^4; 1 <= V <= 10^5.",
        ],
        "examples": [
            {
                "input": "250 60 50",
                "explanation": (
                    "Chia nguyên 250 cho 60 được 4 phiếu mua hàng và còn dư 250 % 60 = 10 điểm. "
                    "Mỗi phiếu trị giá 50 nghìn đồng nên tổng giá trị bằng 4 * 50 = 200 nghìn đồng. "
                    "Ba số cần in lần lượt là 4, 200 và 10."
                ),
            },
            {
                "input": "530 100 25",
                "explanation": (
                    "Từ 530 điểm đổi được 530 // 100 = 5 phiếu, dư lại 30 điểm trong thẻ. "
                    "Tổng giá trị 5 phiếu là 5 * 25 = 125 nghìn đồng. "
                    "Ba giá trị thu được gồm 5, 125 và 30."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương P, D, V từ một dòng đầu vào.",
            "Tính số phiếu đổi được bằng phép chia nguyên so_phieu = P // D và số điểm dư bằng phép chia lấy dư du = P % D.",
            "Tính tổng giá trị phiếu bang so_phieu * V rồi in cả ba kết quả trên cùng một dòng.",
        ],
        "solution": (
            "# Tính số phiếu đổi được, tổng giá trị và điểm dư còn lại trong thẻ\n"
            "du_lieu = list(map(int, input().split()))\n"
            "p = du_lieu[0]\n"
            "d = du_lieu[1]\n"
            "v = du_lieu[2]\n"
            "so_phieu = p // d\n"
            "diem_du = p - so_phieu * d\n"
            "print(so_phieu, so_phieu * v, diem_du)"
        ),
        "starterCode": (
            "p, d, v = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("250 60 50", 1),
            ("530 100 25", 1),
            ("45 50 100", 1),
            ("1000 100 500", 1),
            ("123456 250 100", 2),
            ("999999 10000 50000", 2),
            ("1000000 1 100000", 2),
            ("850000 750 20000", 2),
            ("54321 999 12345", 2),
            ("1000000 9999 99999", 2),
        ],
    },

    # 16. TT047
    {
        "id": "TT047",
        "title": "Xếp loại thành tích chạy bền 500 mét",
        "filename": "XEPLOAICHAY.PY",
        "difficulty": "easy",
        "category": "thuc-te",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Sáng thứ năm, thầy thể dục Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Sơn Trà tổ chức kiểm tra nội dung chạy bền 500 mét trên "
            "sân vận động trường. Thành tích của mỗi học sinh được bấm đồng "
            "hồ ghi lại thành số nguyên T tính bằng giây. Nhà trường quy định "
            "bốn mức đánh giá rõ ràng: từ 110 giây trở xuống xếp GIOI, từ "
            "111 đến 130 giây xếp KHA, từ 131 đến 160 giây xếp DAT, còn lớn "
            "hơn 160 giây xếp CHUADAT. Hãy xác định xếp loại cho thành tích T."
        ),
        "requirement": (
            "Cho số nguyên dương T là thời gian chạy 500 mét (tính bằng giây). "
            "Hãy in ra mức xếp loại tương ứng: GIOI nếu T <= 110, KHA nếu "
            "111 <= T <= 130, DAT nếu 131 <= T <= 160, và CHUADAT nếu T > 160."
        ),
        "inputDesc": "Gồm một dòng chứa duy nhất số nguyên dương T.",
        "outputDesc": "In ra một trong bốn chuỗi: GIOI, KHA, DAT hoặc CHUADAT.",
        "constraints": "1 <= T <= 1000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= T <= 300.",
            "Subtest 2 (60%): 1 <= T <= 1000.",
        ],
        "examples": [
            {
                "input": "105",
                "explanation": (
                    "Thành tích 105 giây nhỏ hơn hoặc bằng mốc 110 giây. "
                    "Theo bảng tiêu chuẩn của nhà trường, học sinh này đạt mức GIOI."
                ),
            },
            {
                "input": "142",
                "explanation": (
                    "Giá trị 142 giây lớn hơn 130 nhưng không vượt quá 160 giây. "
                    "Vì nằm trong khoảng từ 131 đến 160 nên kết quả xếp loại là DAT."
                ),
            },
        ],
        "steps": [
            "Đọc thời gian chạy T (tính theo giây).",
            "Dùng cấu trúc rẽ nhánh if - elif - else kiểm tra lần lượt các mốc 110, 130 và 160.",
            "In ra chính xác một trong bốn chuỗi in hoa GIOI, KHA, DAT hoặc CHUADAT tương ứng.",
        ],
        "solution": (
            "# Đối chiếu thành tích T với từng khoảng mốc chuẩn để xác định xếp loại\n"
            "t = int(input())\n"
            "xep_loai = 'CHUADAT'\n"
            "if t <= 110:\n"
            "    xep_loai = 'GIOI'\n"
            "elif 111 <= t <= 130:\n"
            "    xep_loai = 'KHA'\n"
            "elif 131 <= t <= 160:\n"
            "    xep_loai = 'DAT'\n"
            "print(xep_loai)"
        ),
        "starterCode": (
            "t = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("105", 1),
            ("142", 1),
            ("110", 1),
            ("111", 1),
            ("130", 2),
            ("131", 2),
            ("160", 2),
            ("161", 2),
            ("500", 2),
            ("1000", 2),
        ],
    },

    # 17. TT048
    {
        "id": "TT048",
        "title": "Tính hóa đơn tiền điện theo bốn bậc thang",
        "filename": "TIENDIEN4BAC.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Cuối tháng, gia đình bạn Hải Nam ở phường Cẩm Lệ nhận được thông "
            "báo chỉ số điện tiêu thụ trong tháng là K số (kWh). Để giúp bố "
            "mẹ kiểm tra lại hóa đơn sinh hoạt, Hải Nam ghi chép rõ bảng giá "
            "lũy tiến bốn bậc: 50 số đầu tính 1800 đồng mỗi số, 50 số tiếp "
            "theo tính 2000 đồng mỗi số, 100 số kế tiếp tính 2400 đồng mỗi số, "
            "và từ số thứ 201 trở đi tính 3000 đồng mỗi số. Hãy tính tổng số "
            "tiền điện phải thanh toán."
        ),
        "requirement": (
            "Cho số nguyên dương K là lượng điện tiêu thụ (kWh). Hãy tính tổng "
            "tiền điện (đồng) theo 4 bậc lũy tiến: 50 số đầu giá 1800đ, 50 số "
            "tiếp theo giá 2000đ, 100 số tiếp theo giá 2400đ, phần vượt quá "
            "200 số giá 3000đ mỗi số."
        ),
        "inputDesc": "Gồm một dòng ghi duy nhất số nguyên dương K.",
        "outputDesc": "In ra một số nguyên là tổng tiền điện (đồng) phải trả.",
        "constraints": "1 <= K <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 100.",
            "Subtest 2 (60%): 1 <= K <= 10^5.",
        ],
        "examples": [
            {
                "input": "80",
                "explanation": (
                    "50 số điện đầu tiên tính giá bậc 1: 50 * 1800 = 90000 đồng. "
                    "30 số điện tiếp theo tính giá bậc 2: 30 * 2000 = 60000 đồng. "
                    "Tổng cộng hóa đơn tháng này hết 90000 + 60000 = 150000 đồng."
                ),
            },
            {
                "input": "230",
                "explanation": (
                    "Bậc 1 tốn 50 * 1800 = 90000 đồng, bậc 2 tốn 50 * 2000 = 100000 đồng và bậc 3 tốn 100 * 2400 = 240000 đồng. "
                    "30 số vượt mức 200 ở bậc 4 tốn thêm 30 * 3000 = 90000 đồng. "
                    "Cộng cả bốn bậc được 520000 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng điện tiêu thụ K và khởi tạo tổng tiền bằng 0.",
            "Tính lần lượt số điện dùng ở từng bậc: b1 = min(K, 50), b2 = min(max(K - 50, 0), 50), b3 = min(max(K - 100, 0), 100) và b4 = max(K - 200, 0).",
            "Nhân số điện của mỗi bậc với đơn giá tương ứng 1800, 2000, 2400, 3000 rồi cộng dồn và in kết quả.",
        ],
        "solution": (
            "# Tách lượng điện tiêu thụ vào 4 bậc lũy tiến rồi nhân đơn giá\n"
            "k = int(input())\n"
            "b1 = min(k, 50)\n"
            "b2 = min(max(k - 50, 0), 50)\n"
            "b3 = min(max(k - 100, 0), 100)\n"
            "b4 = max(k - 200, 0)\n"
            "tien = b1 * 1800 + b2 * 2000 + b3 * 2400 + b4 * 3000\n"
            "print(tien)"
        ),
        "starterCode": (
            "k = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1", 1),
            ("50", 1),
            ("80", 1),
            ("100", 1),
            ("150", 2),
            ("200", 2),
            ("230", 2),
            ("500", 2),
            ("12345", 2),
            ("100000", 2),
        ],
    },

    # 18. TT049
    {
        "id": "TT049",
        "title": "Thuê xe lớn và xe nhỏ đi dã ngoại",
        "filename": "THUEXEDANGOAI.PY",
        "difficulty": "medium",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Khối 5 Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê tổ chức "
            "chuyến dã ngoại học tập sinh thái cho N học sinh. Công ty vận "
            "tải cung cấp hai loại xe: xe lớn chở tối đa A học sinh với giá "
            "thuê P nghìn đồng mỗi chiếc và xe nhỏ chở tối đa B học sinh với "
            "giá thuê Q nghìn đồng mỗi chiếc (B < A). Ban phụ huynh muốn chọn "
            "số lượng xe mỗi loại sao cho đủ chỗ cho tất cả học sinh với tổng "
            "chi phí thấp nhất; nếu nhiều phương án đồng giá thì ưu tiên dùng "
            "ít xe lớn hơn."
        ),
        "requirement": (
            "Cho năm số nguyên dương N, A, P, B, Q với B < A. Hãy tìm số xe "
            "lớn x và số xe nhỏ y không âm sao cho x * A + y * B >= N với tổng "
            "chi phí x * P + y * Q nhỏ nhất (nếu cùng chi phí nhỏ nhất thì "
            "chọn x nhỏ nhất). In ra x, y và tổng chi phí."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương N, A, P, B, Q cách nhau bởi dấu cách.",
        "outputDesc": "In ra ba số nguyên cách nhau bởi dấu cách: số xe lớn, số xe nhỏ và tổng chi phí (nghìn đồng).",
        "constraints": "1 <= N <= 10^4; 1 <= B < A <= 60; 1 <= P, Q <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= B < A <= 30; 1 <= P, Q <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^4; 1 <= B < A <= 60; 1 <= P, Q <= 10^4.",
        ],
        "examples": [
            {
                "input": "75 30 900 15 500",
                "explanation": (
                    "Nếu thuê 0 xe lớn cần 5 xe nhỏ tốn 2500 nghìn; thuê 1 xe lớn và 3 xe nhỏ tốn 2400 nghìn. "
                    "Thuê 2 xe lớn và 1 xe nhỏ vừa đủ 75 chỗ với chi phí 1800 + 500 = 2300 nghìn, rẻ hơn cả thuê 3 xe lớn (2700 nghìn). "
                    "Phương án tối ưu là 2 xe lớn, 1 xe nhỏ, tổng 2300 nghìn đồng."
                ),
            },
            {
                "input": "50 25 800 10 300",
                "explanation": (
                    "Thuê 0 xe lớn và 5 xe nhỏ chở đủ 50 bạn với chi phí 5 * 300 = 1500 nghìn. "
                    "Các phương án dùng 1 xe lớn tốn 1700 nghìn còn dùng 2 xe lớn tốn 1600 nghìn, đều đắt hơn. "
                    "Do đó phương án tốt nhất là 0 xe lớn, 5 xe nhỏ và chi phí 1500."
                ),
            },
        ],
        "steps": [
            "Đọc năm số N, A, P, B, Q và tính số xe lớn tối đa cần xét là max_lon = (N + A - 1) // A.",
            "Duyệt số xe lớn x tăng dần từ 0 đến max_lon.",
            "Với mỗi x, tính số học sinh còn lại con = max(0, N - x * A), từ đó tính số xe nhỏ tối thiểu y = (con + B - 1) // B và chi phí x * P + y * Q.",
            "Chỉ cập nhật phương án tốt nhất khi chi phí mới nhỏ hơn hẳn chi phí nhỏ nhất hiện tại để tự động ưu tiên x ít hơn khi bằng giá.",
        ],
        "solution": (
            "# Duyệt số xe lớn tăng dần từ 0 và tính số xe nhỏ ít nhất tương ứng\n"
            "n, a, p, b, q = map(int, input().split())\n"
            "max_lon = (n + a - 1) // a\n"
            "tot_phi = -1\n"
            "tot_x = 0\n"
            "tot_y = 0\n"
            "for x in range(max_lon + 1):\n"
            "    con = n - x * a\n"
            "    if con <= 0:\n"
            "        y = 0\n"
            "    else:\n"
            "        y = (con + b - 1) // b\n"
            "    phi = x * p + y * q\n"
            "    if tot_phi == -1 or phi < tot_phi:\n"
            "        tot_phi = phi\n"
            "        tot_x = x\n"
            "        tot_y = y\n"
            "print(tot_x, tot_y, tot_phi)"
        ),
        "starterCode": (
            "n, a, p, b, q = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("75 30 900 15 500", 1),
            ("50 25 800 10 300", 1),
            ("60 30 600 15 300", 1),
            ("1 20 500 10 200", 1),
            ("1000 45 1200 16 450", 2),
            ("2500 50 1500 29 900", 2),
            ("4321 60 2000 24 800", 2),
            ("7777 55 1800 19 650", 2),
            ("9999 48 2500 17 850", 2),
            ("10000 60 10000 59 9999", 2),
        ],
    },

    # 19. TT050
    {
        "id": "TT050",
        "title": "Thời gian chạy máy kèm chu kỳ làm mát",
        "filename": "MAYCHAYNGHI.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Xưởng in nhãn vở phục vụ năm học mới tại phường Hòa Xuân vừa "
            "nhận đơn hàng sản xuất N bộ nhãn. Chiếc máy cắt tự động hoàn "
            "thành mỗi bộ nhãn trong đúng T phút. Để tránh quá nhiệt động cơ, "
            "cứ sau khi làm xong đủ K bộ nhãn liên tiếp thì máy bắt buộc phải "
            "tạm dừng R phút để làm mát rồi mới chạy tiếp. Riêng sau khi hoàn "
            "thành bộ nhãn thứ N cuối cùng, đơn hàng đã xong nên máy không cần "
            "tính thêm lượt nghỉ nữa. Hãy tính tổng thời gian hoàn thành đơn hàng."
        ),
        "requirement": (
            "Cho bốn số nguyên dương N, T, K và R. Máy làm mỗi sản phẩm mất T "
            "phút, cứ sau mỗi K sản phẩm phải nghỉ R phút (không nghỉ sau sản "
            "phẩm thứ N). Hãy tính tổng thời gian (phút) để làm xong N sản phẩm."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, T, K, R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là tổng thời gian (phút) hoàn thành N sản phẩm.",
        "constraints": "1 <= N <= 10^9; 1 <= T <= 10^4; 1 <= K, R <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 1 <= T <= 100; 1 <= K, R <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^9; 1 <= T <= 10^4; 1 <= K, R <= 10^6.",
        ],
        "examples": [
            {
                "input": "10 3 4 5",
                "explanation": (
                    "Thời gian cắt 10 bộ nhãn bằng 10 * 3 = 30 phút. "
                    "Máy phải nghỉ sau bộ thứ 4 và bộ thứ 8, gồm (10 - 1) // 4 = 2 lần nghỉ, tốn thêm 2 * 5 = 10 phút. "
                    "Tổng thời gian hoàn thành bằng 30 + 10 = 40 phút."
                ),
            },
            {
                "input": "12 2 4 5",
                "explanation": (
                    "Làm 12 bộ nhãn mất 12 * 2 = 24 phút. "
                    "Máy nghỉ sau bộ thứ 4 và thứ 8, còn sau bộ thứ 12 đã hoàn tất nên không nghỉ thêm, tức chỉ có (12 - 1) // 4 = 2 lần nghỉ. "
                    "Tổng cộng cần 24 + 2 * 5 = 34 phút."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương N, T, K, R.",
            "Tính tổng thời gian máy làm việc thực tế bằng N * T.",
            "Tính số lần máy phải nghỉ làm mát bằng (N - 1) // K để tự động loại trừ trường hợp sản phẩm cuối vừa tròn bội của K.",
            "Cộng thời gian làm việc với ((N - 1) // K) * R và in ra kết quả.",
        ],
        "solution": (
            "# Số lần nghỉ trước sản phẩm cuối cùng luôn bằng (N - 1) // K\n"
            "n, t, k, r = map(int, input().split())\n"
            "so_lan_nghi = (n - 1) // k\n"
            "tong_tg = n * t + so_lan_nghi * r\n"
            "print(tong_tg)"
        ),
        "starterCode": (
            "n, t, k, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 3 4 5", 1),
            ("12 2 4 5", 1),
            ("1 50 1 100", 1),
            ("100 10 100 500", 1),
            ("1000000000 10000 1 1000000", 2),
            ("1000000000 500 1000 300", 2),
            ("999999999 7777 12345 67890", 2),
            ("500000000 1 500000 999999", 2),
            ("123456789 4321 1000000 1000000", 2),
            ("800000000 9999 800000 123456", 2),
        ],
    },

    # 20. TT051
    {
        "id": "TT051",
        "title": "Mua vở tiết kiệm nhất với ba loại gói",
        "filename": "MUAVO3GOI.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đầu năm học mới, hội khuyến học phường Ngũ Hành Sơn cần mua ít "
            "nhất N quyển vở ô li để trao tặng học sinh có hoàn cảnh khó khăn. "
            "Nhà sách bán vở theo ba quy cách đóng gói: mua lẻ 1 quyển giá A "
            "đồng, mua lốc 6 quyển giá B đồng và mua nguyên thùng 24 quyển giá "
            "C đồng. Hội được phép mua dư thêm vài quyển nếu cách kết hợp đó "
            "giúp tổng hóa đơn thấp hơn. Hãy tìm số tiền ít nhất cần chi để có "
            "đủ ít nhất N quyển vở."
        ),
        "requirement": (
            "Cho bốn số nguyên dương N, A, B, C tương ứng là số quyển vở tối "
            "thiểu cần mua và giá bán của 1 quyển, 1 lốc 6 quyển và 1 thùng "
            "24 quyển. Hãy tìm tổng chi phí nhỏ nhất để mua được ít nhất N quyển."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên là số tiền ít nhất để mua đủ ít nhất N quyển vở.",
        "constraints": "1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 200; 1 <= A, B, C <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= A, B, C <= 10^6.",
        ],
        "examples": [
            {
                "input": "30 10 50 180",
                "explanation": (
                    "Mua 1 thùng 24 quyển giá 180 đồng và 1 lốc 6 quyển giá 50 đồng thu được vừa đúng 30 quyển. "
                    "Mọi cách mua lẻ hay chia sang 5 lốc (250 đồng) đều đắt hơn. "
                    "Chi phí ít nhất là 180 + 50 = 230 đồng."
                ),
            },
            {
                "input": "23 12 60 200",
                "explanation": (
                    "Nếu mua vừa đủ 23 quyển gồm 3 lốc và 5 quyển lẻ thì tốn 3 * 60 + 5 * 12 = 240 đồng. "
                    "Nếu mua hẳn 1 thùng 24 quyển dù dư 1 quyển nhưng chỉ hết 200 đồng. "
                    "Do đó phương án tiết kiệm nhất là 200 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số N, A, B, C rồi quy đổi đơn giá rẻ nhất cho từng cụm chuẩn: gia_6 = min(B, 6 * A) và gia_24 = min(C, 4 * gia_6).",
            "Chia N thành phần nguyên so_thung = N // 24 và phần dư du = N % 24; phần nguyên luôn mua với chi phí so_thung * gia_24.",
            "Với phần dư du > 0, so sánh ba cách phủ đủ phần dư: mua (du // 6) cụm 6 cộng (du % 6) quyển lẻ, làm tròn lên ((du + 5) // 6) cụm 6, hoặc mua hẳn 1 cụm 24.",
            "Cộng chi phí phần nguyên với giá trị nhỏ nhất của ba cách phần dư rồi in ra.",
        ],
        "solution": (
            "# Quy đổi giá rẻ nhất cho cụm 6 và cụm 24, sau đó tối ưu phần dư\n"
            "n, a, b, c = map(int, input().split())\n"
            "gia_6 = min(b, 6 * a)\n"
            "gia_24 = min(c, 4 * gia_6)\n"
            "so_thung = n // 24\n"
            "du = n % 24\n"
            "tien = so_thung * gia_24\n"
            "if du > 0:\n"
            "    cach1 = (du // 6) * gia_6 + (du % 6) * a\n"
            "    cach2 = ((du + 5) // 6) * gia_6\n"
            "    cach3 = gia_24\n"
            "    tien += min(cach1, cach2, cach3)\n"
            "print(tien)"
        ),
        "starterCode": (
            "n, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("30 10 50 180", 1),
            ("23 12 60 200", 1),
            ("5 10 40 300", 1),
            ("19 10 70 300", 1),
            ("1000000000000 100 550 2000", 2),
            ("999999999999 50 400 1500", 2),
            ("123456789017 1000 4000 18000", 2),
            ("987654321005 1000000 1000000 1000000", 2),
            ("500000000019 300 1500 5000", 2),
            ("777777777777 10 100 1000", 2),
        ],
    },

    # 21. TT052
    {
        "id": "TT052",
        "title": "Chia quỹ khuyến học kèm mức thưởng thêm",
        "filename": "HOCBONGD.PY",
        "difficulty": "hard",
        "category": "thuc-te",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Hội cựu học sinh xã Hòa Tiến quyên góp được quỹ khuyến học tổng "
            "cộng S đồng để trao tặng cho N bạn học sinh vượt khó trong dịp "
            "tổng kết năm học. Theo tiêu chí bình xét, mỗi học sinh đều nhận "
            "một suất cơ bản chung bằng X đồng (X là số nguyên không âm lớn "
            "nhất có thể), riêng K bạn đạt danh hiệu xuất sắc được nhận thêm "
            "D đồng mỗi bạn so với mức cơ bản. Hãy tính mức cơ bản X tối đa "
            "và số tiền còn dư lại của quỹ sau khi trao học bổng."
        ),
        "requirement": (
            "Cho bốn số nguyên dương S, N, K và D thỏa mãn K <= N và S >= K * D. "
            "Tìm số nguyên không âm X lớn nhất sao cho N * X + K * D <= S, "
            "đồng thời tính phần tiền dư S - (N * X + K * D)."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương S, N, K, D cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách: mức cơ bản tối đa X và số tiền dư của quỹ.",
        "constraints": "1 <= K <= N <= 10^6; 1 <= D <= 10^6; 1 <= S <= 10^12. Đảm bảo S >= K * D.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= N <= 100; 1 <= D <= 1 000; 1 <= S <= 10^5. Đảm bảo S >= K * D.",
            "Subtest 2 (60%): 1 <= K <= N <= 10^6; 1 <= D <= 10^6; 1 <= S <= 10^12. Đảm bảo S >= K * D.",
        ],
        "examples": [
            {
                "input": "500000 10 3 20000",
                "explanation": (
                    "Trước tiên trích riêng phần thưởng thêm cho 3 bạn xuất sắc hết 3 * 20000 = 60000 đồng. "
                    "Số tiền còn lại là 500000 - 60000 = 440000 đồng đem chia đều cho cả 10 bạn, mỗi bạn nhận 44000 đồng và dư 0 đồng. "
                    "Hai giá trị cần tìm là 44000 và 0."
                ),
            },
            {
                "input": "400000 7 2 30000",
                "explanation": (
                    "Phần thưởng thêm cho 2 bạn xuất sắc là 2 * 30000 = 60000 đồng, quỹ còn lại 340000 đồng. "
                    "Chia nguyên 340000 cho 7 được mức cơ bản tối đa X = 48571 đồng và số tiền dư là 340000 % 7 = 3 đồng."
                ),
            },
        ],
        "steps": [
            "Đọc bốn số nguyên dương S, N, K, D.",
            "Trừ trước phần tiền thưởng thêm cho K bạn xuất sắc: con_lai = S - K * D.",
            "Chia đều phần con_lai cho N học sinh bằng phép chia nguyên x = con_lai // N và lấy phần dư du = con_lai % N.",
            "In hai số x và du cách nhau bởi dấu cách.",
        ],
        "solution": (
            "# Trích trước phần thưởng thêm K * D rồi chia đều phần còn lại cho N bạn\n"
            "s, n, k, d = map(int, input().split())\n"
            "phan_thuong = k * d\n"
            "con_lai = s - phan_thuong\n"
            "muc_co_ban = con_lai // n\n"
            "tien_du = con_lai - muc_co_ban * n\n"
            "print(muc_co_ban, tien_du)"
        ),
        "starterCode": (
            "s, n, k, d = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("50000 10 5 1000", 1),
            ("85000 7 3 500", 1),
            ("10000 20 10 1000", 1),
            ("99999 99 50 900", 1),
            ("500000 10 3 20000", 2),
            ("400000 7 2 30000", 2),
            ("1000000000000 1000000 1000000 1000000", 2),
            ("1000000000000 999983 123456 654321", 2),
            ("750000000000 500000 250000 800000", 2),
            ("987654321098 1000000 1 999999", 2),
        ],
    },

    # ==================== NHÓM TOI-UU (7 BÀI) ====================

    # 22. TU046
    {
        "id": "TU046",
        "title": "Tổng ba điểm thưởng lớn nhất",
        "filename": "TONG3LONNHAT.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong tuần lễ đọc sách ở Trường Tiểu học Huỳnh Ngọc Huệ, phường Hải "
            "Châu, bạn Tường Vy tham gia N trạm trò chơi đố vui và ghi được "
            "số điểm thưởng tương ứng trên từng phiếu. Theo thể lệ bốc thăm "
            "vòng chung kết, mỗi thí sinh được chọn ra đúng 3 phiếu ở 3 trạm "
            "khác nhau để cộng điểm quy đổi huy hiệu vàng. Tường Vy muốn biết "
            "tổng điểm lớn nhất có thể đạt được từ bộ ba phiếu của mình."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N (N >= 3). "
            "Hãy tìm tổng lớn nhất của ba phần tử nằm ở ba vị trí khác nhau "
            "trong dãy."
        ),
        "inputDesc": (
            "Dòng đầu chứa số nguyên dương N. "
            "Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra một số nguyên là tổng lớn nhất của ba phần tử khác vị trí.",
        "constraints": "3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n4 9 2 7 6",
                "explanation": (
                    "Ba giá trị lớn nhất trong dãy gồm 9, 7 và 6 nằm ở ba vị trí riêng biệt. "
                    "Cộng ba số này lại ta thu được 9 + 7 + 6 = 22. "
                    "Không có bộ ba phần tử nào cho tổng lớn hơn 22."
                ),
            },
            {
                "input": "6\n10 5 10 3 8 4",
                "explanation": (
                    "Hai số 10 nằm ở hai vị trí khác nhau nên đều được phép chọn cùng lúc, kèm theo số lớn thứ ba là 8. "
                    "Tổng điểm lớn nhất đạt được bằng 10 + 10 + 8 = 28."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N và dãy số nguyên dương a.",
            "Khởi tạo ba biến max1, max2, max3 bằng 0 để lưu ba giá trị lớn nhất tìm thấy trong một lượt duyệt.",
            "Với mỗi phần tử x trong dãy, so sánh x lần lượt với max1, max2, max3 và đẩy lùi các giá trị nhỏ hơn xuống đúng thứ bậc.",
            "Kết thúc vòng lặp, in ra tổng max1 + max2 + max3.",
        ],
        "solution": (
            "# Duyệt một lượt duy trì 3 giá trị lớn nhất trong O(N)\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "m1 = 0\n"
            "m2 = 0\n"
            "m3 = 0\n"
            "for x in a:\n"
            "    if x >= m1:\n"
            "        m3 = m2\n"
            "        m2 = m1\n"
            "        m1 = x\n"
            "    elif x >= m2:\n"
            "        m3 = m2\n"
            "        m2 = x\n"
            "    elif x > m3:\n"
            "        m3 = x\n"
            "print(m1 + m2 + m3)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n4 9 2 7 6", 1),
            ("6\n10 5 10 3 8 4", 1),
            ("3\n100 200 300", 1),
            ("8\n50 50 50 50 50 50 50 50", 1),
            ("200\n" + " ".join(str((i * 137 + 29) % 100000 + 1) for i in range(200)), 2),
            ("500\n" + " ".join(str(1000000 - (i % 7) * 1000) for i in range(500)), 2),
            ("800\n" + " ".join(str((i * 997 + 13) % 1000000 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str(i + 1) for i in range(1000)), 2),
            ("1200\n" + " ".join(str(1000000) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 409 + 71) % 999983 + 1) for i in range(1500)), 2),
        ],
    },

    # 23. TU047
    {
        "id": "TU047",
        "title": "Độ chênh lệch nhỏ nhất và lớn nhất giữa hai cây",
        "filename": "CHENHMINMAX.PY",
        "difficulty": "easy",
        "category": "toi-uu",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Chiều thứ bảy, nhóm học sinh Trường Tiểu học Huỳnh Ngọc Huệ, "
            "phường Liên Chiểu đo chiều cao của N cây hoa giấy mới trồng dọc "
            "bờ kè công viên. Bạn Bảo Long ghi lại toàn bộ N số đo tính theo "
            "xăng-ti-mét để lập báo cáo theo dõi tốc độ sinh trưởng. Cô giáo "
            "hướng dẫn Bảo Long tìm ra độ chênh lệch chiều cao nhỏ nhất giữa "
            "hai cây bất kỳ và độ chênh lệch lớn nhất giữa hai cây bất kỳ "
            "trong hàng cây đó."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N (N >= 2). "
            "Hãy tìm giá trị nhỏ nhất và giá trị lớn nhất của hiệu |a_i - a_j| "
            "với mọi cặp chỉ số khác nhau i != j."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "Dòng thứ hai ghi N số nguyên dương cách nhau bởi dấu cách."
        ),
        "outputDesc": "In ra hai số nguyên cách nhau bởi dấu cách: hiệu nhỏ nhất và hiệu lớn nhất.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        ],
        "examples": [
            {
                "input": "5\n12 4 19 8 15",
                "explanation": (
                    "Sắp xếp dãy tăng dần ta có 4, 8, 12, 15 và 19. "
                    "Hiệu giữa các cặp số liên tiếp lần lượt là 4, 4, 3 và 4 nên hiệu nhỏ nhất bằng 3. "
                    "Hiệu lớn nhất nằm giữa số lớn nhất và số nhỏ nhất: 19 - 4 = 15."
                ),
            },
            {
                "input": "4\n25 10 31 18",
                "explanation": (
                    "Sau khi sắp xếp tăng dần dãy trở thành 10, 18, 25 và 31. "
                    "Hai số gần nhau nhất là 25 và 31 có hiệu bằng 6, còn hai số xa nhau nhất là 10 và 31 có hiệu bằng 21."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N và danh sách N số nguyên dương a.",
            "Sắp xếp danh sách a theo thứ tự không giảm.",
            "Hiệu lớn nhất chính là a[N - 1] - a[0]; hiệu nhỏ nhất chắc chắn rơi vào hai phần tử đứng kề nhau sau khi sắp xếp.",
            "Duyệt chỉ số i từ 0 đến N - 2 để lấy giá trị nhỏ nhất của a[i + 1] - a[i], sau đó in hiệu nhỏ nhất và hiệu lớn nhất.",
        ],
        "solution": (
            "# Sắp xếp tăng dần để lấy hiệu lớn nhất ở hai đầu và hiệu nhỏ nhất ở hai phần tử kề nhau\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "hieu_lon = a[n - 1] - a[0]\n"
            "hieu_nho = a[1] - a[0]\n"
            "for i in range(1, n - 1):\n"
            "    chenh = a[i + 1] - a[i]\n"
            "    if chenh < hieu_nho:\n"
            "        hieu_nho = chenh\n"
            "print(hieu_nho, hieu_lon)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n12 4 19 8 15", 1),
            ("4\n25 10 31 18", 1),
            ("2\n100 100", 1),
            ("6\n5 100 50 50 20 80", 1),
            ("200\n" + " ".join(str((i * 197 + 17) % 100000 + 1) for i in range(200)), 2),
            ("500\n" + " ".join(str(i * 13 + 7) for i in range(500)), 2),
            ("800\n" + " ".join(str((i * 1009 + 33) % 999999 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str(1000000 - i * 5) for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 353 + 11) % 500000 + 1) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 733 + 5) % 1000000 + 1) for i in range(1500)), 2),
        ],
    },

    # 24. TU048
    {
        "id": "TU048",
        "title": "Mua nhiều quà nhất với một phiếu giảm nửa giá",
        "filename": "MUAGIAMMOTMON.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Nhân dịp ngày Nhà giáo Việt Nam, lớp 4B Trường Tiểu học Huỳnh Ngọc Huệ "
            "Khiêm, phường Thanh Khê gom quỹ được M nghìn đồng để mua quà lưu "
            "niệm ở hội chợ thủ công. Gian hàng trưng bày N món quà khác nhau "
            "có giá bán lần lượt là a_i nghìn đồng. Lớp lại may mắn nhận được "
            "một phiếu ưu đãi giảm nửa giá (làm tròn xuống phần nguyên a_i // 2) "
            "áp dụng cho đúng một món quà tùy chọn. Hãy giúp lớp tìm số lượng "
            "món quà tối đa có thể mua được."
        ),
        "requirement": (
            "Cho N món quà có giá nguyên dương a_1, ..., a_N và số tiền M. "
            "Bạn có 1 phiếu giảm giá cho phép mua một món bất kỳ với giá "
            "a_i // 2 thay vì a_i. Hãy tìm số lượng món quà nhiều nhất có thể "
            "mua sao cho tổng tiền không vượt quá M."
        ),
        "inputDesc": (
            "Dòng đầu chứa hai số nguyên dương N và M. "
            "Dòng thứ hai chứa N số nguyên dương a_1, ..., a_N."
        ),
        "outputDesc": "In ra một số nguyên là số món quà nhiều nhất có thể mua được.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i, M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i, M <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i, M <= 10^6.",
        ],
        "examples": [
            {
                "input": "4 20\n10 6 14 8",
                "explanation": (
                    "Sắp xếp giá quà tăng dần thành 6, 8, 10 và 14. "
                    "Chọn 3 món rẻ nhất và dùng phiếu giảm giá cho món đắt nhất trong nhóm là 10 thì tổng tiền là 6 + 8 + 5 = 19 <= 20. "
                    "Nếu muốn mua cả 4 món thì tốn ít nhất 6 + 8 + 10 + 7 = 31 > 20, nên mua được tối đa 3 món."
                ),
            },
            {
                "input": "5 28\n9 12 4 7 16",
                "explanation": (
                    "Các mức giá tăng dần lần lượt là 4, 7, 9, 12 và 16. "
                    "Với 4 món đầu và giảm giá cho món giá 12, số tiền cần trả bằng 4 + 7 + 9 + 6 = 26 <= 28. "
                    "Mua đủ 5 món đòi hỏi ít nhất 4 + 7 + 9 + 12 + 8 = 40 > 28 nên đáp án bằng 4."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và sắp xếp danh sách giá quà a theo thứ tự tăng dần.",
            "Nhận xét rằng để mua được k món với chi phí thấp nhất, ta luôn chọn k món rẻ nhất đầu dãy và áp phiếu giảm nửa giá cho món đắt nhất trong k món đó là a[k - 1].",
            "Duyệt chỉ số i từ 0 đến N - 1, duy trì tổng gốc tong của i món đứng trước; nếu tong + a[i] // 2 <= M thì cập nhật kết quả bằng i + 1.",
            "Cộng a[i] vào tong sau mỗi bước và in kết quả lớn nhất tìm được.",
        ],
        "solution": (
            "# Sắp xếp giá tăng dần: mua k món rẻ nhất luôn tối ưu khi giảm giá món thứ k\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "tong = 0\n"
            "kq = 0\n"
            "for i in range(n):\n"
            "    if tong + a[i] // 2 <= m:\n"
            "        kq = i + 1\n"
            "    tong += a[i]\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4 20\n10 6 14 8", 1),
            ("5 28\n9 12 4 7 16", 1),
            ("3 2\n10 20 30", 1),
            ("5 100\n20 20 20 20 40", 1),
            ("200 50000\n" + " ".join(str((i * 73 + 19) % 2000 + 1) for i in range(200)), 2),
            ("500 100000\n" + " ".join(str((i * 151 + 7) % 5000 + 1) for i in range(500)), 2),
            ("800 500000\n" + " ".join(str((i * 211 + 31) % 10000 + 1) for i in range(800)), 2),
            ("1000 1000000\n" + " ".join(str((i * 307 + 11) % 20000 + 1) for i in range(1000)), 2),
            ("1200 300000\n" + " ".join(str((i * 59 + 3) % 3000 + 1) for i in range(1200)), 2),
            ("1500 999999\n" + " ".join(str((i * 401 + 23) % 15000 + 1) for i in range(1500)), 2),
        ],
    },

    # 25. TU049
    {
        "id": "TU049",
        "title": "Chia hàng kiện sách thành ít chuyến vận chuyển nhất",
        "filename": "CHIADOANM.PY",
        "difficulty": "medium",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Thư viện Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê cần chuyển N thùng "
            "sách giáo khoa xếp thành một hàng dài vào kho mới theo đúng thứ "
            "tự từ thùng đầu tiên đến thùng cuối cùng. Thùng thứ i nặng a_i "
            "ki-lô-gam, còn chiếc xe đẩy tay mỗi chuyến chỉ chở được tổng khối "
            "lượng tối đa M ki-lô-gam. Bác bảo vệ muốn gom các thùng liên tiếp "
            "vào từng chuyến sao cho tổng số chuyến đẩy xe là ít nhất. Hãy "
            "tính số chuyến vận chuyển tối thiểu cần thực hiện."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, ..., a_N và số nguyên dương M "
            "(mọi a_i <= M). Hãy chia dãy thành ít đoạn liên tiếp nhất sao "
            "cho tổng các phần tử trong mỗi đoạn không vượt quá M."
        ),
        "inputDesc": (
            "Dòng đầu ghi hai số nguyên dương N và M. "
            "Dòng thứ hai ghi N số nguyên dương a_1, ..., a_N."
        ),
        "outputDesc": "In ra một số nguyên là số đoạn liên tiếp ít nhất có thể chia được.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= M <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= M <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= M <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 10\n4 3 5 2 6 4",
                "explanation": (
                    "Đoạn 1 gom 4 + 3 = 7 (thêm 5 sẽ thành 12 > 10 nên phải ngắt). "
                    "Đoạn 2 gom 5 + 2 = 7 (thêm 6 vượt 10), và đoạn 3 gom hai số cuối 6 + 4 = 10. "
                    "Như vậy cần tối thiểu 3 đoạn liên tiếp."
                ),
            },
            {
                "input": "7 8\n5 4 2 3 6 1 5",
                "explanation": (
                    "Tham lam gom tối đa từng đoạn từ trái sang phải ta được các đoạn [5], [4, 2], [3], [6, 1] và [5]. "
                    "Mỗi đoạn đều có tổng không quá 8 và không thể ghép hai đoạn kề nhau nào lại. "
                    "Tổng số đoạn ít nhất bằng 5."
                ),
            },
        ],
        "steps": [
            "Đọc N, M và danh sách N số nguyên dương a.",
            "Khởi tạo số đoạn so_doan = 1 và tổng đoạn hiện tại tong_doan = 0.",
            "Duyệt từng phần tử x trong dãy: nếu tong_doan + x <= M thì cộng x vào tong_doan, ngược lại mở đoạn mới bằng cách tăng so_doan thêm 1 và gán tong_doan = x.",
            "Kết thúc vòng lặp, in giá trị so_doan.",
        ],
        "solution": (
            "# Tham lam gom nhiều phần tử liên tiếp nhất vào mỗi đoạn không vượt quá M\n"
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "so_doan = 1\n"
            "tong_doan = 0\n"
            "for x in a:\n"
            "    if tong_doan + x <= m:\n"
            "        tong_doan += x\n"
            "    else:\n"
            "        so_doan += 1\n"
            "        tong_doan = x\n"
            "print(so_doan)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 10\n4 3 5 2 6 4", 1),
            ("7 8\n5 4 2 3 6 1 5", 1),
            ("1 50\n50", 1),
            ("5 100\n10 20 30 20 20", 1),
            ("200 1000\n" + " ".join(str((i * 37 + 13) % 500 + 1) for i in range(200)), 2),
            ("500 5000\n" + " ".join(str((i * 193 + 7) % 2500 + 1) for i in range(500)), 2),
            ("800 10000\n" + " ".join(str((i * 401 + 29) % 9000 + 1) for i in range(800)), 2),
            ("1000 50000\n" + " ".join(str((i * 709 + 11) % 20000 + 1) for i in range(1000)), 2),
            ("1200 1000000\n" + " ".join(str(500001) for i in range(1200)), 2),
            ("1500 25000\n" + " ".join(str((i * 271 + 43) % 10000 + 1) for i in range(1500)), 2),
        ],
    },

    # 26. TU050
    {
        "id": "TU050",
        "title": "San bằng chiều cao các cột gạch xếp hình",
        "filename": "SANBANGTRUNGVI.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong góc sáng tạo của lớp 5D Trường Tiểu học Huỳnh Ngọc Huệ, phường Sơn "
            "Trà, bạn Minh Nhật xếp N cột gạch đồ chơi đứng cạnh nhau với độ "
            "cao lần lượt là a_1, a_2, ..., a_N viên. Để đặt một tấm bảng gỗ "
            "phẳng lên phía trên làm mô hình sân khấu, tất cả các cột gạch bắt "
            "buộc phải cao bằng nhau. Mỗi thao tác, Minh Nhật có thể đặt thêm "
            "1 viên hoặc nhấc bớt 1 viên ở một cột bất kỳ. Hãy tìm tổng số "
            "thao tác ít nhất để san bằng toàn bộ N cột."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương a_1, ..., a_N. Mỗi thao tác cho phép "
            "tăng hoặc giảm một phần tử bất kỳ đi 1 đơn vị. Hãy tìm tổng số "
            "thao tác nhỏ nhất để tất cả phần tử trong dãy có giá trị bằng nhau."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "Dòng thứ hai ghi N số nguyên dương a_1, ..., a_N."
        ),
        "outputDesc": "In ra một số nguyên là tổng số thao tác ít nhất cần thực hiện.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n2 9 4 7 5",
                "explanation": (
                    "Sắp xếp dãy tăng dần thành 2, 4, 5, 7 và 9, phần tử trung vị nằm giữa là 5. "
                    "Đưa mọi cột về độ cao 5 tốn |2-5| + |4-5| + |5-5| + |7-5| + |9-5| = 3 + 1 + 0 + 2 + 4 = 10 thao tác."
                ),
            },
            {
                "input": "4\n10 3 6 15",
                "explanation": (
                    "Dãy sau khi sắp xếp là 3, 6, 10 và 15; chọn độ cao đích bằng trung vị 10 (hoặc bất kỳ số nào từ 6 đến 10). "
                    "Tổng độ lệch bằng |3-10| + |6-10| + |10-10| + |15-10| = 7 + 4 + 0 + 5 = 16 thao tác."
                ),
            },
        ],
        "steps": [
            "Đọc số cột N và danh sách độ cao a.",
            "Sắp xếp danh sách a theo thứ tự không giảm.",
            "Chọn độ cao đích tối ưu là phần tử trung vị muc = a[N // 2].",
            "Tính tổng các khoảng cách |x - muc| với mọi phần tử x trong a và in kết quả.",
        ],
        "solution": (
            "# Độ cao tối ưu luôn là trung vị của dãy sau khi sắp xếp\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "a.sort()\n"
            "trung_vi = a[n // 2]\n"
            "tong = 0\n"
            "for x in a:\n"
            "    tong += abs(x - trung_vi)\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2 9 4 7 5", 1),
            ("4\n10 3 6 15", 1),
            ("1\n500", 1),
            ("6\n20 20 20 20 20 20", 1),
            ("200\n" + " ".join(str((i * 123457 + 89) % 1000000000 + 1) for i in range(200)), 2),
            ("500\n" + " ".join(str(1000000000 if i % 2 == 0 else 1) for i in range(500)), 2),
            ("751\n" + " ".join(str((i * 987653 + 17) % 1000000000 + 1) for i in range(751)), 2),
            ("1000\n" + " ".join(str((i + 1) * 1000000) for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 456791 + 31) % 500000000 + 1) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 654323 + 7) % 1000000000 + 1) for i in range(1500)), 2),
        ],
    },

    # 27. TU051
    {
        "id": "TU051",
        "title": "Ghép đôi giày thể thao ít chênh cỡ nhất",
        "filename": "GHEPDOIGIAY.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Đội đồng diễn thể dục của Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê "
            "có N học sinh với số đo cỡ chân lần lượt là a_1, ..., a_N. Phòng "
            "thiết bị hiện có sẵn đúng N đôi giày thể thao mang các kích cỡ "
            "b_1, ..., b_N. Để mọi thành viên đều chạy nhảy thoải mái nhất, "
            "thầy huấn luyện muốn ghép mỗi bạn với đúng một đôi giày sao cho "
            "tổng độ lệch tuyệt đối giữa cỡ chân và cỡ giày của cả đội đạt "
            "giá trị nhỏ nhất. Hãy tính tổng độ lệch nhỏ nhất đó."
        ),
        "requirement": (
            "Cho hai dãy gồm N số nguyên dương a_1, ..., a_N và b_1, ..., b_N. "
            "Hãy ghép 1-1 mỗi phần tử của dãy a với đúng một phần tử của dãy b "
            "sao cho tổng các hiệu tuyệt đối |a_i - b_j| là nhỏ nhất."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "Dòng thứ hai ghi N số nguyên dương a_1, ..., a_N. "
            "Dòng thứ ba ghi N số nguyên dương b_1, ..., b_N."
        ),
        "outputDesc": "In ra một số nguyên là tổng độ lệch nhỏ nhất sau khi ghép đôi.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i, b_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 100; 1 <= a_i, b_i <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i, b_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "4\n32 35 30 38\n34 31 37 33",
                "explanation": (
                    "Sắp xếp hai dãy tăng dần ta có cỡ chân [30, 32, 35, 38] và cỡ giày [31, 33, 34, 37]. "
                    "Ghép lần lượt theo từng vị trí tạo ra bốn độ lệch đều bằng 1: |30-31|, |32-33|, |35-34| và |38-37|. "
                    "Tổng độ lệch nhỏ nhất bằng 4."
                ),
            },
            {
                "input": "3\n40 28 35\n31 44 33",
                "explanation": (
                    "Sau khi sắp xếp tăng dần, dãy a là [28, 35, 40] và dãy b là [31, 33, 44]. "
                    "Ghép tương ứng từng cặp cho tổng độ lệch là |28-31| + |35-33| + |40-44| = 3 + 2 + 4 = 9."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N cùng hai danh sách a và b.",
            "Sắp xếp cả hai danh sách a và b theo thứ tự tăng dần.",
            "Nhận xét rằng ghép phần tử nhỏ thứ i của a với phần tử nhỏ thứ i của b luôn cho tổng độ lệch tối thiểu.",
            "Duyệt chỉ số i từ 0 đến N - 1, cộng dồn abs(a[i] - b[i]) rồi in tổng thu được.",
        ],
        "solution": (
            "# Sắp xếp cả hai dãy tăng dần rồi ghép tương ứng từng vị trí\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "a.sort()\n"
            "b.sort()\n"
            "tong = 0\n"
            "for i in range(n):\n"
            "    tong += abs(a[i] - b[i])\n"
            "print(tong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "b = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("4\n32 35 30 38\n34 31 37 33", 1),
            ("3\n40 28 35\n31 44 33", 1),
            ("1\n36\n36", 1),
            ("5\n10 20 30 40 50\n50 40 30 20 10", 1),
            (
                "200\n"
                + " ".join(str((i * 135791 + 11) % 1000000000 + 1) for i in range(200))
                + "\n"
                + " ".join(str((i * 246813 + 29) % 1000000000 + 1) for i in range(200)),
                2,
            ),
            (
                "500\n"
                + " ".join(str(1000000000 - i * 1000) for i in range(500))
                + "\n"
                + " ".join(str(1 + i * 1000) for i in range(500)),
                2,
            ),
            (
                "700\n"
                + " ".join(str((i * 777767 + 5) % 1000000000 + 1) for i in range(700))
                + "\n"
                + " ".join(str((i * 555557 + 19) % 1000000000 + 1) for i in range(700)),
                2,
            ),
            (
                "1000\n"
                + " ".join(str(1000000000) for i in range(1000))
                + "\n"
                + " ".join(str(1) for i in range(1000)),
                2,
            ),
            (
                "1200\n"
                + " ".join(str((i * 314159 + 7) % 800000000 + 1) for i in range(1200))
                + "\n"
                + " ".join(str((i * 271829 + 13) % 800000000 + 1) for i in range(1200)),
                2,
            ),
            (
                "1500\n"
                + " ".join(str((i * 999983 + 1) % 1000000000 + 1) for i in range(1500))
                + "\n"
                + " ".join(str((i * 999979 + 2) % 1000000000 + 1) for i in range(1500)),
                2,
            ),
        ],
    },

    # 28. TU052
    {
        "id": "TU052",
        "title": "Chọn chậu hoa không đứng kề nhau giá trị nhất",
        "filename": "CHONKHONGKENHAU.PY",
        "difficulty": "hard",
        "category": "toi-uu",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Dọc hàng rào vườn Trường Tiểu học Huỳnh Ngọc Huệ, phường Thanh Khê có xếp một "
            "hàng thẳng gồm N chậu hoa cúc mâm xôi đánh số từ 1 đến N, chậu "
            "thứ i có số bông đẹp là a_i. Chuẩn bị cho lễ đón khách, thầy tổng "
            "phụ trách muốn mang một số chậu lên trang trí lễ đài nhưng phải "
            "giữ nguyên nét xanh mát của hàng rào nên không được lấy hai chậu "
            "đứng ngay cạnh nhau. Hãy tính tổng số bông hoa lớn nhất có thể "
            "chọn được."
        ),
        "requirement": (
            "Cho dãy gồm N số nguyên dương a_1, a_2, ..., a_N. Hãy chọn một "
            "tập con các phần tử sao cho không có hai phần tử nào đứng kề nhau "
            "trong dãy và tổng giá trị của chúng là lớn nhất."
        ),
        "inputDesc": (
            "Dòng đầu ghi số nguyên dương N. "
            "Dòng thứ hai ghi N số nguyên dương a_1, ..., a_N."
        ),
        "outputDesc": "In ra một số nguyên là tổng giá trị lớn nhất chọn được.",
        "constraints": "1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 20; 1 <= a_i <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^5; 1 <= a_i <= 10^9.",
        ],
        "examples": [
            {
                "input": "5\n6 2 9 4 7",
                "explanation": (
                    "Chọn các chậu ở vị trí 1, 3 và 5 có giá trị lần lượt là 6, 9 và 7; không có hai chậu nào kề nhau. "
                    "Tổng thu được bằng 6 + 9 + 7 = 22, là giá trị lớn nhất có thể."
                ),
            },
            {
                "input": "6\n5 12 4 9 15 3",
                "explanation": (
                    "Nếu chọn chậu 2 (12) và chậu 5 (15) thì hai chậu cách nhau và cho tổng 12 + 15 = 27. "
                    "Các cách chọn ba chậu như 5 + 4 + 15 = 24 hay 12 + 9 + 3 = 24 đều nhỏ hơn 27. "
                    "Tổng giá trị lớn nhất đạt được là 27."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng N và dãy giá trị các chậu hoa a.",
            "Dùng quy hoạch động với hai biến: truoc2 là tổng lớn nhất xét tới vị trí i - 2, truoc1 là tổng lớn nhất xét tới vị trí i - 1 (khởi tạo cả hai bằng 0).",
            "Với mỗi chậu hoa có giá trị x, ta hoặc bỏ qua nó (giữ truoc1), hoặc chọn nó kết hợp với truoc2 (được truoc2 + x), lấy giá trị lớn hơn làm trạng thái mới.",
            "Cập nhật truoc2 = truoc1 và truoc1 = moi sau mỗi bước; kết thúc vòng lặp in truoc1.",
        ],
        "solution": (
            "# Quy hoạch động hai biến O(N) chọn hoặc bỏ từng phần tử\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "truoc2 = 0\n"
            "truoc1 = 0\n"
            "for x in a:\n"
            "    moi = truoc1\n"
            "    if truoc2 + x > moi:\n"
            "        moi = truoc2 + x\n"
            "    truoc2 = truoc1\n"
            "    truoc1 = moi\n"
            "print(truoc1)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n6 2 9 4 7", 1),
            ("6\n5 12 4 9 15 3", 1),
            ("1\n999", 1),
            ("15\n" + " ".join(str((i * 19 + 7) % 100 + 1) for i in range(15)), 1),
            ("200\n" + " ".join(str((i * 123457 + 13) % 1000000000 + 1) for i in range(200)), 2),
            ("500\n" + " ".join(str(1000000000) for i in range(500)), 2),
            ("800\n" + " ".join(str((i * 765431 + 29) % 1000000000 + 1) for i in range(800)), 2),
            ("1000\n" + " ".join(str((i + 1) * 1000000) for i in range(1000)), 2),
            ("1200\n" + " ".join(str((i * 543217 + 7) % 999999999 + 1) for i in range(1200)), 2),
            ("1500\n" + " ".join(str((i * 333337 + 11) % 1000000000 + 1) for i in range(1500)), 2),
        ],
    },
]
