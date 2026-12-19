"""Build batch 2 with fpdf2, Pillow and Liberation Serif. Run from scripts/."""

import json, io, zipfile, itertools, os
from PIL import Image, ImageFont, ImageDraw
import d1_120_dot3_build as b

font = os.getenv("SERIF", "/usr/share/fonts/truetype/liberation/LiberationSerif-")
b.FONT, b.FONTB, b.FONTI = [font + s + ".ttf" for s in ("Regular", "Bold", "Italic")]
levels = list(b.LEVEL_NAME)
counts = [(17, 16, 17), (17, 16, 17), (17, 17, 16), (17, 17, 16), (16, 17, 17)]


# Each control has a plain-language rule, an independent state oracle and Scratch instructions.
# Conditions use uppercase for on and lowercase for off. ! toggles, +/- set or clear.
def op(text, oracle, *actions):
    return text, oracle, actions


flipA = op("đảo A", lambda a, b, c: (1 - a, b, c), "!A")
flipB = op("đảo B", lambda a, b, c: (a, 1 - b, c), "!B")
flipC = op("đảo C", lambda a, b, c: (a, b, 1 - c), "!C")
pair = op("đảo cả A và B", lambda a, b, c: (1 - a, 1 - b, c), "!A", "!B")
mirror = op("chép A sang B", lambda a, b, c: (a, a, c), "A+B", "a-B")
transfer = op(
    "nếu A bật và B tắt thì chuyển tín hiệu từ A sang B",
    lambda a, b, c: (a * b, max(a, b), c),
    "Ab+B-A",
)
swap = op("đổi chỗ hai giá trị A và B", lambda a, b, c: (b, a, c), "Ab-A+B~Ba+A-B")
chain = op(
    "dịch sang phải, C nhận B cũ, B nhận A cũ rồi tắt A",
    lambda a, b, c: (0, a, b),
    "B+C",
    "b-C",
    "A+B",
    "a-B",
    "-A",
)
clear = op("tắt đồng thời A và C", lambda a, b, c: (0, b, 0), "-A", "-C")
exclusive = op("bật B và tắt C", lambda a, b, c: (a, 1, 0), "+B", "-C")
invert = op("đặt C ngược với B", lambda a, b, c: (a, b, 1 - b), "B-C", "b+C")
gate = op("chỉ đảo C khi A và B cùng bật", lambda a, b, c: (a, b, c ^ (a * b)), "AB!C")
echo = op(
    "nếu C bật thì đảo A, nếu C tắt thì đảo B",
    lambda a, b, c: (a ^ c, b ^ (1 - c), c),
    "C!A",
    "c!B",
)
parity = op(
    "bật C nếu A khác B, còn lại tắt C",
    lambda a, b, c: (a, b, a ^ b),
    "Ab+C",
    "aB+C",
    "AB-C",
    "ab-C",
)
lock = op("chỉ đảo B khi A tắt", lambda a, b, c: (a, b ^ (1 - a), c), "a!B")
merge = op(
    "nếu A hoặc C bật thì gom về B và tắt cả A lẫn C",
    lambda a, b, c: (0, max(a, b, c), 0),
    "A+B",
    "C+B",
    "-A",
    "-C",
)
split = op(
    "nếu B bật thì tắt B và bật hai đầu A, C",
    lambda a, b, c: (max(a, b), 0, max(c, b)),
    "B+A+C-B",
)
cycle = op(
    "nếu A bật thì tắt A và đảo B, nếu A tắt thì bật A",
    lambda a, b, c: (1 - a, b ^ a, c),
    "A!B",
    "!A",
)
rollback = op(
    "phục hồi A và B theo C, giữ nguyên C", lambda a, b, c: (c, c, c), "C+A+B", "c-A-B"
)
pulse = op(
    "đảo A rồi đặt C bằng A mới", lambda a, b, c: (1 - a, b, 1 - a), "!A", "A+C", "a-C"
)
boards = [
    ("Hai cánh nối nhau", pair, flipB, flipC),
    ("In bóng", flipA, mirror, flipC),
    ("Chuyển ô trống", flipA, transfer, flipC),
    ("Đổi vị trí", flipA, swap, flipC),
    ("Dải trượt", flipA, chain, flipB),
    ("Khóa liên động", flipA, lock, gate),
    ("Hai hướng phản hồi", echo, flipC, pair),
    ("Đèn báo lệch", flipA, flipB, parity),
    ("Nhánh bù", pair, flipB, invert),
    ("Công tắc loại trừ", flipA, exclusive, flipC),
    ("Gom hai đầu", flipA, merge, flipC),
    ("Tách đôi", flipB, split, flipA),
    ("Vòng bốn nhịp", cycle, flipC, clear),
    ("Bản lưu chung", flipC, rollback, flipB),
    ("Xung đồng bộ", pulse, lock, flipC),
    ("Hủy và dựng lại", clear, split, flipB),
    ("Dẫn đường có nhớ", echo, chain, flipA),
]
# D records the effect of the activity. Hard boards must also seal a valid snapshot E.
themes = [
    (
        "Vườn trường",
        "ba van tưới ở các luống rau",
        "bơm",
        [
            op(
                "nếu A mở (1) thì bật bơm D", lambda a, b, c, d: (a, b, c, d | a), "A+D"
            ),
            op(
                "nếu hai van A và B cùng mở thì bật D và đóng A, nếu không thì tắt D",
                lambda a, b, c, d: (a * (1 - b), b, c, a * b),
                "AB+D-A~-D",
            ),
            op(
                "khi bơm D đang chạy thì ngắt D và mở C để xả, khi D tắt chỉ khởi động D nếu B mở",
                lambda a, b, c, d: (a, b, c | d, (1 - d) * b),
                "D-D+C~B+D",
            ),
        ],
        "chốt tưới khi C đóng",
        "c",
        lambda a, b, c: not c,
    ),
    (
        "Ngày Sách 21/4",
        "ba trang có thể đánh dấu trong truyện điện tử",
        "thẻ đọc",
        [
            op(
                "chép dấu trang B vào thẻ D",
                lambda a, b, c, d: (a, b, c, b),
                "B+D",
                "b-D",
            ),
            op(
                "nếu C có dấu thì đổi chỗ dấu A và thẻ D",
                lambda a, b, c, d: (d, b, c, a) if c else (a, b, c, d),
                "CAd-A+D~CaD+A-D",
            ),
            op(
                "nếu thẻ D có dấu thì trả dấu về B và xóa thẻ, nếu không thì cất dấu từ C vào D và xóa C",
                lambda a, b, c, d: (a, b | d, c * d, c * (1 - d)),
                "D+B-D~C+D-C",
            ),
        ],
        "lưu trang đọc khi A có dấu",
        "A",
        lambda a, b, c: a,
    ),
    (
        "Sân khấu hội xuân",
        "ba đèn lồng trên sân khấu lớp em",
        "trống",
        [
            op(
                "nếu C sáng thì đảo nhịp trống D",
                lambda a, b, c, d: (a, b, c, d ^ c),
                "C!D",
            ),
            op(
                "khi A và C khác nhau thì đảo D và đảo đèn giữa B",
                lambda a, b, c, d: (a, b ^ a ^ c, c, d ^ a ^ c),
                "Ac!D!B",
                "aC!D!B",
            ),
            op(
                "nếu D bật thì đảo hai đèn ngoài và tắt D, nếu D tắt thì bật D và đảo đèn giữa",
                lambda a, b, c, d: (a ^ d, b ^ (1 - d), c ^ d, 1 - d),
                "D!A!C~!B",
                "!D",
            ),
        ],
        "ghi nhịp khi B sáng",
        "B",
        lambda a, b, c: b,
    ),
    (
        "Album tri ân",
        "ba khung ảnh về ngôi trường xưa trong triển lãm tặng thầy cô",
        "bản in",
        [
            op(
                "in vào D nếu A hoặc C đang hiện",
                lambda a, b, c, d: (a, b, c, d | a | c),
                "A+D",
                "C+D",
            ),
            op(
                "nếu cả A và C cùng hiện thì in vào D, nếu không thì phục hồi C từ bản in D",
                lambda a, b, c, d: (a, b, 1, 1) if a * c else (a, b, d, d),
                "aD+C",
                "cd-C",
                "ad-C",
                "cD+C",
                "AC+D",
            ),
            op(
                "nếu B hiện thì lưu hình âm bản của A vào D, nếu B ẩn thì phục hồi A và C từ D",
                lambda a, b, c, d: (a, b, c, 1 - a) if b else (d, b, d, d),
                "Ba+D",
                "BA-D",
                "bD+A+C",
                "bd-A-C",
            ),
        ],
        "đóng dấu khi C hiện",
        "C",
        lambda a, b, c: c,
    ),
    (
        "Góc riêng tư",
        "quyền xem tranh của ba bạn giả định A, B và C trên máy lớp",
        "khóa",
        [
            op(
                "bật khóa D và thu hồi quyền của A",
                lambda a, b, c, d: (0, b, c, 1),
                "+D",
                "-A",
            ),
            op(
                "nếu B có quyền thì thu hồi cả B và C rồi bật khóa D, nếu B chưa có quyền thì mở khóa D",
                lambda a, b, c, d: (a, 0, c * (1 - b), b),
                "B-B-C+D~-D",
            ),
            op(
                "khi D tắt thì thu hồi mọi quyền và bật D, khi D bật thì tắt D và cấp quyền cho C",
                lambda a, b, c, d: (a * d, b * d, d, 1 - d),
                "D-D+C~-A-B-C+D",
            ),
        ],
        "xác nhận khi A không được xem",
        "a",
        lambda a, b, c: not a,
    ),
]
source = "https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2021/11/34757/37451-1-2021949-9501862-qd-ttg.pdf"


def condition(chars):
    first = ("eq", chars[0].upper(), int(chars[0].isupper()))
    return first if len(chars) == 1 else ("and", first, condition(chars[1:]))


def compile_action(rule):
    yes, _, no = rule.partition("~")
    i = next(i for i, c in enumerate(yes) if c in "+-!")
    body = []
    for sign, name in zip(yes[i::2], yes[i + 1 :: 2]):
        if sign == "!":
            body.append(
                ("ife", condition(name), [("set", name, 0)], [("set", name, 1)])
            )
        else:
            body.append(("set", name, int(sign == "+")))
    if no:
        return [("ife", condition(yes[:i]), body, compile_action(no))]
    return [("if", condition(yes[:i]), body)] if i else body


def puzzle(t, l, i):
    event, objects, signal, variants, seal, cond, check = themes[t]
    name, *controls = boards[i]
    controls.append(variants[l])
    names = "ABCDE" if l == 2 else "ABCD"

    def move(s, k):
        if k == 5:
            return s[:4] + (int(check(*s[:3]) and s[3]),)
        if l and k == 2 and s[3]:
            return s
        n = 3 if k < 4 else 4
        return controls[k - 1][1](*s[:n]) + s[n:]

    # Pick a reachable puzzle that takes the most steps even with an optimal solution.
    choices = []
    for abc in itertools.product(range(2), repeat=3):
        start = abc + (0,) * (len(names) - 3)
        paths = {start: ""}
        queue = [start]
        for state in queue:
            for k in range(1, len(names) + 1):
                nxt = move(state, k)
                if nxt not in paths:
                    paths[nxt] = paths[state] + str(k)
                    queue.append(nxt)
        for goal, path in paths.items():
            if all(goal[3:]) and goal[:3] != abc:
                choices.append(((len(set(path)), len(path)), start, goal, path, paths))
    _, start, goal, path, paths = max(choices, key=lambda x: x[0])
    keys = []
    rules = []
    for k, (desc, _, actions) in enumerate(controls, 1):
        body = sum(map(compile_action, actions), [])
        if k == 2 and l:
            body = [("if", condition("d"), body)]
            desc = "chỉ dùng khi D tắt. Khi đó, " + desc
        keys.append((str(k), body))
        rules.append(f"Phím {k} — {desc}.")
    if l == 2:
        keys.append(
            (
                "5",
                [("ife", condition("D" + cond), [("set", "E", 1)], [("set", "E", 0)])],
            )
        )
        rules.append(
            f"Phím 5 — {seal} và D bật. Đúng thì E = 1, sai thì E = 0. E chỉ đổi khi bấm 5 hoặc làm lại."
        )
    target = "".join(n if v else n.lower() for n, v in zip(names, goal))
    keys.append(("6", [("if", condition(target), [("set", "Đạt", 1)])]))

    def bits(state):
        return " ".join(f"{n}={v}" for n, v in zip(names, state))

    law = (
        "Phím 6 — chỉ hoàn thành khi "
        + bits(goal)
        + ". Nếu chưa khớp, giữ nguyên để sửa."
    )
    rules.append(law)
    initial = dict(zip(names, start), Đạt=0)
    ir = b.P(
        levels[l],
        law,
        keys,
        1,
        list(path[:-1] + "6"),
        list(path + "6"),
        done="Đạt",
        vars=initial,
        family=name,
    )
    ir["title"] = (
        f"{event} • {name} • " + ["Thử tín hiệu", "Chốt điều khiển", "Lưu dấu kiểm"][l]
    )
    ir["context"] = (
        f"Em có thể làm cá nhân. Dữ liệu đều hư cấu, chỉ chạy ngoại tuyến. Em lập trình bảng điều khiển {objects}. A, B, C lần lượt là ba ô từ trái sang phải. D là {signal}. Giá trị 1 là bật (có), 0 là tắt (không). Đảo nghĩa là đổi 0 thành 1 hoặc ngược lại. Hãy tìm cách tạo mẫu đích rồi kiểm tra bằng phím 6."
    )
    expected = {}
    for state, seq in paths.items():
        for k, _ in keys:
            val = move(state, int(k)) if k != "6" else state
            done = int(k == "6" and state == goal)
            expected[seq + k] = {
                **dict(zip(names, val)),
                "Đạt": done,
                "Trạng thái": "Hoàn thành" if done else "Đang chạy",
            }
    return ir, rules, expected


def figure(title, state, caption):
    img = Image.new("RGB", (640, 288), "#eff6ff")
    d = ImageDraw.Draw(img)
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="640" height="288" viewBox="0 0 640 288"><rect width="640" height="288" fill="#eff6ff"/>'
    ]

    def label(x, y, text, size, color="#16375b"):
        d.text(
            (x, y),
            text,
            font=ImageFont.truetype(b.FONTB, size),
            anchor="mm",
            fill=color,
        )
        svg.append(
            f'<text x="{x}" y="{y+size//3}" font-family="serif" font-weight="bold" font-size="{size}" text-anchor="middle" fill="{color}">{text}</text>'
        )

    label(320, 35, title, 28)
    data = [(k, v) for k, v in state.items() if k in "ABCDE"]
    for j, (key, v) in enumerate(data):
        x = 320 + (2 * j - len(data) + 1) * 60
        color = "#08735d" if v else "#475569"
        d.rounded_rectangle((x - 50, 78, x + 50, 198), 12, fill=color)
        svg.append(
            f'<rect x="{x-50}" y="78" width="100" height="120" rx="12" fill="{color}"/>'
        )
        label(x, 108, key, 26, "white")
        label(x, 161, str(v), 40, "white")
    label(320, 245, caption, 23)
    buf = io.BytesIO()
    img.quantize(32).save(buf, format="PNG")
    return dict(
        svg="".join(svg) + "</svg>", png=buf.getvalue(), title=title, line=caption
    )


def run(write):
    assets = b.load_asset_pack(
        json.loads((b.BANK / "assets/assets-catalog.json").read_text())
    )
    codes = dict.fromkeys(levels, 250)
    rows = [
        "# Ma trận lô 2 — đợt 3",
        "",
        "|Mã|Hoạt động|Mức|Cơ chế|Mục tiêu|Quyết định|Ban đầu|Biên → đúng (làm lại giữa hai ca)|",
        "|---|---|---|---|---|---|---|---|",
    ]
    total = 0
    for t, (tid, topic, _) in enumerate(b.TOPICS):
        batch = []
        event = themes[t][0]
        b.MS["lo2"] = b.milestone(
            "lo2", tid, event, event, "", "", source if t == 1 else "", {}
        )
        for l, n in enumerate(counts[t]):
            level = levels[l]
            for i in range(n):
                ir, rules, expected = puzzle(t, l, i)
                codes[level] += 1
                index = codes[level] - (167 if l == 2 else 168)
                style = "thanh_khe"
                code = b.code_for(level, index)
                project = b.compile_project(ir, style, assets)
                ir["core"] = b.V.extract_sb3_core_behavior_fingerprint(project)
                if not write:
                    with zipfile.ZipFile(
                        b.BANK / f"goi-giao-vien/{code}_GiaoVien.zip"
                    ) as z:
                        with zipfile.ZipFile(
                            io.BytesIO(z.read(code + "_DapAn.sb3"))
                        ) as sb:
                            project = json.loads(sb.read("project.json"))
                vm = b.RT.Scratch3VM(project)
                vm.click_flag()
                initial = {**ir["vars"], "Trạng thái": "Đang chạy"}
                assert vm.vars == initial, (code, vm.vars, initial)
                for seq, want in expected.items():
                    vm.press_key("r")
                    assert vm.vars == initial
                    for k in seq:
                        vm.press_key(k)
                    assert vm.vars == want, (code, seq, vm.vars, want)
                    total += 1
                if not write:
                    continue
                slot = dict(ir=ir, mid="lo2", topic=tid, level=level)
                ex, answer, starter, _, _ = b.build_exam(
                    slot, index, style, assets, set()
                )
                ex["required"] = [
                    ex["required"][0],
                    *rules,
                    "Hiện các biến trên sân khấu. Giữ nguyên ô không được nhắc đến. Kiểm tra đúng thì đặt Đạt = 1. Khi hoàn thành, nhân vật báo kết quả và chỉ nhận R hoặc cờ xanh.",
                ]
                ex["signature"] = " | ".join(
                    [ex["title"], ir["family"], rules[3], ir["law"]]
                )
                ex.pop("closestOld750")
                ex["data_line"] = (
                    ex["data_line"].split(" Mục tiêu")[0]
                    + " Đạt chuyển thành 1 khi kiểm tra đúng."
                )
                ex["rubric"][-1][0] = "Nộp một tệp D1.sb3 đã thử đủ các ca."
                p = ex["params"]
                ok = "".join(ir["ok"])
                edge = "".join(ir["edge"])
                ex["testRows"] = [
                    ["Sai", "6", "Giữ nguyên lúc mở bài"],
                    ["Biên", edge, "Đang chạy"],
                    ["Đúng", ok, "Hoàn thành"],
                    ["Làm lại", "R", "Khôi phục dữ liệu ban đầu"],
                ]
                ex["studentTests"] = [
                    ["Sai", "Bấm 6 ngay từ đầu", "Chưa hoàn thành"],
                    ["Biên", "Thử như hình 2", "Còn sửa được"],
                    ["Làm lại", "R", "Khôi phục hình 1"],
                ]
                ex["extensions"] = [
                    "Chỉ dùng dữ liệu giả, không kết nối mạng.",
                    "Hãy tự tìm một dãy phím dẫn tới hình 3 và kiểm tra lại sau khi bấm R.",
                ]
                ex["teamSplit"][
                    "merge"
                ] = "Nộp một tệp D1.sb3. Nếu làm cá nhân, em thực hiện cả hai phần."
                figs = [
                    figure("1. Lúc mở bài", initial, "Đang chạy"),
                    figure(
                        "2. Kiểm tra sớm",
                        expected[edge],
                        "Phím " + " ".join(edge) + " — Đang chạy",
                    ),
                    figure("3. Mẫu đích", expected[ok], "Đạt = 1 — Hoàn thành"),
                ]
                assert p["edgeVars"] == expected[edge] and p["okVars"] == expected[ok]
                b.write_packages(ex, answer, starter, figs, assets)
                batch.append(ex)
                rows.append(
                    "| "
                    + " | ".join(
                        [
                            f"`{code}`",
                            event,
                            ex["levelLabel"],
                            ir["family"],
                            ir["law"],
                            " ".join(rules[:-1]),
                            ex["data_line"],
                            edge + " → " + ok,
                        ]
                    )
                    + " |"
                )
        print(topic, total, flush=True)
        if write:
            (b.BANK / f"data/exams_lo2_dot3_{tid}.json").write_text(
                json.dumps(batch, ensure_ascii=False, indent=2) + "\n"
            )
    if write:
        (b.BANK / "MA_TRAN_DOT3_LO2.md").write_text("\n".join(rows) + "\n")


if __name__ == "__main__":
    import sys

    run("--build" in sys.argv)
