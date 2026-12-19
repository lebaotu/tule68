"""Hand-calculated examples, kept apart from the Scratch block compiler.
Each tuple is a key sequence, expected fields and a phrase to locate in the printed paper.
"""


def examples(t, l, f, v):
    if f == 0:
        right = "1" if v == 1 else "11"
        yield "21", dict(X=0, Y=1), "hố (1,1)"
        yield right + "3", dict(
            X=2 if v == 2 or (v == 0 and l == 2) else 1, Y=0
        ), "đi trái"
        if l:
            yield right + "22", {"Đạt": 0}, "Phiếu"
        if l == 2:
            yield right + "5622", dict(Pin=0, X=2, Y=2, Đạt=1), "sạc"
        yield [
            ("227", dict(X=0, Y=0)),
            ("7", dict(X=0, Y=2)),
            ("27", dict(X=2, Y=0)),
            (right + "7", dict(X=0, Y=0)),
            ("7", dict(X=0, Y=1)),
        ][t] + ("Phím 7",)
    elif f == 1:
        yield "12", {"Chủ": "Mai", "Giờ": 1}, "Mai"
        yield "1223", {"Chủ": "Trống" if v else "Sen"}, "Sen"
        if l:
            yield ("15" if v else "122") + "34", {"Đạt": 0, "Vé": "Trống"}, "nhận Vé"
        if l == 2:
            yield ("15362222" if v else "1223622") + "4", {
                "Vé": "Hết",
                "Đạt": 0,
            }, "giờ 4"
        yield [
            ("127", {"Chủ": "Trống"}),
            ("1227", {"Chủ": "Mai", "Giờ": 0}),
            (("15" if v else "122") + "37", {"Chủ": "Trống"}),
            ("17", {"Giờ": 1}),
            ("1227", {"Chủ": "Bảo trì"}),
        ][t] + ("Phím 7",)
    elif f == 2:
        yield "123", {"Đã mượn": ["Lá" if v else "Sao"]}, "trả món"
        if l:
            yield "123535", {
                "Đã mượn": ["Lá" if v else "Sao"],
                "Hoàn tác": 1,
            }, "một lần"
        if l == 2:
            yield "123533", {"Đối soát": "Chờ", "Đạt": 0}, "đối soát"
        yield ["17", "7", "127", "7", "1237"][t], {
            "Đã mượn": [[], ["Sao", "Lá"], ["Sao"], ["Sao"], []][t]
        }, "Phím 7"
    elif f == 3:
        rumor, real = ("1", "82") if v else ("2", "1")
        yield rumor, {"Cảnh": 4, "Vật": "Đồn"}, "lời đồn"
        yield real + rumor, {"Cảnh": 3, "Vật": "Gốc"}, "cảnh 3"
        if l:
            yield real + rumor + "3", {"Nguồn": "Chưa", "Đạt": 0}, "nhân chứng"
        if l == 2:
            yield rumor + "6", {"Lần sửa": 1, "Cảnh": 1}, "bác lời đồn"
        yield [rumor, real, rumor, real + rumor, rumor][t] + "7", {
            "Cảnh": [3, 1, 2, 2, 3][t]
        }, "Phím 7"
    elif f == 4:
        good, bad = ("2", "1") if v else ("1", "2")
        yield bad, {"Khay trái": 0, "Khay phải": 0, "Sai": 1}, "nhầm"
        yield good, {"Khay phải" if v else "Khay trái": 1}, "Khay"
        if l:
            yield bad * l + good + "4", {
                "Sai": 0,
                "Sửa": 1,
                "Khay trái": 0,
                "Khay phải": 0,
            }, "khóa"
        yield [
            "7",
            good + "7",
            ("2121" if v else "1212") + "7",
            good + bad + "7",
            ("2127" if v else "127"),
        ][t], {"số thẻ": [5, 5, 1, 4, 2 if v else 3][t]}, "Phím 7"
    elif f == 5:
        third = "1" if v else ("3" if l else "33")
        yield third, {"Mục": 3}, "Menu"
        yield "3", {"Mục": (1 if v else 3) if l else 2}, "Mục"
        if l == 2:
            yield third + "6315", {"Mục": 3, "Quay lại": 1, "Trang": "Menu"}, "đóng hộp"
        yield [third, "", third + "3", third, ""][t] + "7", {
            "Mục": [1, 3, 3, 4, 4][t]
        }, "Phím 7"
    elif f == 6:
        start = "5" if l else ""
        yield start + "1", {"Trái": 2, "Phải": 6 if v else 0}, "đĩa"
        if l:
            yield "1", {"Trái": 0}, "trừ bì"
        if l == 2:
            yield ("58" if v else "5222") + "1", {"Cân": "Kẹt", "Trái": 0}, "kẹt"
        yield start + [
            "1",
            "" if v else "2",
            "111" if v else "1",
            "1" if v else "12",
            "11" if v else "112",
        ][t] + "7", [
            {"Trái": 1},
            {"Phải": 6 if v else 2},
            {"Trái": 5 if v else 1},
            {"Trái": 1},
            {"Phải": 0},
        ][
            t
        ], "Phím 7"
    else:
        first = "4453" if v else "1123"
        yield "111", {"X": -2}, "trục"
        yield first, {"Nét": 2, "X": 0, "Y": 0} if l else {"Đạt": 1}, "ảnh"
        if l == 2:
            yield first + ("4553" if v else "1223"), {
                "Nét": 3,
                "Đạt": 0,
            }, "trục còn lại"
        yield ["17", "27", "427", "447", "57"][t], {
            "X": [0, 0, 0, -2, 1][t],
            "Y": 0,
        }, "Phím 7"
