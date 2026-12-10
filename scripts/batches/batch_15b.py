# -*- coding: utf-8 -*-
"""
Đợt 15b: 30 bài gốc mới của ngân hàng Tin học trẻ Bảng A (Python)
Phủ 4 nhóm: day-so (DS089–DS095), chu-ky (CK089–CK095),
thoi-gian (TG088–TG095), dem-to-hop (DT088–DT095).
"""

PROBLEMS = [
    # ------------------------------------------------------------------
    # NHÓM DAY-SO (7 bài: DS089 - DS095)
    # ------------------------------------------------------------------

    # 1. DS089
    {
        "id": "DS089",
        "title": "Dãy nhân đôi cộng hằng số và tổng N số hạng",
        "filename": "SOHANGTANGNHAN.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong phòng thí nghiệm sinh học của Trường Tiểu học Huỳnh Ngọc Huệ, nhóm học sinh "
            "theo dõi mô hình tăng trưởng số chồi mầm trong chậu thủy canh qua N tuần. Tuần đầu "
            "tiên có A chồi mầm; từ tuần thứ hai trở đi, số chồi ở mỗi tuần mới luôn bằng hai lần "
            "số chồi tuần liền trước cộng thêm B chồi cấy bổ sung. Nhóm bạn muốn biết số chồi ở "
            "tuần thứ N và tổng số chồi ghi chép được suốt cả N tuần là bao nhiêu?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B và N. Xét dãy số xác định bởi u_1 = A và u_i = 2 * u_{i-1} + B "
            "với mọi i >= 2. Tính u_N và tổng S = u_1 + u_2 + ... + u_N."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, N cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là u_N và tổng N số hạng đầu tiên.",
        "constraints": "1 <= A, B <= 50; 2 <= N <= 25.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 20; 2 <= N <= 10.",
            "Subtest 2 (60%): 1 <= A, B <= 50; 2 <= N <= 25.",
        ],
        "examples": [
            {
                "input": "2 3 4",
                "explanation": (
                    "Bốn số hạng đầu của dãy là u_1 = 2, u_2 = 2×2 + 3 = 7, u_3 = 2×7 + 3 = 17 và u_4 = 2×17 + 3 = 37. "
                    "Tổng bốn số hạng là 2 + 7 + 17 + 37 = 63 nên kết quả là 37 63."
                ),
            },
            {
                "input": "5 1 3",
                "explanation": (
                    "Ta lần lượt tính u_1 = 5, u_2 = 11 và u_3 = 23. "
                    "Tổng ba số hạng bằng 5 + 11 + 23 = 39, vì vậy chương trình in 23 39."
                ),
            },
        ],
        "steps": [
            "Đọc ba số nguyên dương A, B, N; khởi tạo số hạng hiện tại u = A và tổng tích lũy tong = A.",
            "Lặp N - 1 lần: ở mỗi bước cập nhật u = 2 * u + B rồi cộng u vào tong.",
            "Sau vòng lặp, in ra u và tong cách nhau một dấu cách.",
        ],
        "solution": (
            "# Tính lần lượt từng số hạng u_i = 2 * u_{i-1} + B và cộng dồn vào tổng\n"
            "a, b, n = map(int, input().split())\n"
            "u = a\n"
            "tong = a\n"
            "for i in range(2, n + 1):\n"
            "    u = 2 * u + b\n"
            "    tong += u\n"
            "print(u, tong)"
        ),
        "starterCode": (
            "a, b, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 4", 1),
            ("5 1 3", 1),
            ("1 1 2", 1),
            ("10 5 8", 1),
            ("3 7 15", 2),
            ("20 15 20", 2),
            ("50 50 25", 2),
            ("1 50 24", 2),
            ("49 1 22", 2),
            ("12 34 18", 2),
        ],
    },

    # 2. DS090
    {
        "id": "DS090",
        "title": "Hành trình biến đổi về 1 và đỉnh cao nhất",
        "filename": "HANHTRINHCOLLATZ.PY",
        "difficulty": "easy",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong buổi sinh hoạt toán vui tại phường Hòa Khánh, cô giáo giới thiệu quy tắc biến "
            "đổi kỳ diệu cho một số nguyên dương N lớn hơn 1: nếu số hiện tại là số chẵn thì chia "
            "đôi nó, còn nếu là số lẻ thì nhân ba rồi cộng thêm 1. Thực hiện liên tiếp quy tắc này "
            "cho tới khi số biến thành đúng 1 thì dừng lại. Minh Khôi tò mò muốn biết quá trình "
            "trên mất bao nhiêu bước biến đổi và giá trị lớn nhất từng xuất hiện (kể cả số ban đầu "
            "N) là bao nhiêu?"
        ),
        "requirement": (
            "Cho số nguyên dương N (N >= 2). Áp dụng phép biến đổi: chẵn -> n // 2, lẻ -> 3 * n + 1 "
            "cho tới khi n == 1. In ra số bước thực hiện và giá trị lớn nhất đạt được trong cả hành trình."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số bước để về 1 và giá trị lớn nhất đạt được.",
        "constraints": "2 <= N <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "6",
                "explanation": (
                    "Hành trình bắt đầu từ 6 đi qua 3, 10, 5, 16, 8, 4, 2 rồi dừng tại 1, gồm đúng 8 bước biến đổi. "
                    "Số lớn nhất xuất hiện trong chuỗi là 16 nên kết quả là 8 16."
                ),
            },
            {
                "input": "16",
                "explanation": (
                    "Số 16 liên tiếp chia đôi qua 8, 4, 2 và về 1 sau 4 bước. "
                    "Giá trị lớn nhất chính là số xuất phát 16 nên chương trình in 4 16."
                ),
            },
        ],
        "steps": [
            "Đọc số nguyên dương N, khởi tạo x = N, biến đếm buoc = 0 và đỉnh lớn nhất dinh = N.",
            "Trong khi x > 1: nếu x chẵn thì x //= 2, ngược lại x = 3 * x + 1; tăng buoc lên 1 và cập nhật dinh nếu x > dinh.",
            "Khi x chạm 1, in ra buoc và dinh cách nhau bởi một dấu cách.",
        ],
        "solution": (
            "# Mô phỏng quy trình Collatz đếm số bước về 1 và lưu đỉnh cao nhất\n"
            "n = int(input())\n"
            "x = n\n"
            "buoc = 0\n"
            "dinh = n\n"
            "while x > 1:\n"
            "    if x % 2 == 0:\n"
            "        x //= 2\n"
            "    else:\n"
            "        x = 3 * x + 1\n"
            "    buoc += 1\n"
            "    if x > dinh:\n"
            "        dinh = x\n"
            "print(buoc, dinh)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6", 1),
            ("16", 1),
            ("2", 1),
            ("27", 1),
            ("999", 2),
            ("6171", 2),
            ("77031", 2),
            ("99999", 2),
            ("100000", 2),
            ("65536", 2),
        ],
    },

    # 3. DS091
    {
        "id": "DS091",
        "title": "Tổng các số lớn nhất trong các nhóm liên tiếp",
        "filename": "TONGMAXNHOMSO.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Thầy giáo Tin học ở phường Thanh Khê xếp các số tự nhiên dương liên tiếp thành các "
            "nhóm có kích thước tăng dần: nhóm 1 gồm (1), nhóm 2 gồm (2, 3), nhóm 3 gồm (4, 5, 6), "
            "nhóm 4 gồm (7, 8, 9, 10), cứ thế nhóm thứ k chứa đúng k số nguyên dương liên tiếp. "
            "Thầy khoanh tròn số lớn nhất ở cuối mỗi nhóm từ nhóm thứ L đến nhóm thứ R rồi yêu cầu "
            "cả lớp tính tổng tất cả những số đã khoanh tròn đó. Tổng thu được bằng bao nhiêu?"
        ),
        "requirement": (
            "Chia dãy số nguyên dương thành các nhóm sao cho nhóm k có k số liên tiếp. Cho hai số "
            "nguyên dương L <= R, tính tổng các phần tử lớn nhất của từng nhóm từ nhóm L đến nhóm R."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng các số lớn nhất của các nhóm từ L đến R.",
        "constraints": "1 <= L <= R <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 1 000.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^5.",
        ],
        "examples": [
            {
                "input": "1 4",
                "explanation": (
                    "Số lớn nhất của các nhóm 1, 2, 3 và 4 lần lượt là 1, 3, 6 và 10. "
                    "Cộng bốn số này lại ta thu được 1 + 3 + 6 + 10 = 20."
                ),
            },
            {
                "input": "3 5",
                "explanation": (
                    "Nhóm 3 kết thúc ở 6, nhóm 4 kết thúc ở 10 và nhóm 5 kết thúc ở 15. "
                    "Tổng của ba số 6 + 10 + 15 bằng 31."
                ),
            },
        ],
        "steps": [
            "Nhận xét số lớn nhất của nhóm thứ k chính là tổng 1 + 2 + ... + k = k * (k + 1) // 2.",
            "Áp dụng đẳng thức tổng các số tam giác từ nhóm 1 đến nhóm m: F(m) = m * (m + 1) * (m + 2) // 6.",
            "Tính kết quả trên đoạn [L, R] bằng hiệu F(R) - F(L - 1) trong thời gian O(1).",
        ],
        "solution": (
            "# Tổng các số tam giác từ 1 đến m bằng m*(m+1)*(m+2)//6\n"
            "l, r = map(int, input().split())\n"
            "fr = r * (r + 1) * (r + 2) // 6\n"
            "fl = (l - 1) * l * (l + 1) // 6\n"
            "print(fr - fl)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 4", 1),
            ("3 5", 1),
            ("1 1", 1),
            ("10 20", 1),
            ("1 1000", 2),
            ("500 5000", 2),
            ("1 100000", 2),
            ("50000 100000", 2),
            ("99999 100000", 2),
            ("12345 67890", 2),
        ],
    },

    # 4. DS092
    {
        "id": "DS092",
        "title": "Xác định giá trị và thứ tự trong dãy lặp bậc thang",
        "filename": "VITRIDAYLAPSO.PY",
        "difficulty": "medium",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên băng giấy dài dùng cho trò chơi âm nhạc ở phường An Hải, thầy giáo viết dãy số "
            "lặp bậc thang như sau: số 1 viết một lần, số 2 viết hai lần, số 3 viết ba lần, cứ thế "
            "số k được viết liên tiếp đúng k lần (1, 2, 2, 3, 3, 3, 4, 4, 4, 4, ...). Đánh số các ô "
            "trên băng giấy từ 1 trở đi. Khi chỉ vào ô thứ P, em hãy cho biết ô đó ghi số nào và đó "
            "là lần xuất hiện thứ mấy của số ấy?"
        ),
        "requirement": (
            "Xét dãy vô hạn trong đó mỗi số nguyên dương k xuất hiện liên tiếp k lần. Cho vị trí P, "
            "tìm giá trị tại vị trí P và số thứ tự xuất hiện của nó trong nhóm k số đó."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương P.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là giá trị tại vị trí P và thứ tự xuất hiện trong nhóm của nó.",
        "constraints": "1 <= P <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= P <= 1 000.",
            "Subtest 2 (60%): 1 <= P <= 10^6.",
        ],
        "examples": [
            {
                "input": "8",
                "explanation": (
                    "Tám phần tử đầu của dãy là 1, 2, 2, 3, 3, 3, 4, 4 nên phần tử thứ 8 có giá trị bằng 4. "
                    "Ba nhóm đầu chiếm 1 + 2 + 3 = 6 vị trí, nên vị trí 8 là lần xuất hiện thứ 8 - 6 = 2 của số 4, in 4 2."
                ),
            },
            {
                "input": "6",
                "explanation": (
                    "Nhóm 1, nhóm 2 và nhóm 3 chiếm lần lượt 1, 2 và 3 vị trí, tổng cộng đúng 6 vị trí. "
                    "Do đó vị trí 6 là số 3 và là lần xuất hiện thứ 3 của số 3, kết quả là 3 3."
                ),
            },
        ],
        "steps": [
            "Nhận xét nhóm 1 đến nhóm k - 1 chiếm tổng cộng (k - 1) * k // 2 vị trí, nên vị trí P thuộc nhóm k nhỏ nhất thỏa mãn k * (k + 1) // 2 >= P.",
            "Tìm k bằng căn bậc hai ước lượng của 2 * P rồi hiệu chỉnh tăng hoặc giảm cho tới khi k * (k + 1) // 2 >= P và (k - 1) * k // 2 < P.",
            "Tính thứ tự trong nhóm bằng P - (k - 1) * k // 2 rồi in k và thứ tự đó.",
        ],
        "solution": (
            "# Tìm nhóm k sao cho (k-1)*k//2 < P <= k*(k+1)//2 bằng công thức căn nguyên\n"
            "p = int(input())\n"
            "k = int((2 * p) ** 0.5)\n"
            "while k * (k + 1) // 2 < p:\n"
            "    k += 1\n"
            "while (k - 1) * k // 2 >= p:\n"
            "    k -= 1\n"
            "thu_tu = p - (k - 1) * k // 2\n"
            "print(k, thu_tu)"
        ),
        "starterCode": (
            "p = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8", 1),
            ("6", 1),
            ("1", 1),
            ("15", 1),
            ("1000", 2),
            ("5050", 2),
            ("5051", 2),
            ("500000", 2),
            ("999999", 2),
            ("1000000", 2),
        ],
    },

    # 5. DS093
    {
        "id": "DS093",
        "title": "Tổng lập phương các số chẵn trong đoạn",
        "filename": "TONGLAPPHUONGCHAN.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong dự án mô hình khối lập phương bằng gỗ tại phường Cẩm Lệ, xưởng cắt những khối "
            "hình lập phương có độ dài cạnh là số nguyên dương chẵn nằm trong khoảng từ L đến R "
            "xentimét (mỗi kích thước chẵn cắt đúng một khối). Vì tổng thể tích các khối gỗ rất lớn "
            "khi R lên tới hàng tỷ, ban thiết kế chỉ cần biết phần dư của tổng thể tích khi chia "
            "cho 10^9 + 7. Em hãy tính nhanh giá trị này."
        ),
        "requirement": (
            "Cho hai số nguyên dương L và R. Tính tổng lập phương của tất cả các số nguyên chẵn "
            "nằm trong đoạn [L, R], lấy phần dư khi chia cho 1 000 000 007."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương L và R cách nhau bởi dấu cách.",
        "outputDesc": "In ra tổng lập phương các số chẵn trong [L, R] sau khi chia lấy dư cho 10^9 + 7.",
        "constraints": "1 <= L <= R <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^9.",
        ],
        "examples": [
            {
                "input": "1 6",
                "explanation": (
                    "Các số chẵn trong đoạn [1, 6] là 2, 4 và 6 với lập phương lần lượt bằng 8, 64 và 216. "
                    "Tổng của chúng là 8 + 64 + 216 = 288."
                ),
            },
            {
                "input": "3 8",
                "explanation": (
                    "Trong đoạn từ 3 đến 8 có ba số chẵn là 4, 6 và 8. "
                    "Tổng lập phương bằng 64 + 216 + 512 = 792."
                ),
            },
        ],
        "steps": [
            "Mọi số chẵn dương có dạng 2*m; tìm chỉ số chẵn lớn nhất b = R // 2 và chỉ số chẵn ngay trước đoạn a = (L - 1) // 2.",
            "Tổng lập phương các số chẵn từ 2 đến 2*m là sum((2*i)^3) = 8 * (m*(m+1)//2)^2 = 2 * m^2 * (m+1)^2.",
            "Tính giá trị cho b và a theo modulo 10^9 + 7 rồi lấy hiệu (fb - fa) % MOD.",
        ],
        "solution": (
            "# Tổng lập phương các số chẵn từ 2 đến 2*m bằng 2 * m^2 * (m + 1)^2\n"
            "l, r = map(int, input().split())\n"
            "mod = 1000000007\n"
            "b = r // 2\n"
            "a = (l - 1) // 2\n"
            "fb = (2 * (b % mod) * (b % mod) % mod) * ((b + 1) % mod) % mod * ((b + 1) % mod) % mod\n"
            "fa = (2 * (a % mod) * (a % mod) % mod) * ((a + 1) % mod) % mod * ((a + 1) % mod) % mod\n"
            "print((fb - fa) % mod)"
        ),
        "starterCode": (
            "l, r = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 6", 1),
            ("3 8", 1),
            ("5 5", 1),
            ("2 20", 1),
            ("1 10000", 2),
            ("100 1000000", 2),
            ("1 1000000000", 2),
            ("500000000 1000000000", 2),
            ("999999998 1000000000", 2),
            ("123456789 987654321", 2),
        ],
    },

    # 6. DS094
    {
        "id": "DS094",
        "title": "Số hạng thứ K không chia hết cho A và B",
        "filename": "SOHANGKHONGCHIAAB.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trên tuyến đường chạy marathon ven sông Hàn, ban tổ chức cấp số báo danh tăng dần từ "
            "1 trở đi nhưng bỏ qua mọi số chia hết cho A hoặc chia hết cho B vì đó là các số dành "
            "riêng cho xe kỹ thuật và trọng tài. Ví dụ nếu A = 2 và B = 3 thì dãy số báo danh phát "
            "cho vận động viên bắt đầu bằng 1, 5, 7, 11, 13, ... Với vị trí K có thể rất lớn, vận "
            "động viên đăng ký thứ K sẽ nhận số báo danh nào?"
        ),
        "requirement": (
            "Cho ba số nguyên dương A, B (>= 2) và K. Tìm số nguyên dương nhỏ thứ K không chia hết "
            "cho A và cũng không chia hết cho B."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương A, B, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra số nguyên dương thứ K không chia hết cho cả A lẫn B.",
        "constraints": "2 <= A, B <= 10^6; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A, B <= 1 000; 1 <= K <= 10^4.",
            "Subtest 2 (60%): 2 <= A, B <= 10^6; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "2 3 4",
                "explanation": (
                    "Bỏ đi các bội của 2 hoặc 3 trong dãy số tự nhiên dương, ta còn lại 1, 5, 7, 11, 13, ... "
                    "Phần tử đứng ở vị trí thứ 4 trong dãy này là 11."
                ),
            },
            {
                "input": "3 5 7",
                "explanation": (
                    "Các số dương đầu tiên không chia hết cho 3 và không chia hết cho 5 là 1, 2, 4, 7, 8, 11, 13. "
                    "Số thứ 7 của dãy đúng bằng 13."
                ),
            },
        ],
        "steps": [
            "Tính bội chung nhỏ nhất L = A // gcd(A, B) * B của A và B.",
            "Với mọi số nguyên dương X, số lượng số từ 1 đến X không chia hết cho A và B là f(X) = X - X // A - X // B + X // L.",
            "Vì f(X) không giảm theo X, dùng tìm kiếm nhị phân trên đoạn [1, 6 * K] để tìm X nhỏ nhất sao cho f(X) >= K.",
        ],
        "solution": (
            "# Tìm kiếm nhị phân kết hợp nguyên lý bù trừ đếm số không chia hết cho A và B\n"
            "a, b, k = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bcnn = (a // x) * b\n"
            "lo = 1\n"
            "hi = 6 * k + 10\n"
            "while lo < hi:\n"
            "    mid = (lo + hi) // 2\n"
            "    cnt = mid - mid // a - mid // b + mid // bcnn\n"
            "    if cnt >= k:\n"
            "        hi = mid\n"
            "    else:\n"
            "        lo = mid + 1\n"
            "print(lo)"
        ),
        "starterCode": (
            "a, b, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3 4", 1),
            ("3 5 7", 1),
            ("2 2 10", 1),
            ("4 6 20", 1),
            ("2 3 1000000", 2),
            ("2 3 1000000000000", 2),
            ("999983 999979 1000000000000", 2),
            ("12 18 500000000000", 2),
            ("7 11 123456789012", 2),
            ("1000000 500000 999999999999", 2),
        ],
    },

    # 7. DS095
    {
        "id": "DS095",
        "title": "Tổng các khối số tô màu xen kẽ Đỏ và Xanh",
        "filename": "TONGKHOIDOXANH.PY",
        "difficulty": "hard",
        "category": "day-so",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Nhóm mỹ thuật phường Sơn Trà tô màu dãy số liên tiếp từ 1 đến N theo từng đoạn có "
            "kích thước M số: M số đầu tiên (1 đến M) tô màu Đỏ, M số tiếp theo (M + 1 đến 2M) tô "
            "màu Xanh, M số kế tiếp lại tô màu Đỏ, cứ luân phiên như vậy cho đến hết số N (đoạn "
            "cuối có thể ít hơn M số). Với N có thể lên tới 10^12, hãy tính tổng tất cả các số tô "
            "màu Đỏ và tổng tất cả các số tô màu Xanh."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và M. Chia dãy 1..N thành các đoạn M số luân phiên tô Đỏ "
            "(đoạn 1, 3, 5, ...) và Xanh (đoạn 2, 4, 6, ...). Tính tổng các số Đỏ và tổng các số Xanh."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và M cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là tổng các số màu Đỏ và tổng các số màu Xanh.",
        "constraints": "1 <= N <= 10^12; 1 <= M <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= N <= 10^4; 1 <= M <= 1 000.",
            "Subtest 2 (60%): 1 <= N <= 10^12; 1 <= M <= 10^9.",
        ],
        "examples": [
            {
                "input": "7 2",
                "explanation": (
                    "Dãy 1..7 chia thành các đoạn 2 số: (1, 2) Đỏ, (3, 4) Xanh, (5, 6) Đỏ và (7) Xanh. "
                    "Tổng Đỏ bằng 1 + 2 + 5 + 6 = 14 và tổng Xanh bằng 3 + 4 + 7 = 14, in 14 14."
                ),
            },
            {
                "input": "10 3",
                "explanation": (
                    "Các đoạn màu gồm (1, 2, 3) Đỏ, (4, 5, 6) Xanh, (7, 8, 9) Đỏ và (10) Xanh. "
                    "Tổng số Đỏ là 6 + 24 = 30 và tổng số Xanh là 15 + 10 = 25, cho kết quả 30 25."
                ),
            },
        ],
        "steps": [
            "Nhận xét mỗi cặp đoạn liền kề (1 đoạn Đỏ + 1 đoạn Xanh) dài 2*M số, và tổng đoạn Xanh trong mỗi cặp luôn lớn hơn tổng đoạn Đỏ đúng M*M.",
            "Đặt q = N // (2*M) là số cặp trọn vẹn và r = N % (2*M): hiệu (tong_xanh - tong_do) của q cặp đầu bằng q * M * M, còn tổng cả q cặp là (2*q*M)*(2*q*M + 1)//2.",
            "Từ tổng và hiệu suy ra tong_do và tong_xanh của phần trọn vẹn; sau đó cộng trực tiếp phần dư r (tối đa M số đầu vào Đỏ, phần còn lại nếu r > M vào Xanh) bằng công thức tổng cấp số cộng.",
        ],
        "solution": (
            "# Tính O(1) tổng phần q cặp trọn vẹn (mỗi cặp 2*M số) cộng phần dư cuối\n"
            "n, m = map(int, input().split())\n"
            "chu_ky = 2 * m\n"
            "q = n // chu_ky\n"
            "r = n % chu_ky\n"
            "moc = q * chu_ky\n"
            "tong_cap = moc * (moc + 1) // 2\n"
            "hieu_cap = q * m * m\n"
            "do = (tong_cap - hieu_cap) // 2\n"
            "xanh = (tong_cap + hieu_cap) // 2\n"
            "if r <= m:\n"
            "    do += r * (2 * moc + r + 1) // 2\n"
            "else:\n"
            "    do += m * (2 * moc + m + 1) // 2\n"
            "    du_x = r - m\n"
            "    bd = moc + m\n"
            "    xanh += du_x * (2 * bd + du_x + 1) // 2\n"
            "print(do, xanh)"
        ),
        "starterCode": (
            "n, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("7 2", 1),
            ("10 3", 1),
            ("5 10", 1),
            ("12 4", 1),
            ("1000 7", 2),
            ("1000000 1000", 2),
            ("1000000000000 1", 2),
            ("1000000000000 1000000000", 2),
            ("987654321012 123456789", 2),
            ("555555555555 7777777", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM CHU-KY (7 bài: CK089 - CK095)
    # ------------------------------------------------------------------

    # 8. CK089
    {
        "id": "CK089",
        "title": "Màu đèn tín hiệu ở giây thứ T",
        "filename": "DENNHAPNHAY3MAU.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Cột đèn giao thông thông minh trước cổng Trường Tiểu học Huỳnh Ngọc Huệ hoạt động "
            "theo chu kỳ lặp đi lặp lại không nghỉ bắt đầu từ giây thứ 1: đèn Đỏ sáng trong R giây, "
            "tiếp theo đèn Xanh sáng trong G giây, rồi đèn Vàng sáng trong Y giây, sau đó quay lại "
            "đèn Đỏ. Em đứng chờ phụ huynh đón và nhìn đồng hồ đếm đến đúng giây thứ T. Ở giây thứ "
            "T đó, cột đèn đang sáng màu nào (DO, XANH hay VANG)?"
        ),
        "requirement": (
            "Cho bốn số nguyên dương R, G, Y và T. Đèn sáng theo chu kỳ lặp: R giây DO, G giây XANH, "
            "Y giây VANG (tính từ giây 1). Xác định màu đèn ở giây thứ T."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương R, G, Y, T cách nhau bởi dấu cách.",
        "outputDesc": "In ra DO, XANH hoặc VANG tương ứng với màu đèn ở giây thứ T.",
        "constraints": "1 <= R, G, Y <= 1 000; 1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 1 <= R, G, Y <= 60; 1 <= T <= 1 000.",
            "Subtest 2 (60%): 1 <= R, G, Y <= 1 000; 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "30 25 5 88",
                "explanation": (
                    "Một chu kỳ trọn vẹn kéo dài 30 + 25 + 5 = 60 giây. "
                    "Giây thứ 88 rơi vào vị trí 28 của chu kỳ thứ hai (88 - 60 = 28 <= 30) nên đèn đang sáng màu DO."
                ),
            },
            {
                "input": "20 15 5 72",
                "explanation": (
                    "Độ dài mỗi chu kỳ bằng 20 + 15 + 5 = 40 giây, nên giây 72 ứng với giây thứ 32 trong chu kỳ (72 - 40 = 32). "
                    "Vì 20 < 32 <= 35 nên lúc này cột đèn đang bật màu XANH."
                ),
            },
        ],
        "steps": [
            "Đọc R, G, Y, T và tính độ dài một chu kỳ đầy đủ C = R + G + Y.",
            "Tìm vị trí của giây T trong chu kỳ bằng phép tính pos = (T - 1) % C + 1 (nằm trong đoạn [1, C]).",
            "So sánh pos với R và R + G: nếu pos <= R in DO, nếu pos <= R + G in XANH, ngược lại in VANG.",
        ],
        "solution": (
            "# Xác định vị trí trong chu kỳ C = R + G + Y bằng phép chia lấy dư\n"
            "r, g, y, t = map(int, input().split())\n"
            "c = r + g + y\n"
            "pos = (t - 1) % c + 1\n"
            "if pos <= r:\n"
            "    print('DO')\n"
            "elif pos <= r + g:\n"
            "    print('XANH')\n"
            "else:\n"
            "    print('VANG')"
        ),
        "starterCode": (
            "r, g, y, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("30 25 5 88", 1),
            ("20 15 5 72", 1),
            ("10 10 5 25", 1),
            ("15 20 3 1", 1),
            ("45 35 4 1000000", 2),
            ("100 200 50 999950", 2),
            ("1 1 1 999999", 2),
            ("1000 1000 1000 500000", 2),
            ("37 41 19 888888", 2),
            ("500 300 200 1000000", 2),
        ],
    },

    # 9. CK090
    {
        "id": "CK090",
        "title": "Vị trí và số vòng trọn trên bàn xoay N ghế",
        "filename": "ROBOTQUAYVONGGHE.PY",
        "difficulty": "easy",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Khu vui chơi thiếu nhi ở phường Hải Châu có vòng xoay gồm N chiếc ghế đánh số theo "
            "chiều kim đồng hồ từ 1 đến N. Chú robot hoạt hình đứng xuất phát tại ghế số S và cứ "
            "mỗi tiếng còi lại nhảy tiến đúng K ghế theo chiều kim đồng hồ (sau ghế N quay về ghế "
            "1). Sau đúng T tiếng còi, ban tổ chức muốn biết robot dừng ở ghế số mấy và đã nhảy vượt "
            "qua vạch ranh giới giữa ghế N và ghế 1 tổng cộng bao nhiêu lần?"
        ),
        "requirement": (
            "Trên vòng tròn N ghế (1..N), xuất phát ở ghế S, thực hiện T bước nhảy, mỗi bước tiến K "
            "ghế. Tính số ghế dừng cuối cùng và số lần đi qua vạch chuyển từ N sang 1."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương N, S, K, T cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là vị trí ghế cuối cùng và số lần vượt qua vạch N -> 1.",
        "constraints": "3 <= N <= 10^5; 1 <= S <= N; 1 <= K, T <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 100; 1 <= K, T <= 100.",
            "Subtest 2 (60%): 3 <= N <= 10^5; 1 <= K, T <= 10^5.",
        ],
        "examples": [
            {
                "input": "8 6 3 4",
                "explanation": (
                    "Xuất phát ở ghế 6, tổng quãng đường nhảy thêm sau 4 bước là 3 × 4 = 12 ghế, đưa chỉ số 0-based từ 5 lên 17. "
                    "Chia 17 cho 8 được thương 2 (2 lần vượt vạch 8 -> 1) và dư 1, ứng với ghế số 2, nên in 2 2."
                ),
            },
            {
                "input": "10 1 4 2",
                "explanation": (
                    "Bắt đầu từ ghế 1, sau 2 bước tiến 8 ghế robot đến ghế 9 mà chưa lần nào đi qua vạch 10 -> 1. "
                    "Do đó vị trí cuối là 9 và số lần vượt vạch bằng 0, in 9 0."
                ),
            },
        ],
        "steps": [
            "Đổi vị trí xuất phát S sang chỉ số bắt đầu từ 0 là idx0 = S - 1.",
            "Tính tổng chỉ số sau T bước: tong = idx0 + K * T.",
            "Số lần vượt vạch N -> 1 chính là tong // N, và số ghế cuối cùng là (tong % N) + 1.",
        ],
        "solution": (
            "# Chuyển về chỉ số 0-based để tính ngay vị trí cuối và số vòng vượt vạch N -> 1\n"
            "n, s, k, t = map(int, input().split())\n"
            "tong = (s - 1) + k * t\n"
            "so_vong = tong // n\n"
            "vi_tri = (tong % n) + 1\n"
            "print(vi_tri, so_vong)"
        ),
        "starterCode": (
            "n, s, k, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 6 3 4", 1),
            ("10 1 4 2", 1),
            ("5 5 1 1", 1),
            ("12 7 5 10", 1),
            ("1000 500 777 888", 2),
            ("100000 100000 100000 100000", 2),
            ("99991 12345 67890 54321", 2),
            ("50000 1 1 49999", 2),
            ("50000 1 1 50000", 2),
            ("3 2 100000 99999", 2),
        ],
    },

    # 10. CK091
    {
        "id": "CK091",
        "title": "Hai chữ số tận cùng của lũy thừa A mũ N",
        "filename": "HAICHUSOLUYTHUA.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong buổi câu lạc bộ Toán - Tin ở phường Ngũ Hành Sơn, thầy giáo viết lên bảng một "
            "lũy thừa khổng lồ A^N rồi đố học sinh tìm ra chữ số hàng chục và chữ số hàng đơn vị "
            "của kết quả mà không cần tính hết toàn bộ hàng triệu chữ số. Bảo Trâm phát hiện rằng "
            "hai chữ số tận cùng của A^k luôn lặp lại theo chu kỳ tối đa 100 bước. Hãy tách và in "
            "ra chữ số hàng chục cùng chữ số hàng đơn vị của A^N."
        ),
        "requirement": (
            "Cho hai số nguyên dương A và N. Tìm hai chữ số tận cùng của A^N (nếu A^N < 10 thì chữ "
            "số hàng chục là 0); in chữ số hàng chục và chữ số hàng đơn vị cách nhau một dấu cách."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai chữ số nguyên (hàng chục và hàng đơn vị của A^N) cách nhau bởi một dấu cách.",
        "constraints": "2 <= A <= 10^5; 1 <= N <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= A <= 100; 1 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= A <= 10^5; 1 <= N <= 10^6.",
        ],
        "examples": [
            {
                "input": "2 10",
                "explanation": (
                    "Giá trị 2^10 bằng 1024 nên hai chữ số tận cùng là 24. "
                    "Chữ số hàng chục là 2 và chữ số hàng đơn vị là 4, do đó in 2 4."
                ),
            },
            {
                "input": "7 4",
                "explanation": (
                    "Tính 7^4 = 2401 có hai chữ số cuối là 01. "
                    "Chữ số hàng chục bằng 0 và chữ số hàng đơn vị bằng 1 nên kết quả là 0 1."
                ),
            },
        ],
        "steps": [
            "Đọc hai số A và N rồi dùng hàm tính lũy thừa chia lấy dư nhanh pow(A, N, 100) (hoặc nhân nhị phân theo modulo 100).",
            "Gọi val = pow(A, N, 100) là giá trị hai chữ số cuối nằm trong đoạn [0, 99].",
            "Tách chữ số hàng chục là val // 10 và chữ số hàng đơn vị là val % 10 rồi in ra.",
        ],
        "solution": (
            "# Dùng lũy thừa nhị phân theo modulo 100 để lấy chính xác 2 chữ số tận cùng\n"
            "a, n = map(int, input().split())\n"
            "val = pow(a, n, 100)\n"
            "print(val // 10, val % 10)"
        ),
        "starterCode": (
            "a, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 10", 1),
            ("7 4", 1),
            ("5 3", 1),
            ("3 2", 1),
            ("13 999999", 2),
            ("100000 1000000", 2),
            ("99999 1000000", 2),
            ("2 1000000", 2),
            ("76 543210", 2),
            ("37 876543", 2),
        ],
    },

    # 11. CK092
    {
        "id": "CK092",
        "title": "N vận động viên cùng gặp lại ở vạch xuất phát",
        "filename": "BAVANDONGVIENGAP.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sáng chủ nhật tại công viên phường Hòa Xuân, đội chạy gồm N vận động viên cùng xuất "
            "phát tại một vạch trên đường chạy tròn. Bạn thứ i chạy trọn một vòng hết đúng t_i giây "
            "và giữ đều tốc độ suốt buổi tập. Huấn luyện viên muốn biết sau ít nhất bao nhiêu giây "
            "(kể từ lúc xuất phát) thì cả N bạn đồng thời cùng gặp lại nhau tại vạch xuất phát, và "
            "tại thời điểm đó tổng số vòng tất cả N bạn đã chạy được là bao nhiêu?"
        ),
        "requirement": (
            "Cho số vận động viên N và thời gian chạy 1 vòng t_1, ..., t_N. Tìm thời điểm gặp lại "
            "đầu tiên T = BCNN(t_1, ..., t_N) tại vạch xuất phát và tổng số vòng sum(T // t_i)."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương t_1, ..., t_N.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là thời gian T và tổng số vòng chạy của cả N bạn.",
        "constraints": "2 <= N <= 15; 1 <= t_i <= 60.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 5; 1 <= t_i <= 20.",
            "Subtest 2 (60%): 2 <= N <= 15; 1 <= t_i <= 60.",
        ],
        "examples": [
            {
                "input": "3\n4 6 8",
                "explanation": (
                    "Bội chung nhỏ nhất của 4, 6 và 8 là 24 giây nên sau 24 giây cả ba bạn gặp lại nhau tại vạch xuất phát. "
                    "Số vòng chạy tương ứng là 6, 4 và 3, tổng cộng 13 vòng nên in 24 13."
                ),
            },
            {
                "input": "4\n3 5 6 10",
                "explanation": (
                    "Bội chung nhỏ nhất của 3, 5, 6 và 10 bằng 30 giây. "
                    "Bốn bạn chạy được lần lượt 10, 6, 5 và 3 vòng, tổng cộng 24 vòng nên kết quả là 30 24."
                ),
            },
        ],
        "steps": [
            "Đọc N và danh sách thời gian một vòng T_list; khởi tạo bội chung nhỏ nhất T = T_list[0].",
            "Duyệt lần lượt các phần tử còn lại v trong T_list: tìm ước chung lớn nhất g của T và v rồi cập nhật T = (T // g) * v.",
            "Sau khi có T chung của cả N bạn, cộng dồn tong_vong += T // v cho mọi v trong T_list rồi in T và tong_vong.",
        ],
        "solution": (
            "# Tính BCNN của cả N vận động viên bằng vòng lặp rồi cộng tổng số vòng mỗi người\n"
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "t = ds[0]\n"
            "for i in range(1, n):\n"
            "    x = t\n"
            "    y = ds[i]\n"
            "    while y > 0:\n"
            "        x, y = y, x % y\n"
            "    t = (t // x) * ds[i]\n"
            "tong_vong = 0\n"
            "for v in ds:\n"
            "    tong_vong += t // v\n"
            "print(t, tong_vong)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "ds = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3\n4 6 8", 1),
            ("4\n3 5 6 10", 1),
            ("2\n7 11", 1),
            ("5\n2 4 6 8 12", 1),
            ("6\n5 10 15 20 25 30", 2),
            ("8\n12 18 24 30 36 40 45 60", 2),
            ("10\n2 3 5 7 11 13 17 19 23 29", 2),
            ("12\n10 12 14 15 16 18 20 21 24 25 28 30", 2),
            ("15\n4 6 8 9 10 12 14 15 16 18 20 24 30 36 40", 2),
            ("15\n31 37 41 43 47 53 59 60 48 36 24 18 12 6 3", 2),
        ],
    },

    # 12. CK093
    {
        "id": "CK093",
        "title": "Con lắc robot đi lại trên dãy N ô",
        "filename": "CONLACDOICHIEU.PY",
        "difficulty": "medium",
        "category": "chu-ky",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên máng trượt thẳng gồm N ô đánh số từ 1 đến N tại phòng thực hành STEM phường "
            "Liên Chiểu, một xe robot nhỏ khởi hành tại ô 1 vào giây 0 và hướng sang phải. Mỗi giây "
            "xe đi sang một ô kề bên; hễ chạm đến ô N thì lập tức đổi hướng sang trái, còn hễ chạm "
            "về ô 1 thì lại đổi hướng sang phải. Em hãy tính xem đúng sau T giây xe đang nằm ở ô số "
            "mấy và hướng sắp di chuyển tiếp theo là sang phải (ghi 1) hay sang trái (ghi 2)?"
        ),
        "requirement": (
            "Trên dãy N ô (1..N), robot xuất phát tại ô 1 lúc t = 0 đi sang phải, chạm biên thì đảo "
            "chiều. Cho N và T, xác định ô đứng và hướng sắp đi tiếp (1: phải, 2: trái) tại giây T."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và T cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là vị trí ô tại giây T và hướng sắp đi tiếp (1 hoặc 2).",
        "constraints": "2 <= N <= 10^5; 1 <= T <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 100; 1 <= T <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= T <= 10^6.",
        ],
        "examples": [
            {
                "input": "5 6",
                "explanation": (
                    "Lộ trình từng giây trên 5 ô là 1 -> 2 -> 3 -> 4 -> 5 (giây 4) -> 4 -> 3 (giây 6). "
                    "Tại giây 6 xe đang ở ô 3 và tiếp tục đi sang trái (mã 2) nên in 3 2."
                ),
            },
            {
                "input": "4 6",
                "explanation": (
                    "Chu kỳ đi trọn một lượt đi và về trên 4 ô dài 2 × (4 - 1) = 6 giây. "
                    "Đúng giây thứ 6 xe vừa quay lại ô 1 và đổi hướng chuẩn bị đi sang phải (mã 1), cho kết quả 1 1."
                ),
            },
        ],
        "steps": [
            "Nhận xét một chu kỳ đi từ ô 1 đến ô N rồi quay về ô 1 có đúng C = 2 * (N - 1) bước.",
            "Tính r = T % C: nếu r < N - 1 thì xe đang ở ô 1 + r và hướng sắp đi tiếp là sang phải (1).",
            "Ngược lại nếu r >= N - 1 thì xe đang ở ô N - (r - (N - 1)) = 2 * N - 1 - r và hướng sắp đi tiếp là sang trái (2).",
        ],
        "solution": (
            "# Xác định vị trí và hướng đi tiếp theo chu kỳ C = 2 * (N - 1)\n"
            "n, t = map(int, input().split())\n"
            "c = 2 * (n - 1)\n"
            "r = t % c\n"
            "if r < n - 1:\n"
            "    print(1 + r, 1)\n"
            "else:\n"
            "    print(2 * n - 1 - r, 2)"
        ),
        "starterCode": (
            "n, t = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 6", 1),
            ("4 6", 1),
            ("2 1", 1),
            ("5 4", 1),
            ("100 999", 2),
            ("1000 500000", 2),
            ("100000 99999", 2),
            ("100000 1000000", 2),
            ("99999 999999", 2),
            ("2 1000000", 2),
        ],
    },

    # 13. CK094
    {
        "id": "CK094",
        "title": "Dò chu kỳ bước nhảy trên bản đồ cổng dịch chuyển",
        "filename": "NHAYCHUKYMANG.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong trò chơi phiêu lưu số hóa do câu lạc bộ Tin học phường Cẩm Lệ thiết kế, hòn đảo "
            "có N trạm dịch chuyển đánh số từ 1 đến N. Tại mỗi trạm i chỉ có đúng một mũi tên dẫn "
            "thẳng sang trạm p_i (có thể trỏ về chính nó). Nhân vật bắt đầu từ trạm S và thực hiện "
            "liên tiếp K bước dịch chuyển theo mũi tên. Vì K có thể lên tới 10^12 bước, hãy tìm "
            "nhanh số hiệu trạm mà nhân vật dừng lại cuối cùng."
        ),
        "requirement": (
            "Cho N, trạm xuất phát S, số bước K và mảng p[1..N] (1 <= p_i <= N). Bắt đầu tại S, lặp "
            "thao tác u = p[u] đúng K lần; tìm vị trí cuối cùng."
        ),
        "inputDesc": "Dòng đầu chứa ba số nguyên dương N, S, K. Dòng thứ hai chứa N số p_1, ..., p_N.",
        "outputDesc": "In ra một số nguyên duy nhất là số hiệu trạm dừng lại sau đúng K bước.",
        "constraints": "2 <= N <= 10^5; 1 <= S <= N; 1 <= K <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= K <= 10^12.",
        ],
        "examples": [
            {
                "input": "5 1 6\n2 3 4 2 5",
                "explanation": (
                    "Xuất phát tại 1, lộ trình lần lượt là 1 -> 2 -> 3 -> 4 -> 2 -> 3 -> 4 (chu kỳ 2-3-4 dài 3 bước). "
                    "Sau đúng 6 bước nhân vật đứng tại trạm số 4."
                ),
            },
            {
                "input": "4 3 10\n2 1 4 3",
                "explanation": (
                    "Từ trạm 3 nhân vật nhảy qua lại giữa 3 và 4 với chu kỳ dài 2 bước. "
                    "Vì 10 chia hết cho 2 nên sau 10 bước nhân vật trở về đúng trạm 3."
                ),
            },
        ],
        "steps": [
            "Khởi tạo mảng buoc_dau gồm N + 1 phần tử bằng -1 và danh sách lo_trinh lưu các trạm đã đi qua theo thứ tự.",
            "Đi từng bước từ u = S: nếu đã đi đủ K bước thì dừng và in u; nếu gặp lại trạm u đã có buoc_dau[u] != -1 thì phát hiện chu kỳ bắt đầu tại bd = buoc_dau[u] với độ dài chu_ky = buoc - bd.",
            "Nhảy tắt phần bước còn dư bằng công thức vi_tri = bd + (K - bd) % chu_ky rồi in lo_trinh[vi_tri].",
        ],
        "solution": (
            "# Phát hiện chu kỳ trên đồ thị hàm chức năng trong O(N) rồi nhảy tắt phần dư modulo chu kỳ\n"
            "n, s, k = map(int, input().split())\n"
            "p = [0] + list(map(int, input().split()))\n"
            "buoc_dau = [-1] * (n + 1)\n"
            "lo_trinh = []\n"
            "u = s\n"
            "buoc = 0\n"
            "while buoc < k and buoc_dau[u] == -1:\n"
            "    buoc_dau[u] = buoc\n"
            "    lo_trinh.append(u)\n"
            "    u = p[u]\n"
            "    buoc += 1\n"
            "if buoc == k:\n"
            "    print(u)\n"
            "else:\n"
            "    bd = buoc_dau[u]\n"
            "    chu_ky = buoc - bd\n"
            "    print(lo_trinh[bd + (k - bd) % chu_ky])"
        ),
        "starterCode": (
            "n, s, k = map(int, input().split())\n"
            "p = [0] + list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5 1 6\n2 3 4 2 5", 1),
            ("4 3 10\n2 1 4 3", 1),
            ("3 1 1\n2 3 1", 1),
            ("6 1 50\n2 3 4 5 6 3", 1),
            ("100 1 1000000000000\n" + " ".join(str((i % 100) + 1) for i in range(1, 101)), 2),
            ("1000 1 999999999999\n" + " ".join([str(i + 1) for i in range(1, 1000)] + ["500"]), 2),
            ("50000 1 1000000000000\n" + " ".join([str(i + 1) for i in range(1, 50000)] + ["12345"]), 2),
            ("100000 1 987654321012\n" + " ".join([str(i + 1) for i in range(1, 100000)] + ["1"]), 2),
            ("100000 50000 500000000000\n" + " ".join(str(((i * 7) % 100000) + 1) for i in range(1, 100001)), 2),
            ("100000 1 30000\n" + " ".join([str(i + 1) for i in range(1, 100000)] + ["100000"]), 2),
        ],
    },

    # 14. CK095
    {
        "id": "CK095",
        "title": "Hai robot có gặp nhau trên đường tròn lớn hay không",
        "filename": "HAIROBOTGAPVONG.PY",
        "difficulty": "hard",
        "category": "chu-ky",
        "outputType": "yes_no",
        "largeLimit": True,
        "story": (
            "Trên một mô hình quỹ đạo khép kín gồm N vị trí đánh số từ 0 đến N - 1, hai vệ tinh "
            "nhỏ di chuyển theo từng nhịp đồng bộ. Vệ tinh thứ nhất xuất phát ở ô X và mỗi nhịp nhảy "
            "tiến A ô theo chiều kim đồng hồ; vệ tinh thứ hai xuất phát ở ô Y và mỗi nhịp nhảy tiến "
            "B ô cùng chiều. Với N có thể lớn tới 10^12, trung tâm điều khiển muốn kiểm tra xem có "
            "tồn tại thời điểm t >= 0 nào mà hai vệ tinh cùng dừng tại một vị trí hay không?"
        ),
        "requirement": (
            "Cho năm số nguyên N, X, A, Y, B (0 <= X, Y < N). Kiểm tra xem có tồn tại số nguyên "
            "t >= 0 sao cho (X + t * A) % N == (Y + t * B) % N hay không."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên N, X, A, Y, B cách nhau bởi dấu cách.",
        "outputDesc": "In ra YES nếu hai vệ tinh có thể gặp nhau cùng một nhịp, ngược lại in ra NO.",
        "constraints": "2 <= N <= 10^12; 0 <= X, Y < N; 1 <= A, B <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 10^4; 1 <= A, B <= 10^4.",
            "Subtest 2 (60%): 2 <= N <= 10^12; 1 <= A, B <= 10^12.",
        ],
        "examples": [
            {
                "input": "10 2 3 6 1",
                "explanation": (
                    "Sau t = 2 nhịp, vệ tinh 1 ở ô (2 + 6) % 10 = 8 và vệ tinh 2 ở ô (6 + 2) % 10 = 8. "
                    "Hai vệ tinh gặp nhau tại ô 8 nên chương trình in YES."
                ),
            },
            {
                "input": "12 1 5 4 1",
                "explanation": (
                    "Hiệu bước nhảy là 5 - 1 = 4 có ước chung lớn nhất với 12 bằng 4, nên hiệu vị trí luôn đổi theo bội của 4. "
                    "Khoảng cách ban đầu 4 - 1 = 3 không chia hết cho 4 nên hai vệ tinh không bao giờ gặp nhau, in NO."
                ),
            },
        ],
        "steps": [
            "Đưa điều kiện gặp nhau về phương trình đồng dư t * (A - B) ≡ (Y - X) (mod N).",
            "Nếu A == B thì hai vệ tinh giữ khoảng cách không đổi, chỉ gặp nhau khi X == Y.",
            "Nếu A != B, đặt d = |A - B| và tính g = gcd(d, N); phương trình có nghiệm nguyên t >= 0 khi và chỉ khi |Y - X| chia hết cho g.",
        ],
        "solution": (
            "# Phương trình t*(A - B) ≡ (Y - X) (mod N) có nghiệm khi và chỉ khi gcd(|A-B|, N) | (Y-X)\n"
            "n, x, a, y, b = map(int, input().split())\n"
            "if a == b:\n"
            "    if x == y:\n"
            "        print('YES')\n"
            "    else:\n"
            "        print('NO')\n"
            "else:\n"
            "    u = abs(a - b)\n"
            "    v = n\n"
            "    while v > 0:\n"
            "        u, v = v, u % v\n"
            "    if abs(y - x) % u == 0:\n"
            "        print('YES')\n"
            "    else:\n"
            "        print('NO')"
        ),
        "starterCode": (
            "n, x, a, y, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("10 2 3 6 1", 1),
            ("12 1 5 4 1", 1),
            ("8 3 4 3 4", 1),
            ("8 2 4 5 4", 1),
            ("1000000000000 12345 77777 54321 11111", 2),
            ("1000000000000 1 1000000001 2 1", 2),
            ("999999999989 123456789 987654321 555555555 111111111", 2),
            ("1000000000000 0 8 4 4", 2),
            ("1000000000000 3 16 10 8", 2),
            ("720720720720 100 140 240 20", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM THOI-GIAN (8 bài: TG088 - TG095)
    # ------------------------------------------------------------------

    # 15. TG088
    {
        "id": "TG088",
        "title": "Tính giờ kết thúc chương trình có cộng ngày",
        "filename": "CONGTHOILUONGGIO.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Đài truyền hình địa phương tại phường Hải Châu phát sóng trực tiếp một chuỗi phim tài "
            "liệu thiếu nhi bắt đầu lúc H giờ M phút S giây. Tổng thời lượng phát sóng kéo dài P "
            "phút G giây và có thể kéo sang ngày hôm sau hoặc nhiều ngày sau. Người biên tập cần "
            "hiển thị thời điểm kết thúc theo định dạng HH:MM:SS kèm số ngày bước sang (+D) ở phía "
            "sau. Hãy tính chuỗi thời gian kết thúc chính xác này."
        ),
        "requirement": (
            "Cho giờ bắt đầu H, M, S (0 <= H < 24, 0 <= M, S < 60) và thời lượng P phút, G giây. "
            "Tính giờ kết thúc định dạng HH:MM:SS và số ngày bước sang D dưới dạng 'HH:MM:SS +D'."
        ),
        "inputDesc": "Dòng đầu chứa ba số nguyên H, M, S. Dòng thứ hai chứa hai số nguyên P và G.",
        "outputDesc": "In ra chuỗi định dạng HH:MM:SS +D (luôn đủ 2 chữ số cho giờ, phút, giây).",
        "constraints": "0 <= H <= 23; 0 <= M, S <= 59; 0 <= P <= 10^4; 0 <= G <= 59.",
        "subtests": [
            "Subtest 1 (40%): 0 <= P <= 120.",
            "Subtest 2 (60%): 0 <= P <= 10^4.",
        ],
        "examples": [
            {
                "input": "22 45 30\n95 40",
                "explanation": (
                    "Đổi 22:45:30 ra 81930 giây, cộng thêm 95 phút 40 giây (5740 giây) thành 87670 giây. "
                    "Vì một ngày có 86400 giây nên bước sang 1 ngày và dư 1270 giây = 00:21:10, in 00:21:10 +1."
                ),
            },
            {
                "input": "8 15 5\n45 55",
                "explanation": (
                    "Cộng 45 phút 55 giây vào 08:15:05 cho đúng 09:01:00 trong cùng ngày (0 ngày cộng thêm). "
                    "Do đó chuỗi thời gian kết thúc là 09:01:00 +0."
                ),
            },
        ],
        "steps": [
            "Đọc H, M, S và P, G; đổi tất cả về tổng số giây tong = H * 3600 + M * 60 + S + P * 60 + G.",
            "Tính số ngày bước sang ngay = tong // 86400 và số giây còn lại trong ngày du = tong % 86400.",
            "Tách giờ = du // 3600, phút = (du % 3600) // 60, giây = du % 60 rồi định dạng đủ 2 chữ số và in kèm +ngay.",
        ],
        "solution": (
            "# Quy đổi toàn bộ mốc đầu và thời lượng sang giây rồi chia cho 86400\n"
            "h, m, s = map(int, input().split())\n"
            "p, g = map(int, input().split())\n"
            "tong = h * 3600 + m * 60 + s + p * 60 + g\n"
            "ngay = tong // 86400\n"
            "du = tong % 86400\n"
            "hh = du // 3600\n"
            "mm = (du % 3600) // 60\n"
            "ss = du % 60\n"
            "print(f'{hh:02d}:{mm:02d}:{ss:02d} +{ngay}')"
        ),
        "starterCode": (
            "h, m, s = map(int, input().split())\n"
            "p, g = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("22 45 30\n95 40", 1),
            ("8 15 5\n45 55", 1),
            ("23 59 59\n0 1", 1),
            ("0 0 0\n60 0", 1),
            ("12 30 45\n1440 0", 2),
            ("23 59 59\n10000 59", 2),
            ("0 0 1\n5000 59", 2),
            ("14 20 10\n2880 50", 2),
            ("6 5 4\n7200 56", 2),
            ("19 49 39\n9999 21", 2),
        ],
    },

    # 16. TG089
    {
        "id": "TG089",
        "title": "Xác định quý và thứ tự ngày trong năm",
        "filename": "QUYVANGAYTRONGNAM.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Sổ theo dõi kế hoạch nhỏ của Trường Tiểu học Huỳnh Ngọc Huệ ghi nhận mỗi đợt thu gom "
            "giấy vụn theo ngày D, tháng M, năm Y. Để tổng hợp báo cáo thi đua theo từng quý (Quý 1: "
            "tháng 1–3, Quý 2: tháng 4–6, Quý 3: tháng 7–9, Quý 4: tháng 10–12) và đánh dấu mốc thời "
            "gian từ đầu năm, cô tổng phụ trách cần biết ngày D/M/Y thuộc quý mấy và là ngày thứ "
            "bao nhiêu trong năm Y (có tính đúng năm nhuận). Hai số liệu đó là bao nhiêu?"
        ),
        "requirement": (
            "Cho ngày D, tháng M, năm Y hợp lệ theo lịch dương. Tính số thứ tự quý (1..4) và số thứ "
            "tự của ngày đó tính từ ngày 1/1 của năm Y (1..366)."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên dương D, M, Y cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là quý và thứ tự ngày trong năm.",
        "constraints": "1900 <= Y <= 2500; D/M/Y là ngày hợp lệ.",
        "subtests": [
            "Subtest 1 (40%): 2000 <= Y <= 2030.",
            "Subtest 2 (60%): 1900 <= Y <= 2500.",
        ],
        "examples": [
            {
                "input": "1 3 2024",
                "explanation": (
                    "Tháng 3 thuộc Quý 1, và năm 2024 là năm nhuận nên tháng 2 có 29 ngày. "
                    "Tổng số ngày trước ngày 1/3 là 31 + 29 = 60, cộng thêm 1 cho ngày thứ 61, in 1 61."
                ),
            },
            {
                "input": "15 10 2025",
                "explanation": (
                    "Tháng 10 thuộc Quý 4; năm 2025 không nhuận nên 9 tháng đầu có tổng 273 ngày. "
                    "Cộng thêm 15 ngày trong tháng 10 ta được ngày thứ 288, kết quả là 4 288."
                ),
            },
        ],
        "steps": [
            "Đọc D, M, Y và xác định số quý bằng công thức quy = (M - 1) // 3 + 1.",
            "Kiểm tra năm nhuận: Y chia hết cho 400 hoặc (Y chia hết cho 4 và không chia hết cho 100) để đặt số ngày tháng 2 là 29 hoặc 28.",
            "Cộng dồn số ngày của các tháng từ 1 đến M - 1 rồi cộng thêm D để thu được thứ tự ngày trong năm.",
        ],
        "solution": (
            "# Xác định quý và cộng dồn số ngày của các tháng trước tháng M\n"
            "d, m, y = map(int, input().split())\n"
            "quy = (m - 1) // 3 + 1\n"
            "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "ngay_thang = [31, 29 if nhuan else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "thu_tu = d\n"
            "for i in range(m - 1):\n"
            "    thu_tu += ngay_thang[i]\n"
            "print(quy, thu_tu)"
        ),
        "starterCode": (
            "d, m, y = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 3 2024", 1),
            ("15 10 2025", 1),
            ("1 1 2026", 1),
            ("31 12 2024", 1),
            ("31 12 1900", 2),
            ("31 12 2000", 2),
            ("29 2 2400", 2),
            ("1 7 2100", 2),
            ("19 5 2026", 2),
            ("2 9 2500", 2),
        ],
    },

    # 17. TG090
    {
        "id": "TG090",
        "title": "Xác định ca trực hiện tại và thời gian còn lại",
        "filename": "CHIAKIPTRUC.PY",
        "difficulty": "easy",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": False,
        "story": (
            "Trạm quan trắc thời tiết phường Sơn Trà chia một ngày làm các ca trực liên tiếp bắt "
            "đầu từ đúng 00:00, mỗi ca kéo dài D phút (ca cuối cùng trong ngày có thể ngắn hơn nếu "
            "1440 không chia hết cho D). Các ca được đánh số từ 1 trở đi. Khi đồng hồ chỉ đúng H "
            "giờ M phút, kỹ thuật viên cần xem bảng thông báo ghi rõ hiện đang ở ca số mấy và còn "
            "bao nhiêu phút nữa mới kết thúc ca này (không vượt quá 24:00). Hãy in dòng thông báo "
            "theo mẫu 'Ca X - con Y phut'."
        ),
        "requirement": (
            "Cho độ dài ca trực D (phút) và thời điểm H giờ M phút trong ngày (0 <= H <= 23, "
            "0 <= M <= 59). Tìm số thứ tự ca hiện tại X và số phút còn lại Y đến hết ca (chặn tối "
            "đa tới phút 1440 cuối ngày), in theo định dạng 'Ca X - con Y phut'."
        ),
        "inputDesc": "Gồm một dòng chứa ba số nguyên D, H, M cách nhau bởi dấu cách.",
        "outputDesc": "In ra dòng văn bản theo đúng mẫu 'Ca X - con Y phut'.",
        "constraints": "15 <= D <= 240; 0 <= H <= 23; 0 <= M <= 59.",
        "subtests": [
            "Subtest 1 (40%): D chia hết 1440.",
            "Subtest 2 (60%): 15 <= D <= 240 bất kỳ.",
        ],
        "examples": [
            {
                "input": "60 8 25",
                "explanation": (
                    "Thời điểm 08:25 ứng với 505 phút từ 00:00; chia cho 60 phút mỗi ca được thương 8 nên đang ở ca thứ 9 (từ 08:00 đến 09:00). "
                    "Số phút còn lại của ca 9 là 540 - 505 = 35 phút, in Ca 9 - con 35 phut."
                ),
            },
            {
                "input": "100 23 30",
                "explanation": (
                    "Lúc 23:30 là phút thứ 1410, thuộc ca thứ 15 (bắt đầu từ phút 1400). "
                    "Do ngày kết thúc ở phút 1440 (sớm hơn 1500) nên chỉ còn 1440 - 1410 = 30 phút, in Ca 15 - con 30 phut."
                ),
            },
        ],
        "steps": [
            "Đổi thời điểm H:M sang số phút tính từ đầu ngày: t = H * 60 + M.",
            "Tính số thứ tự ca hiện tại ca = t // D + 1 và mốc kết thúc của ca đó là kt = min(ca * D, 1440).",
            "Tính số phút còn lại con = kt - t rồi in theo đúng khuôn 'Ca {ca} - con {con} phut'.",
        ],
        "solution": (
            "# Đổi sang số phút trong ngày để tính số thứ tự ca và phút còn lại (chặn ở 1440)\n"
            "d, h, m = map(int, input().split())\n"
            "t = h * 60 + m\n"
            "ca = t // d + 1\n"
            "kt = ca * d\n"
            "if kt > 1440:\n"
            "    kt = 1440\n"
            "con = kt - t\n"
            "print(f'Ca {ca} - con {con} phut')"
        ),
        "starterCode": (
            "d, h, m = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("60 8 25", 1),
            ("120 0 0", 1),
            ("90 14 30", 1),
            ("45 23 59", 1),
            ("100 23 30", 2),
            ("70 11 40", 2),
            ("240 20 0", 2),
            ("15 23 45", 2),
            ("137 22 50", 2),
            ("200 23 55", 2),
        ],
    },

    # 18. TG091
    {
        "id": "TG091",
        "title": "Khoảng thời gian giữa hai mốc đồng hồ trong chu kỳ 24 giờ",
        "filename": "KHOANGCACHHAIMOC.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trên chuyến tàu thống nhất đi qua ga Đà Nẵng ở phường Thanh Khê, đồng hồ điện tử ghi "
            "giờ tàu khởi hành là h1:m1:s1 và giờ tàu đến ga kế tiếp là h2:m2:s2. Biết rằng mỗi "
            "chặng chạy luôn kéo dài ít nhất 1 giây và chưa tới trọn 24 giờ; vì vậy nếu mốc đến "
            "nhỏ hơn hoặc bằng mốc đi thì tàu đã chạy xuyên qua nửa đêm sang ngày hôm sau. Hãy "
            "tính chính xác thời gian di chuyển của chặng tàu theo giờ, phút và giây."
        ),
        "requirement": (
            "Cho hai mốc thời gian (h1, m1, s1) và (h2, m2, s2) trên đồng hồ 24 giờ. Tính khoảng "
            "thời gian trôi qua từ mốc 1 đến mốc 2 (nếu mốc 2 <= mốc 1 thì cộng thêm 24 giờ) theo 3 số giờ, phút, giây."
        ),
        "inputDesc": "Dòng đầu chứa ba số h1, m1, s1. Dòng thứ hai chứa ba số h2, m2, s2.",
        "outputDesc": "In ra ba số nguyên cách nhau một dấu cách là số giờ, phút và giây của khoảng thời gian.",
        "constraints": "0 <= h1, h2 <= 23; 0 <= m1, m2, s1, s2 <= 59.",
        "subtests": [
            "Subtest 1 (40%): Mốc 2 luôn lớn hơn mốc 1 (cùng ngày).",
            "Subtest 2 (60%): Mốc 2 có thể sớm hơn hoặc bằng mốc 1 (qua nửa đêm).",
        ],
        "examples": [
            {
                "input": "21 30 45\n2 15 20",
                "explanation": (
                    "Vì 02:15:20 sớm hơn 21:30:45 nên tàu chạy qua 00:00:00 sang hôm sau. "
                    "Khoảng cách bằng (86400 - 77445) + 8120 = 17075 giây, đổi ra được 4 giờ 44 phút 35 giây, in 4 44 35."
                ),
            },
            {
                "input": "8 10 0\n10 25 30",
                "explanation": (
                    "Hai mốc ở trong cùng một buổi sáng, chênh nhau đúng 2 giờ 15 phút 30 giây. "
                    "Chương trình in ra 2 15 30."
                ),
            },
        ],
        "steps": [
            "Đổi cả hai mốc thời gian về số giây tính từ 00:00:00 là t1 và t2.",
            "Tính hiệu hieu = t2 - t1; nếu hieu <= 0 thì cộng thêm 86400 giây (một ngày đầy đủ).",
            "Chuyển hieu về bộ ba giờ = hieu // 3600, phút = (hieu % 3600) // 60, giây = hieu % 60 rồi in ra.",
        ],
        "solution": (
            "# Đổi hai mốc sang giây và cộng 86400 nếu mốc sau nhỏ hơn hoặc bằng mốc trước\n"
            "h1, m1, s1 = map(int, input().split())\n"
            "h2, m2, s2 = map(int, input().split())\n"
            "t1 = h1 * 3600 + m1 * 60 + s1\n"
            "t2 = h2 * 3600 + m2 * 60 + s2\n"
            "hieu = t2 - t1\n"
            "if hieu <= 0:\n"
            "    hieu += 86400\n"
            "print(hieu // 3600, (hieu % 3600) // 60, hieu % 60)"
        ),
        "starterCode": (
            "h1, m1, s1 = map(int, input().split())\n"
            "h2, m2, s2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("8 10 0\n10 25 30", 1),
            ("0 0 0\n23 59 59", 1),
            ("6 15 20\n6 15 21", 1),
            ("12 0 0\n15 45 10", 1),
            ("21 30 45\n2 15 20", 2),
            ("23 59 59\n0 0 0", 2),
            ("10 10 10\n10 10 10", 2),
            ("18 45 50\n18 45 49", 2),
            ("23 0 1\n0 59 59", 2),
            ("14 33 27\n7 12 58", 2),
        ],
    },

    # 19. TG092
    {
        "id": "TG092",
        "title": "Đếm số ngày Chủ Nhật và Thứ Sáu ngày 13 trong năm",
        "filename": "DEMCNVATHUSAU13.PY",
        "difficulty": "medium",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Khi thiết kế tờ lịch treo tường năm Y cho phòng truyền thống Trường Tiểu học Huỳnh Ngọc Huệ "
            "Ngọc Huệ, cô văn thư đã biết ngày mùng 1 tháng 1 của năm Y rơi vào thứ W (quy ước 2 "
            "là Thứ Hai, 3 là Thứ Ba, ..., 7 là Thứ Bảy và 8 là Chủ Nhật). Cô muốn kiểm tra nhanh "
            "hai số liệu thú vị trên tờ lịch cả năm: năm Y có tổng cộng bao nhiêu ngày Chủ Nhật và "
            "có bao nhiêu ngày Thứ Sáu rơi đúng vào ngày 13 của tháng?"
        ),
        "requirement": (
            "Cho năm dương lịch Y và thứ W (2..8) của ngày 1/1 năm Y. Đếm tổng số ngày Chủ Nhật "
            "trong cả năm Y và số tháng trong năm Y có ngày 13 rơi vào Thứ Sáu."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương Y và W cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số ngày Chủ Nhật và số ngày Thứ Sáu ngày 13.",
        "constraints": "1900 <= Y <= 2500; 2 <= W <= 8.",
        "subtests": [
            "Subtest 1 (40%): 2020 <= Y <= 2030.",
            "Subtest 2 (60%): 1900 <= Y <= 2500.",
        ],
        "examples": [
            {
                "input": "2026 5",
                "explanation": (
                    "Năm 2026 không nhuận (365 ngày) và ngày 1/1 là Thứ Năm (W = 5) nên có 52 ngày Chủ Nhật. "
                    "Duyệt 12 tháng thấy các ngày 13/2, 13/3 và 13/11 đều là Thứ Sáu, tổng cộng 3 ngày nên in 52 3."
                ),
            },
            {
                "input": "2024 2",
                "explanation": (
                    "Năm 2024 nhuận (366 ngày) bắt đầu bằng Thứ Hai (W = 2) nên hai ngày dư cuối năm là Thứ Hai và Thứ Ba, vẫn có 52 Chủ Nhật. "
                    "Trong năm có 2 ngày Thứ Sáu ngày 13 (13/9 và 13/12), cho kết quả 52 2."
                ),
            },
        ],
        "steps": [
            "Xác định năm Y có phải năm nhuận hay không để lập bảng số ngày của 12 tháng.",
            "Đổi thứ W (2..8) sang chỉ số 0..6 (0=Thứ Hai, ..., 4=Thứ Sáu, 6=Chủ Nhật).",
            "Duyệt từng tháng m và từng ngày d trong năm, cập nhật thứ hiện tại: đếm khi thứ == 6 (Chủ Nhật) và khi d == 13 đồng thời thứ == 4 (Thứ Sáu).",
        ],
        "solution": (
            "# Duyệt toàn bộ 365 hoặc 366 ngày trong năm Y để đếm Chủ Nhật và Thứ Sáu ngày 13\n"
            "y, w = map(int, input().split())\n"
            "nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "ngay_thang = [31, 29 if nhuan else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]\n"
            "thu = w - 2\n"
            "so_cn = 0\n"
            "so_t6_13 = 0\n"
            "for sl in ngay_thang:\n"
            "    for d in range(1, sl + 1):\n"
            "        if thu == 6:\n"
            "            so_cn += 1\n"
            "        if d == 13 and thu == 4:\n"
            "            so_t6_13 += 1\n"
            "        thu = (thu + 1) % 7\n"
            "print(so_cn, so_t6_13)"
        ),
        "starterCode": (
            "y, w = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2026 5", 1),
            ("2024 2", 1),
            ("2023 8", 1),
            ("2028 7", 1),
            ("1900 2", 2),
            ("2000 7", 2),
            ("2100 6", 2),
            ("2400 7", 2),
            ("2027 6", 2),
            ("2500 3", 2),
        ],
    },

    # 20. TG093
    {
        "id": "TG093",
        "title": "Tìm ngày tháng năm sau khi cộng K ngày rất lớn",
        "filename": "CONGNHIEUNGAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "string",
        "largeLimit": True,
        "story": (
            "Trung tâm lưu trữ dữ liệu thiên văn mô phỏng ở phường Hòa Khánh cần tính ngày dương "
            "lịch chính xác sau đúng K ngày kể từ mốc xuất phát D/M/Y. Khi mô phỏng các chu kỳ sao "
            "chổi dài hàng trăm nghìn năm, giá trị K có thể lên tới 10^9 ngày nên không thể cộng "
            "từng ngày một. Biết rằng lịch dương lặp lại chính xác sau mỗi chu kỳ 400 năm gồm "
            "146 097 ngày, hãy tính ngày đích định dạng DD/MM/YYYY."
        ),
        "requirement": (
            "Cho ngày dương lịch hợp lệ D, M, Y và số nguyên dương K. Tìm ngày tháng năm sau đúng "
            "K ngày kể từ D/M/Y, in theo định dạng DD/MM/YYYY."
        ),
        "inputDesc": "Gồm một dòng chứa bốn số nguyên dương D, M, Y, K cách nhau bởi dấu cách.",
        "outputDesc": "In ra ngày đích theo định dạng DD/MM/YYYY (ngày và tháng luôn có 2 chữ số).",
        "constraints": "1900 <= Y <= 2500; 1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 1 <= K <= 10 000.",
            "Subtest 2 (60%): 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "28 2 2024 2",
                "explanation": (
                    "Năm 2024 là năm nhuận nên sau ngày 28/02 là ngày 29/02, rồi thêm 1 ngày nữa sang ngày 01/03/2024. "
                    "Kết quả in ra là 01/03/2024."
                ),
            },
            {
                "input": "1 1 2026 365",
                "explanation": (
                    "Năm 2026 không nhuận có đúng 365 ngày. "
                    "Cộng đúng 365 ngày từ 01/01/2026 sẽ tới ngày 01/01/2027."
                ),
            },
        ],
        "steps": [
            "Nhận xét trong lịch dương, cứ đúng 400 năm có 97 năm nhuận và 303 năm thường, tổng cộng chính xác 146097 ngày.",
            "Cộng thẳng K // 146097 * 400 vào năm Y và chỉ giữ lại phần dư K = K % 146097 (< 400 năm).",
            "Tiếp theo nhảy qua từng năm trọn (365 hoặc 366 ngày) và từng tháng còn lại để tìm chính xác D, M, Y đích rồi định dạng DD/MM/YYYY.",
        ],
        "solution": (
            "# Nhảy tắt theo chu kỳ lịch dương 400 năm = 146097 ngày rồi bước qua phần dư\n"
            "d, m, y, k = map(int, input().split())\n"
            "chu_ky = 146097\n"
            "y += (k // chu_ky) * 400\n"
            "k %= chu_ky\n"
            "while k > 0:\n"
            "    nhuan = (y % 400 == 0) or (y % 4 == 0 and y % 100 != 0)\n"
            "    if m == 2:\n"
            "        so_ngay = 29 if nhuan else 28\n"
            "    elif m in (4, 6, 9, 11):\n"
            "        so_ngay = 30\n"
            "    else:\n"
            "        so_ngay = 31\n"
            "    con_thang = so_ngay - d\n"
            "    if k <= con_thang:\n"
            "        d += k\n"
            "        k = 0\n"
            "    else:\n"
            "        k -= (con_thang + 1)\n"
            "        d = 1\n"
            "        m += 1\n"
            "        if m > 12:\n"
            "            m = 1\n"
            "            y += 1\n"
            "print(f'{d:02d}/{m:02d}/{y:04d}')"
        ),
        "starterCode": (
            "d, m, y, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("28 2 2024 2", 1),
            ("1 1 2026 365", 1),
            ("31 12 2025 1", 1),
            ("15 8 2020 1000", 1),
            ("29 2 2024 146097", 2),
            ("1 1 2000 1000000", 2),
            ("1 1 2026 1000000000", 2),
            ("28 2 2100 1", 2),
            ("15 6 1999 987654321", 2),
            ("31 12 2499 500000000", 2),
        ],
    },

    # 21. TG094
    {
        "id": "TG094",
        "title": "Đếm số năm nhuận và tổng số ngày trong khoảng năm lớn",
        "filename": "NAMNHUANVATONGNGAY.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Ban biên soạn từ điển niên đại lịch sử cần công cụ tính siêu nhanh cho khoảng thời "
            "gian từ đầu năm Y1 đến hết năm Y2 theo quy tắc lịch dương (năm nhuận là năm chia hết "
            "cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100). Với hai mốc năm Y1, Y2 "
            "có thể lên tới 10^12, hãy tính xem trong đoạn năm [Y1, Y2] có bao nhiêu năm nhuận và "
            "tổng cộng bao nhiêu ngày dương lịch."
        ),
        "requirement": (
            "Cho hai năm nguyên dương Y1 <= Y2. Tính số lượng năm nhuận trong đoạn [Y1, Y2] và "
            "tổng số ngày của tất cả các năm từ Y1 đến Y2."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương Y1 và Y2 cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số năm nhuận và tổng số ngày trong [Y1, Y2].",
        "constraints": "1 <= Y1 <= Y2 <= 10^12.",
        "subtests": [
            "Subtest 1 (40%): 1 <= Y1 <= Y2 <= 10^4.",
            "Subtest 2 (60%): 1 <= Y1 <= Y2 <= 10^12.",
        ],
        "examples": [
            {
                "input": "2020 2024",
                "explanation": (
                    "Trong 5 năm từ 2020 đến 2024 có 2 năm nhuận là 2020 và 2024. "
                    "Tổng số ngày bằng 5 × 365 + 2 = 1827, do đó chương trình in 2 1827."
                ),
            },
            {
                "input": "1899 1901",
                "explanation": (
                    "Năm 1900 chia hết cho 100 nhưng không chia hết cho 400 nên không phải năm nhuận. "
                    "Cả 3 năm 1899, 1900 và 1901 đều có 365 ngày nên có 0 năm nhuận và 1095 ngày, in 0 1095."
                ),
            },
        ],
        "steps": [
            "Số năm nhuận từ năm 1 đến năm y bất kỳ tính bằng công thức O(1): f(y) = y // 4 - y // 100 + y // 400.",
            "Số năm nhuận trong đoạn [Y1, Y2] là so_nhuan = f(Y2) - f(Y1 - 1).",
            "Mỗi năm có ít nhất 365 ngày và mỗi năm nhuận thêm 1 ngày, nên tổng số ngày = (Y2 - Y1 + 1) * 365 + so_nhuan.",
        ],
        "solution": (
            "# Đếm số năm nhuận bằng công thức bù trừ O(1) rồi suy ra tổng số ngày\n"
            "y1, y2 = map(int, input().split())\n"
            "a = y1 - 1\n"
            "nhuan2 = y2 // 4 - y2 // 100 + y2 // 400\n"
            "nhuan1 = a // 4 - a // 100 + a // 400\n"
            "so_nhuan = nhuan2 - nhuan1\n"
            "tong_ngay = (y2 - y1 + 1) * 365 + so_nhuan\n"
            "print(so_nhuan, tong_ngay)"
        ),
        "starterCode": (
            "y1, y2 = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2020 2024", 1),
            ("1899 1901", 1),
            ("2000 2000", 1),
            ("1900 2000", 1),
            ("1 10000", 2),
            ("2026 1000000", 2),
            ("1 1000000000000", 2),
            ("500000000000 1000000000000", 2),
            ("999999999900 1000000000000", 2),
            ("123456789012 987654321098", 2),
        ],
    },

    # 22. TG095
    {
        "id": "TG095",
        "title": "Thời điểm ít nhất hai thiết bị hải đăng cùng phát tín hiệu",
        "filename": "HAIDANGCHOPCHUNG.PY",
        "difficulty": "hard",
        "category": "thoi-gian",
        "outputType": "multi_num",
        "largeLimit": True,
        "story": (
            "Trên ngọn hải đăng Tiên Sa ở bán đảo Sơn Trà có ba thiết bị phát tín hiệu tự động "
            "cùng khởi động ở giây 0: đèn chính chớp mỗi A giây, đèn phụ chớp mỗi B giây và còi "
            "sương mù hú mỗi C giây. Trong khoảng thời gian theo dõi từ giây thứ L đến giây thứ R "
            "(có thể lên tới 10^12), trạm trực muốn đếm xem có bao nhiêu giây có ít nhất hai thiết "
            "bị cùng hoạt động một lúc và bao nhiêu giây cả ba thiết bị đồng loạt cùng hoạt động?"
        ),
        "requirement": (
            "Cho năm số nguyên dương L, R, A, B, C. Đếm số lượng giây t trong đoạn [L, R] chia hết "
            "cho ít nhất 2 trong 3 số A, B, C và số lượng giây t trong [L, R] chia hết cho cả 3 số."
        ),
        "inputDesc": "Gồm một dòng chứa năm số nguyên dương L, R, A, B, C cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách là số giây có ít nhất 2 thiết bị cùng hoạt động và số giây cả 3 cùng hoạt động.",
        "constraints": "1 <= L <= R <= 10^12; 1 <= A, B, C <= 10^4.",
        "subtests": [
            "Subtest 1 (40%): 1 <= L <= R <= 10^4; 1 <= A, B, C <= 100.",
            "Subtest 2 (60%): 1 <= L <= R <= 10^12; 1 <= A, B, C <= 10^4.",
        ],
        "examples": [
            {
                "input": "1 24 2 3 4",
                "explanation": (
                    "Bội chung của (2, 3) là bội 6 (4 giây: 6, 12, 18, 24); của (2, 4) là bội 4 (6 giây); của (3, 4) và cả ba là bội 12 (2 giây: 12, 24). "
                    "Hợp lại có 8 giây ít nhất 2 thiết bị chạy (4, 6, 8, 12, 16, 18, 20, 24) và 2 giây cả 3 chạy, in 8 2."
                ),
            },
            {
                "input": "10 35 3 5 6",
                "explanation": (
                    "Trong đoạn [10, 35], các bội của 15 là 15, 30; bội của 30 là 30; bội của 6 là 12, 18, 24, 30. "
                    "Có 5 giây có từ 2 thiết bị trở lên (12, 15, 18, 24, 30) và 1 giây cả 3 cùng chạy (30), kết quả là 5 1."
                ),
            },
        ],
        "steps": [
            "Tính bội chung nhỏ nhất của từng cặp ab = lcm(A, B), bc = lcm(B, C), ac = lcm(A, C) và bộ ba abc = lcm(ab, C).",
            "Số bội của một số M trong đoạn [L, R] tính theo công thức R // M - (L - 1) // M.",
            "Số giây cả 3 cùng chạy là cABC; theo bù trừ, số giây có ít nhất 2 thiết bị cùng chạy là cAB + cBC + cAC - 2 * cABC.",
        ],
        "solution": (
            "# Đếm bằng nguyên lý bù trừ trên các bội chung đôi và bội chung ba trong [L, R]\n"
            "l, r, a, b, c = map(int, input().split())\n"
            "x, y = a, b\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "ab = (a // x) * b\n"
            "x, y = b, c\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "bc = (b // x) * c\n"
            "x, y = a, c\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "ac = (a // x) * c\n"
            "x, y = ab, c\n"
            "while y > 0:\n"
            "    x, y = y, x % y\n"
            "abc = (ab // x) * c\n"
            "l1 = l - 1\n"
            "cab = r // ab - l1 // ab\n"
            "cbc = r // bc - l1 // bc\n"
            "cac = r // ac - l1 // ac\n"
            "cabc = r // abc - l1 // abc\n"
            "it_nhat_2 = cab + cbc + cac - 2 * cabc\n"
            "print(it_nhat_2, cabc)"
        ),
        "starterCode": (
            "l, r, a, b, c = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("1 24 2 3 4", 1),
            ("10 35 3 5 6", 1),
            ("1 100 5 7 11", 1),
            ("50 200 6 10 15", 1),
            ("1 1000000000000 12 18 24", 2),
            ("1000000 1000000000000 9973 9967 9949", 2),
            ("123456789 987654321012 36 48 60", 2),
            ("500000000000 1000000000000 100 150 250", 2),
            ("1 1000000000000 1 1 1", 2),
            ("999999000000 1000000000000 1000 2000 3000", 2),
        ],
    },

    # ------------------------------------------------------------------
    # NHÓM DEM-TO-HOP (8 bài: DT088 - DT095)
    # ------------------------------------------------------------------

    # 23. DT088
    {
        "id": "DT088",
        "title": "Số cách lập đội văn nghệ ba bạn có cả nam và nữ",
        "filename": "CHONDOINAMNU.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Để tham gia hội diễn văn nghệ chào mừng ngày nhà giáo tại Trường Tiểu học Huỳnh Ngọc Huệ "
            "Huệ, lớp 5A có A bạn nam và B bạn nữ cùng đăng ký vào nhóm tam ca. Cô âm nhạc yêu cầu "
            "nhóm tam ca gồm đúng 3 bạn và phải có đủ cả nam lẫn nữ (tức là 2 nam 1 nữ hoặc 1 nam "
            "2 nữ). Biết mỗi bạn chỉ có thể xuất hiện một lần trong nhóm, hỏi cô có tất cả bao nhiêu "
            "cách chọn ra một nhóm tam ca hợp lệ?"
        ),
        "requirement": (
            "Cho số bạn nam A và số bạn nữ B. Đếm số cách chọn một nhóm 3 bạn gồm (2 nam, 1 nữ) "
            "hoặc (1 nam, 2 nữ)."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương A và B cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là tổng số cách chọn nhóm 3 bạn hợp lệ.",
        "constraints": "1 <= A, B <= 10^4; A + B >= 3.",
        "subtests": [
            "Subtest 1 (40%): 1 <= A, B <= 50.",
            "Subtest 2 (60%): 1 <= A, B <= 10^4.",
        ],
        "examples": [
            {
                "input": "3 2",
                "explanation": (
                    "Chọn 2 nam trong 3 bạn và 1 nữ trong 2 bạn có 3 × 2 = 6 cách. "
                    "Chọn 1 nam và 2 nữ có 3 × 1 = 3 cách, tổng cộng có 6 + 3 = 9 cách chọn."
                ),
            },
            {
                "input": "4 4",
                "explanation": (
                    "Số cách chọn 2 nam 1 nữ là 6 × 4 = 24 cách, và số cách chọn 1 nam 2 nữ cũng là 4 × 6 = 24 cách. "
                    "Cộng hai trường hợp lại thu được 48 cách."
                ),
            },
        ],
        "steps": [
            "Đọc số lượng nam A và nữ B.",
            "Tính số cách chọn 2 nam 1 nữ bằng (A * (A - 1) // 2) * B và số cách chọn 1 nam 2 nữ bằng A * (B * (B - 1) // 2).",
            "Cộng hai giá trị trên (tương đương A * B * (A + B - 2) // 2) rồi in ra kết quả.",
        ],
        "solution": (
            "# Đếm tổ hợp trực tiếp cho hai trường hợp (2 nam, 1 nữ) và (1 nam, 2 nữ)\n"
            "a, b = map(int, input().split())\n"
            "c1 = (a * (a - 1) // 2) * b\n"
            "c2 = a * (b * (b - 1) // 2)\n"
            "print(c1 + c2)"
        ),
        "starterCode": (
            "a, b = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 2", 1),
            ("4 4", 1),
            ("1 2", 1),
            ("10 15", 1),
            ("100 200", 2),
            ("1000 1000", 2),
            ("10000 10000", 2),
            ("1 10000", 2),
            ("9999 5000", 2),
            ("7777 8888", 2),
        ],
    },

    # 24. DT089
    {
        "id": "DT089",
        "title": "Đếm hình vuông và hình chữ nhật không vuông trên lưới",
        "filename": "HINHVUONGVAHCN.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong giờ học mỹ thuật tạo hình tại phường An Hải, các bạn kẻ một bảng lưới ô vuông "
            "đơn vị gồm M hàng và N cột. Cô giáo đặt câu hỏi rèn tư duy đếm hình: dọc theo các "
            "đường kẻ của bảng lưới đó, có tất cả bao nhiêu hình vuông các kích cỡ (1×1, 2×2, ...) "
            "và có bao nhiêu hình chữ nhật có chiều dài khác chiều rộng (tức không phải hình vuông)? "
            "Hai con số em tìm được là bao nhiêu?"
        ),
        "requirement": (
            "Cho kích thước bảng lưới M hàng × N cột. Tính số hình vuông và số hình chữ nhật không "
            "phải hình vuông tạo thành từ các đường lưới."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương M và N cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số hình vuông và số hình chữ nhật không vuông.",
        "constraints": "1 <= M, N <= 1 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M, N <= 50.",
            "Subtest 2 (60%): 1 <= M, N <= 1 000.",
        ],
        "examples": [
            {
                "input": "2 3",
                "explanation": (
                    "Tổng số hình chữ nhật (kể cả vuông) là (2×3/2) × (3×4/2) = 3 × 6 = 18 hình. "
                    "Trong đó có 2×3 + 1×2 = 8 hình vuông nên còn lại 18 - 8 = 10 hình chữ nhật không vuông, in 8 10."
                ),
            },
            {
                "input": "3 3",
                "explanation": (
                    "Lưới 3×3 có tất cả 6 × 6 = 36 hình chữ nhật, trong đó có 9 + 4 + 1 = 14 hình vuông. "
                    "Số hình chữ nhật không vuông bằng 36 - 14 = 22 nên đáp án là 14 22."
                ),
            },
        ],
        "steps": [
            "Tính tổng số hình chữ nhật (gồm cả hình vuông) bằng công thức (M * (M + 1) // 2) * (N * (N + 1) // 2).",
            "Đếm số hình vuông bằng vòng lặp k từ 1 đến min(M, N): mỗi kích thước k×k đóng góp (M - k + 1) * (N - k + 1) hình vuông.",
            "Lấy tổng số hình chữ nhật trừ đi số hình vuông để ra số hình chữ nhật không vuông rồi in hai kết quả.",
        ],
        "solution": (
            "# Đếm hình vuông theo từng cạnh k rồi trừ khỏi tổng số hình chữ nhật\n"
            "m, n = map(int, input().split())\n"
            "tong_hcn = (m * (m + 1) // 2) * (n * (n + 1) // 2)\n"
            "so_hv = 0\n"
            "gioi_han = m if m < n else n\n"
            "for k in range(1, gioi_han + 1):\n"
            "    so_hv += (m - k + 1) * (n - k + 1)\n"
            "print(so_hv, tong_hcn - so_hv)"
        ),
        "starterCode": (
            "m, n = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("2 3", 1),
            ("3 3", 1),
            ("1 5", 1),
            ("10 15", 1),
            ("100 200", 2),
            ("500 500", 2),
            ("1000 1000", 2),
            ("1 1000", 2),
            ("999 777", 2),
            ("1000 500", 2),
        ],
    },

    # 25. DT090
    {
        "id": "DT090",
        "title": "Đếm cặp số có tổng chẵn và cặp có tổng lẻ",
        "filename": "CAPTONGCHANLE.PY",
        "difficulty": "easy",
        "category": "dem-to-hop",
        "outputType": "multi_num",
        "largeLimit": False,
        "story": (
            "Trong buổi giao lưu câu lạc bộ Toán học phường Hòa Khánh, trên bàn đặt N thẻ số "
            "nguyên dương. Ban tổ chức muốn tính xem nếu rút ngẫu nhiên đúng hai thẻ khác nhau "
            "(không phân biệt thứ tự rút), thì có bao nhiêu cặp thẻ có tổng hai số là số chẵn và "
            "bao nhiêu cặp thẻ có tổng hai số là số lẻ. Với số lượng thẻ lên tới 10^5, em hãy giúp "
            "ban tổ chức tính thật nhanh hai số liệu này."
        ),
        "requirement": (
            "Cho dãy N số nguyên dương. Đếm số cặp chỉ số (i, j) với 1 <= i < j <= N sao cho "
            "a_i + a_j chẵn và số cặp sao cho a_i + a_j lẻ."
        ),
        "inputDesc": "Dòng đầu chứa số nguyên dương N. Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra hai số nguyên cách nhau một dấu cách lần lượt là số cặp tổng chẵn và số cặp tổng lẻ.",
        "constraints": "2 <= N <= 10^5; 1 <= a_i <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5.",
        ],
        "examples": [
            {
                "input": "5\n2 3 4 5 6",
                "explanation": (
                    "Dãy gồm 3 số chẵn (2, 4, 6) và 2 số lẻ (3, 5). "
                    "Số cặp tổng chẵn bằng 3×2/2 + 2×1/2 = 4 cặp, số cặp tổng lẻ bằng 3 × 2 = 6 cặp, in 4 6."
                ),
            },
            {
                "input": "4\n1 3 5 7",
                "explanation": (
                    "Cả bốn số đều là số lẻ nên tổng hai số bất kỳ luôn chẵn. "
                    "Có 4×3/2 = 6 cặp tổng chẵn và 0 cặp tổng lẻ nên kết quả là 6 0."
                ),
            },
        ],
        "steps": [
            "Đọc N và dãy số A, đếm số lượng phần tử chẵn c và phần tử lẻ l.",
            "Tổng hai số là chẵn khi cả hai cùng chẵn hoặc cả hai cùng lẻ: cap_chan = c * (c - 1) // 2 + l * (l - 1) // 2.",
            "Tổng hai số là lẻ khi một số chẵn và một số lẻ: cap_le = c * l; in cap_chan và cap_le.",
        ],
        "solution": (
            "# Đếm số phần tử chẵn và lẻ rồi dùng tổ hợp C(c, 2) + C(l, 2) và c * l\n"
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "chan = 0\n"
            "for x in a:\n"
            "    if x % 2 == 0:\n"
            "        chan += 1\n"
            "le = n - chan\n"
            "cap_chan = chan * (chan - 1) // 2 + le * (le - 1) // 2\n"
            "cap_le = chan * le\n"
            "print(cap_chan, cap_le)"
        ),
        "starterCode": (
            "n = int(input())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("5\n2 3 4 5 6", 1),
            ("4\n1 3 5 7", 1),
            ("2\n10 11", 1),
            ("6\n2 4 6 8 10 1", 1),
            ("1000\n" + " ".join(str(i + 1) for i in range(1000)), 2),
            ("10000\n" + " ".join(["2"] * 10000), 2),
            ("50000\n" + " ".join(str((i * 3) + 1) for i in range(50000)), 2),
            ("100000\n" + " ".join(["1000000"] * 50000 + ["999999"] * 50000), 2),
            ("80000\n" + " ".join(str((i % 5) + 1) for i in range(80000)), 2),
            ("99999\n" + " ".join(str(i + 1) for i in range(99999)), 2),
        ],
    },

    # 26. DT091
    {
        "id": "DT091",
        "title": "Đếm số tam giác nguyên có chu vi P",
        "filename": "DEMTAMGIACCHUVI.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong xưởng thủ công mỹ nghệ xã Hòa Vang, chú nghệ nhân uốn một thanh tre thẳng dài "
            "đúng P xentimét thành khung hình tam giác có độ dài ba cạnh đều là số nguyên dương "
            "a <= b <= c (hai khung có cùng bộ ba cạnh chỉ tính là một mẫu). Để gập được thành tam "
            "giác thật sự, tổng hai cạnh nhỏ hơn phải lớn hơn hẳn cạnh lớn nhất (a + b > c). Chú "
            "nghệ nhân có thể tạo ra bao nhiêu mẫu khung tam giác khác nhau từ thanh tre dài P?"
        ),
        "requirement": (
            "Cho chu vi nguyên dương P. Đếm số bộ ba số nguyên dương (a, b, c) thỏa mãn "
            "1 <= a <= b <= c, a + b + c = P và a + b > c."
        ),
        "inputDesc": "Gồm một dòng duy nhất chứa số nguyên dương P.",
        "outputDesc": "In ra một số nguyên duy nhất là số mẫu tam giác nguyên có chu vi P.",
        "constraints": "3 <= P <= 5 000.",
        "subtests": [
            "Subtest 1 (40%): 3 <= P <= 300.",
            "Subtest 2 (60%): 3 <= P <= 5 000.",
        ],
        "examples": [
            {
                "input": "12",
                "explanation": (
                    "Với chu vi P = 12, các bộ ba cạnh nguyên thỏa mãn a <= b <= c và a + b > c gồm (2, 5, 5), (3, 4, 5) và (4, 4, 4). "
                    "Có tất cả 3 mẫu tam giác khác nhau nên in ra 3."
                ),
            },
            {
                "input": "7",
                "explanation": (
                    "Các bộ cạnh nguyên dương có tổng bằng 7 và thỏa mãn bất đẳng thức tam giác là (1, 3, 3) và (2, 2, 3). "
                    "Chỉ có đúng 2 mẫu hợp lệ nên đáp án là 2."
                ),
            },
        ],
        "steps": [
            "Nhận xét từ a + b > c và a + b + c = P suy ra 2 * c < P, tức cạnh lớn nhất c <= (P - 1) // 2.",
            "Duyệt cạnh nhỏ nhất a từ 1 đến P // 3; khi cố định a, cạnh b phải thỏa b >= a, b <= (P - a) // 2 (do b <= c) và b = P - a - c >= P - a - (P - 1) // 2.",
            "Với mỗi a, cộng số giá trị b hợp lệ max(0, b_max - b_min + 1) vào tổng kết quả trong O(P).",
        ],
        "solution": (
            "# Duyệt cạnh nhỏ nhất a trong [1, P // 3] và đếm nhanh số cạnh b hợp lệ\n"
            "p = int(input())\n"
            "c_max = (p - 1) // 2\n"
            "dem = 0\n"
            "for a in range(1, p // 3 + 1):\n"
            "    b_min = p - a - c_max\n"
            "    if b_min < a:\n"
            "        b_min = a\n"
            "    b_max = (p - a) // 2\n"
            "    if b_max >= b_min:\n"
            "        dem += b_max - b_min + 1\n"
            "print(dem)"
        ),
        "starterCode": (
            "p = int(input())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("12", 1),
            ("7", 1),
            ("3", 1),
            ("4", 1),
            ("100", 2),
            ("301", 2),
            ("1000", 2),
            ("2500", 2),
            ("4999", 2),
            ("5000", 2),
        ],
    },

    # 27. DT092
    {
        "id": "DT092",
        "title": "Đếm số cặp phần tử có độ chênh lệch đúng bằng K",
        "filename": "CAPCHENHLECHK.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Trong buổi hội chợ khoa học phường Cẩm Lệ, có N đội học sinh trưng bày mô hình với "
            "chiều cao đo được lần lượt là a_1, a_2, ..., a_N milimét. Ban giám khảo muốn ghép các "
            "cặp mô hình (i, j) với i < j để trưng bày song song trên bục bậc thang cao lệch nhau "
            "đúng K milimét sao cho độ chênh lệch chiều cao |a_i - a_j| bằng chính xác K. Hỏi có "
            "bao nhiêu cặp mô hình thỏa mãn điều kiện đó?"
        ),
        "requirement": (
            "Cho dãy N số nguyên dương và số nguyên dương K. Đếm số cặp chỉ số (i, j) với "
            "1 <= i < j <= N sao cho |a_i - a_j| == K."
        ),
        "inputDesc": "Dòng đầu chứa hai số nguyên dương N và K. Dòng thứ hai chứa N số nguyên dương cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cặp chỉ số có hiệu tuyệt đối bằng K.",
        "constraints": "2 <= N <= 10^5; 1 <= K <= 10^5; 1 <= a_i <= 10^5.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000; 1 <= K, a_i <= 1 000.",
            "Subtest 2 (60%): 2 <= N <= 10^5; 1 <= K, a_i <= 10^5.",
        ],
        "examples": [
            {
                "input": "6 2\n1 3 5 3 1 7",
                "explanation": (
                    "Trong dãy có hai số 1, hai số 3, một số 5 và một số 7. "
                    "Ghép (1, 3) được 2×2 = 4 cặp, ghép (3, 5) được 2×1 = 2 cặp và ghép (5, 7) được 1×1 = 1 cặp, tổng cộng 7 cặp."
                ),
            },
            {
                "input": "5 3\n2 5 8 5 11",
                "explanation": (
                    "Tần suất các giá trị là 2 (1 lần), 5 (2 lần), 8 (1 lần) và 11 (1 lần). "
                    "Tổng số cặp lệch 3 là 1×2 + 2×1 + 1×1 = 5 cặp."
                ),
            },
        ],
        "steps": [
            "Đọc N, K và dãy A; dùng từ điển cnt đếm số lần xuất hiện của từng giá trị trong A.",
            "Duyệt từng giá trị v xuất hiện trong cnt: vì K >= 1 nên v và v + K luôn khác nhau; nếu (v + K) cũng nằm trong cnt thì cộng cnt[v] * cnt[v + K] vào kết quả.",
            "In tổng số cặp tìm được trong thời gian O(N).",
        ],
        "solution": (
            "# Đếm tần suất bằng từ điển rồi nhân cặp cnt[v] * cnt[v + K] trong O(N)\n"
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "cnt = {}\n"
            "for x in a:\n"
            "    cnt[x] = cnt.get(x, 0) + 1\n"
            "kq = 0\n"
            "for v in cnt:\n"
            "    if v + k in cnt:\n"
            "        kq += cnt[v] * cnt[v + k]\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "a = list(map(int, input().split()))\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 2\n1 3 5 3 1 7", 1),
            ("5 3\n2 5 8 5 11", 1),
            ("4 10\n1 2 3 4", 1),
            ("5 1\n1 2 1 2 1", 1),
            ("1000 5\n" + " ".join(str((i % 20) * 5 + 1) for i in range(1000)), 2),
            ("10000 1\n" + " ".join(["50000"] * 5000 + ["50001"] * 5000), 2),
            ("50000 100\n" + " ".join(str((i % 1000) * 100 + 1) for i in range(50000)), 2),
            ("100000 1\n" + " ".join(["1"] * 50000 + ["2"] * 50000), 2),
            ("80000 99999\n" + " ".join(["1"] * 40000 + ["100000"] * 40000), 2),
            ("100000 7\n" + " ".join(str((i * 13) % 10000 + 1) for i in range(100000)), 2),
        ],
    },

    # 28. DT093
    {
        "id": "DT093",
        "title": "Đếm cách chọn ba thẻ số có thứ tự tổng bằng S",
        "filename": "CHONBO3TONGS.PY",
        "difficulty": "medium",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": False,
        "story": (
            "Tại gian hàng trò chơi dân gian phường Ngũ Hành Sơn có ba chiếc hộp giống nhau, mỗi "
            "hộp đựng đủ các tấm thẻ đánh số từ 1 đến M. Bạn nhỏ chơi trò chơi sẽ rút lần lượt một "
            "thẻ từ hộp thứ nhất (ghi số x), một thẻ từ hộp thứ hai (ghi số y) và một thẻ từ hộp "
            "thứ ba (ghi số z). Người chơi nhận quà thưởng khi tổng ba số x + y + z đúng bằng con "
            "số may mắn S. Hỏi có tất cả bao nhiêu bộ ba có thứ tự (x, y, z) trúng thưởng?"
        ),
        "requirement": (
            "Cho hai số nguyên dương M và S. Đếm số bộ ba có thứ tự (x, y, z) thỏa mãn "
            "1 <= x, y, z <= M và x + y + z = S."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương M và S cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số bộ ba (x, y, z) thỏa mãn điều kiện.",
        "constraints": "1 <= M <= 10^4; 3 <= S <= 30 000.",
        "subtests": [
            "Subtest 1 (40%): 1 <= M <= 100; 3 <= S <= 300.",
            "Subtest 2 (60%): 1 <= M <= 10^4; 3 <= S <= 30 000.",
        ],
        "examples": [
            {
                "input": "3 5",
                "explanation": (
                    "Với các thẻ từ 1 đến 3 có tổng bằng 5, các bộ (x, y, z) hợp lệ gồm (1, 1, 3), (1, 3, 1), (3, 1, 1), "
                    "(1, 2, 2), (2, 1, 2) và (2, 2, 1), tổng cộng 6 bộ."
                ),
            },
            {
                "input": "4 9",
                "explanation": (
                    "Các bộ số thuộc đoạn [1, 4] có tổng bằng 9 gồm 3 hoán vị của (1, 4, 4), 6 hoán vị của (2, 3, 4) và bộ (3, 3, 3). "
                    "Cộng lại có tất cả 3 + 6 + 1 = 10 bộ hợp lệ."
                ),
            },
        ],
        "steps": [
            "Đọc M và S; duyệt giá trị thẻ đầu tiên x từ 1 đến min(M, S - 2).",
            "Khi cố định x, tổng còn lại cho y + z là rem = S - x; do 1 <= y <= M và 1 <= rem - y <= M nên y phải nằm trong đoạn [max(1, rem - M), min(M, rem - 1)].",
            "Nếu cận trên >= cận dưới thì cộng (hi - lo + 1) vào tổng kết quả; in kết quả sau vòng lặp O(M).",
        ],
        "solution": (
            "# Duyệt x từ 1 đến M và đếm O(1) số giá trị y sao cho z = S - x - y thuộc [1, M]\n"
            "m, s = map(int, input().split())\n"
            "kq = 0\n"
            "gioi_x = m if m < s - 2 else s - 2\n"
            "for x in range(1, gioi_x + 1):\n"
            "    rem = s - x\n"
            "    lo = rem - m\n"
            "    if lo < 1:\n"
            "        lo = 1\n"
            "    hi = rem - 1\n"
            "    if hi > m:\n"
            "        hi = m\n"
            "    if hi >= lo:\n"
            "        kq += hi - lo + 1\n"
            "print(kq)"
        ),
        "starterCode": (
            "m, s = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("3 5", 1),
            ("4 9", 1),
            ("1 3", 1),
            ("5 20", 1),
            ("100 150", 2),
            ("1000 1500", 2),
            ("5000 7500", 2),
            ("10000 15000", 2),
            ("10000 30000", 2),
            ("9999 20000", 2),
        ],
    },

    # 29. DT094
    {
        "id": "DT094",
        "title": "Chia N viên kẹo cho ba bạn có giới hạn tối đa mỗi bạn",
        "filename": "CHIAKEOGIOIHANK.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Cô giáo chủ nhiệm lớp 5C Trường Tiểu học Huỳnh Ngọc Huệ có N viên kẹo giống hệt nhau "
            "cần chia hết cho ba tổ trưởng An, Bình và Chi. Để đảm bảo công bằng, mỗi bạn phải nhận "
            "ít nhất 1 viên kẹo và không ai được nhận quá K viên kẹo. Với quy mô bài toán mở rộng "
            "khi N và K có thể lên tới 10^9, hãy tính chính xác số cách chia bộ ba (a, b, c) thỏa "
            "mãn yêu cầu trên."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Đếm số bộ ba số nguyên (a, b, c) thỏa mãn "
            "1 <= a, b, c <= K và a + b + c = N."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cách chia kẹo hợp lệ.",
        "constraints": "3 <= N <= 10^9; 1 <= K <= 10^9.",
        "subtests": [
            "Subtest 1 (40%): 3 <= N <= 1 000; 1 <= K <= 1 000.",
            "Subtest 2 (60%): 3 <= N <= 10^9; 1 <= K <= 10^9.",
        ],
        "examples": [
            {
                "input": "6 3",
                "explanation": (
                    "Các bộ ba (a, b, c) với mỗi phần tử từ 1 đến 3 có tổng 6 gồm 6 hoán vị của (1, 2, 3) và bộ (2, 2, 2). "
                    "Tất cả có 7 cách chia kẹo hợp lệ."
                ),
            },
            {
                "input": "8 3",
                "explanation": (
                    "Để ba số trong [1, 3] có tổng bằng 8 thì phải có hai số 3 và một số 2. "
                    "Ba hoán vị là (3, 3, 2), (3, 2, 3) và (2, 3, 3), tổng cộng 3 cách."
                ),
            },
        ],
        "steps": [
            "Nhận xét số nghiệm nguyên dương của a + b + c = M (không ràng buộc cận trên) bằng F(M) = (M - 1) * (M - 2) // 2 nếu M >= 3, ngược lại bằng 0.",
            "Áp dụng nguyên lý bù trừ để loại bỏ các nghiệm có ít nhất 1 biến > K (đặt biến đó giảm đi K, còn tổng N - K), cộng lại các nghiệm có 2 biến > K (tổng N - 2K) và trừ 3 biến > K (tổng N - 3K).",
            "Tính kết quả trong O(1): F(N) - 3 * F(N - K) + 3 * F(N - 2*K) - F(N - 3*K).",
        ],
        "solution": (
            "# Áp dụng nguyên lý bù trừ O(1) cho phương trình a + b + c = N với 1 <= a,b,c <= K\n"
            "n, k = map(int, input().split())\n"
            "m0 = n\n"
            "f0 = (m0 - 1) * (m0 - 2) // 2 if m0 >= 3 else 0\n"
            "m1 = n - k\n"
            "f1 = (m1 - 1) * (m1 - 2) // 2 if m1 >= 3 else 0\n"
            "m2 = n - 2 * k\n"
            "f2 = (m2 - 1) * (m2 - 2) // 2 if m2 >= 3 else 0\n"
            "m3 = n - 3 * k\n"
            "f3 = (m3 - 1) * (m3 - 2) // 2 if m3 >= 3 else 0\n"
            "print(f0 - 3 * f1 + 3 * f2 - f3)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 3", 1),
            ("8 3", 1),
            ("10 3", 1),
            ("100 50", 1),
            ("100000 40000", 2),
            ("1000000000 500000000", 2),
            ("1000000000 1000000000", 2),
            ("999999999 333333333", 2),
            ("750000000 300000000", 2),
            ("1000000000 300000000", 2),
        ],
    },

    # 30. DT095
    {
        "id": "DT095",
        "title": "Đếm cặp số phân biệt trong 1..N có tổng chia hết cho K",
        "filename": "CAPTONGCHIAK_LON.PY",
        "difficulty": "hard",
        "category": "dem-to-hop",
        "outputType": "number",
        "largeLimit": True,
        "story": (
            "Trong trò chơi bốc số ghép cặp tại hội trại phường Liên Chiểu, hộp thăm chứa đủ các "
            "số nguyên từ 1 đến N (N có thể lớn tới 10^12). Người chơi cần chọn ra hai số phân biệt "
            "a và b (1 <= a < b <= N) sao cho tổng a + b chia hết cho số may mắn K. Vì N quá lớn "
            "để liệt kê từng cặp, hãy tính nhanh tổng số cặp số phân biệt thỏa mãn điều kiện."
        ),
        "requirement": (
            "Cho hai số nguyên dương N và K. Đếm số cặp số nguyên (a, b) thỏa mãn 1 <= a < b <= N "
            "và (a + b) chia hết cho K."
        ),
        "inputDesc": "Gồm một dòng chứa hai số nguyên dương N và K cách nhau bởi dấu cách.",
        "outputDesc": "In ra một số nguyên duy nhất là số cặp (a, b) có tổng chia hết cho K.",
        "constraints": "2 <= N <= 10^12; 2 <= K <= 10^6.",
        "subtests": [
            "Subtest 1 (40%): 2 <= N <= 1 000; 2 <= K <= 100.",
            "Subtest 2 (60%): 2 <= N <= 10^12; 2 <= K <= 10^6.",
        ],
        "examples": [
            {
                "input": "6 4",
                "explanation": (
                    "Các cặp số phân biệt trong 1..6 có tổng chia hết cho 4 gồm (1, 3), (2, 6) và (3, 5). "
                    "Có tất cả 3 cặp thỏa mãn nên kết quả là 3."
                ),
            },
            {
                "input": "7 5",
                "explanation": (
                    "Trong các số từ 1 đến 7, những cặp có tổng là 5 hoặc 10 gồm (1, 4), (2, 3), (3, 7) và (4, 6). "
                    "Tổng cộng có 4 cặp hợp lệ."
                ),
            },
        ],
        "steps": [
            "Phân nhóm các số từ 1 đến N theo số dư khi chia cho K: gọi q = N // K và rem = N % K.",
            "Số phần tử chia hết cho K là c0 = q; với mỗi số dư r từ 1 đến K - 1, số lượng là q + 1 nếu r <= rem, ngược lại là q.",
            "Cộng số cặp ghép nhóm dư 0 là c0*(c0-1)//2, duyệt r từ 1 đến (K - 1) // 2 cộng cr * c(K - r), và nếu K chẵn cộng thêm c(K//2)*(c(K//2)-1)//2.",
        ],
        "solution": (
            "# Phân nhóm 1..N theo số dư modulo K rồi cộng các cặp phần dư bù nhau trong O(K)\n"
            "n, k = map(int, input().split())\n"
            "q = n // k\n"
            "rem = n % k\n"
            "kq = q * (q - 1) // 2\n"
            "nua = (k - 1) // 2\n"
            "for r in range(1, nua + 1):\n"
            "    c1 = q + (1 if r <= rem else 0)\n"
            "    c2 = q + (1 if (k - r) <= rem else 0)\n"
            "    kq += c1 * c2\n"
            "if k % 2 == 0:\n"
            "    ch = q + (1 if (k // 2) <= rem else 0)\n"
            "    kq += ch * (ch - 1) // 2\n"
            "print(kq)"
        ),
        "starterCode": (
            "n, k = map(int, input().split())\n"
            "# Viết lời giải của em ở bên dưới"
        ),
        "tests": [
            ("6 4", 1),
            ("7 5", 1),
            ("10 2", 1),
            ("5 10", 1),
            ("1000 37", 2),
            ("1000000 1000", 2),
            ("1000000000000 2", 2),
            ("1000000000000 1000000", 2),
            ("999999999999 999983", 2),
            ("123456789012 123456", 2),
        ],
    },
]
