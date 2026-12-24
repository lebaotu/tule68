"""Sân khấu Đợt 2 trên Scratch GUI. Không đổi phép thử của 10 bài mẫu."""

from pathlib import Path
from urllib.parse import urlsplit
import os, sys, shutil, tempfile, subprocess
from playwright.sync_api import sync_playwright
from student_blocks import assemble, recipes

base = Path(os.environ["SCRATCH_GUI"]).resolve()
out = Path(os.environ["STAGE_DIR"]).resolve()
out.mkdir(exist_ok=True, parents=True)
chrome = os.environ.get(
    "CHROMIUM",
    "/Users/lebaotu/Library/Caches/ms-playwright/chromium-1260/chrome-mac-arm64/Google Chrome for Testing.app/Contents/MacOS/Google Chrome for Testing",
)
tmp = tempfile.TemporaryDirectory()
env = os.environ.copy()
env["DOT2"] = "1"
env["IDS"] = env.get(
    "IDS",
    "S011,S017,S024,S033,S043,S061,S067,S074,S083,S093,S111,S117,S124,S133,S143,S161,S168,S174,S183,S193,S211,S218,S224,S233,S243,S261,S268,S274,S283,S293,S311,S321,S328,S337,S343,S361,S371,S379,S387,S393,S411,S418,S425,S433,S443,S461,S471,S481,S490,S497,S012,S018,S025,S034,S044,S062,S068,S075,S084,S094,S112,S118,S125,S134,S144,S162,S169,S175,S184,S194,S212,S219,S225,S234,S244,S262,S269,S275,S284,S294,S312,S322,S329,S338,S344,S362,S372,S380,S388,S394,S412,S419,S426,S434,S444,S462,S472,S482,S491,S498",
)
subprocess.run(["node", "tests/stage_files.cjs", tmp.name], check=True, env=env)

html = """<!doctype html><html><head><meta charset="utf-8"><style>html,body,#app{height:100%;margin:0}</style></head><body><div id="app"></div>
<script src="/react.js"></script><script src="/react-dom.js"></script>
<script>window.react=React;window['react-dom']=ReactDOM;</script>
<script src="/scratch-gui.js"></script>
<script>ReactDOM.render(React.createElement(GUI.AppStateHOC(GUI.default),{canSave:false,canCreateNew:false,isScratchDesktop:false,showComingSoon:false}),document.getElementById("app"));</script></body></html>"""


def serve(route):
    path = urlsplit(route.request.url).path[1:]
    if urlsplit(route.request.url).hostname != "localhost":
        return route.abort()
    if not path:
        return route.fulfill(body=html, content_type="text/html")
    f = base / "package/dist" / path
    if path in ["react.js", "react-dom.js"]:
        pkg = path[:-3]
        f = base / f"node_modules/{pkg}/umd/{pkg}.production.min.js"
    if (f.resolve().is_relative_to(base / "package/dist") or path in ["react.js", "react-dom.js"]) and f.is_file():
        route.fulfill(path=f)
    else:
        route.abort()


# Kết quả sau một lần bấm đúng, sau cờ xanh, và sau bản có lỗi cài sẵn.
# taps=2 trên bản lỗi với những bài bỏ chốt Khóa.
CASES = {
    "S011": dict(who="Thỏ", ready="Sân đã sẵn", say="Giơ cờ", x=10, start=-40, bug=dict(x=-10, say="Giơ cờ"), twice=1),
    "S017": dict(who="Bóng", ready="Sân chơi sẵn", say="Bắt được", x=70, start=-80, bug=dict(x=-40, say="Dừng non"), twice=1),
    "S024": dict(who="Ếch", ready="Ao đã sẵn", say="Đủ lá", x=80, start=-100, bug=dict(x=-100, say="Quá xa"), twice=1),
    "S033": dict(who="Bóng", ready="Sân chơi sẵn", say="Cao 60", y=0, start=-20, bug=dict(y=-10, say="Chưa tới"), twice=1),
    "S043": dict(who="Thỏ", ready="Sân đã sẵn", say="Ngắn 3", x=90, start=0, bug=dict(x=100, say="Ngắn 5"), twice=1),
    "S061": dict(who="Mầm cây", ready="Chờ giọt", say="Hoa hé", wear=1, bug=dict(wear=0, say="Hoa hé"), twice=1),
    "S067": dict(who="Đèn", ready="Đêm chưa tắt", say="Chúc ngủ ngon", back=1, var=("Lời", 1), bug=dict(var=("Lời", 2), say="Chúc ngủ ngon"), twice=2),
    "S074": dict(who="Chim sẻ", ready="Chân trời", say="Xa nhỏ hơn", y=100, start=-50, bug=dict(y=60, say="Ngang hàng"), twice=1),
    "S083": dict(who="Đèn", ready="Đèn còn tắt", say="Mưa", var=("Chỗ", 1), bug=dict(var=("Chỗ", 2), say="Nắng"), twice=2),
    "S093": dict(who="Mầm cây", ready="Vườn đã sẵn", say="Nụ ngày 3", var=("Nụ", 3), bug=dict(var=("Nụ", 4), say="Nụ ngày 4"), twice=1),
    "S111": dict(who="Chuông", ready="Lớp chưa vào", say="Một hồi", x=-70, start=-70, bug=dict(x=-70, say="Lớp chưa vào"), twice=1),
    "S117": dict(who="Nốt nhạc", ready="Nghe câu", say="Nốt ngân", x=-40, start=-40, bug=dict(x=-40, say="Ngắn"), twice=1),
    "S124": dict(who="Bạn nhỏ", ready="Chọn nhịp", say="Khép chân", x=-90, start=-90, var=("Phách", 2), bug=dict(x=-90, say="Khép chân", var=("Phách", 1)), twice=1),
    "S133": dict(who="Nốt nhạc", ready="Sách đang mở", say="Hót ngược", x=-50, start=-50, var=("Số", 4), bug=dict(x=-50, say="Sai đuôi", var=("Số", 0)), twice=1),
    "S143": dict(who="Nốt nhạc", ready="Câu đã nâng", say="Hai nốt đầu", x=-30, start=-30, var=("Số", 2), bug=dict(x=-30, say="Lệch", var=("Số", 0)), twice=1),
    "S161": dict(who="Bút vẽ", ready="Chạm mốc", say="Phía trên", x=0, y=60, start=-80, bug=dict(x=0, y=20, say="Phía trên"), twice=1),
    "S168": dict(who="Bút vẽ", ready="Bấm cạnh", say="Khép ô", x=-60, y=40, start=-60, bug=dict(x=140, y=40, say="Khép ô"), twice=1),
    "S174": dict(who="Bút vẽ", ready="Chọn bậc", say="Chạm ngưỡng", x=24, y=40, start=-40, bug=dict(x=24, y=10, say="Hụt"), twice=1),
    "S183": dict(who="Bút vẽ", ready="Kéo tâm", say="Hai thanh", x=50, y=-30, start=0, bug=dict(x=0, y=80, say="Lệch ngang"), twice=1),
    "S193": dict(who="Bút vẽ", ready="Kéo biên", say="Trong tổ", x=18, y=32, start=0, bug=dict(x=0, y=8, say="Lọt biên"), twice=1),
    "S211": dict(who="Thẻ số", ready="Chạm thẻ", say="Chỗ trống", x=40, start=-80, var=("Kế", 5), bug=dict(x=40, say="Chỗ trống", var=("Kế", 6)), twice=1),
    "S218": dict(who="Thẻ số", ready="Kéo thẻ", say="Tổng 12", x=42, start=-30, bug=dict(x=18, say="Thiếu hàng"), twice=1),
    "S224": dict(who="Ếch", ready="Chọn giây", say="Giây 3", x=-100, start=-100, var=("Chạm", 3), bug=dict(x=-100, say="Giây 5", var=("Chạm", 5)), twice=1),
    "S233": dict(who="Thẻ số", ready="Chọn số nhân", say="Lần 4", x=20, start=-40, bug=dict(x=80, say="Chưa quay"), twice=1),
    "S243": dict(who="Thẻ số", ready="Mở gợi ý", say="Số 14", x=-20, start=-20, var=("Số", 14), bug=dict(x=-20, say="Còn thiếu", var=("Số", 0)), twice=1),
    "S261": dict(who="Đèn", ready="Kéo đèn", say="Trong vùng", x=10, start=-30, wear=1, bug=dict(x=50, say="Ngoài vòng", wear=0), twice=1),
    "S268": dict(who="Xe nhỏ", ready="Bật đỏ", say="Dừng 2", x=-90, start=-90, var=("Dừng", 2), bug=dict(x=-90, say="Dừng 1", var=("Dừng", 1)), twice=1),
    "S274": dict(who="Bạn nhỏ", ready="Dán tem", say="Thiếu 4", x=-60, start=-60, var=("Thiếu", 4), bug=dict(x=-60, say="Thiếu 16", var=("Thiếu", 16)), twice=1),
    "S283": dict(who="Mầm cây", ready="Chỉnh độ ẩm", say="Héo 2", x=-20, start=-20, wear=0, var=("Héo", 2), bug=dict(x=-20, say="Chưa lại", wear=2, var=("Héo", 4)), twice=1),
    "S293": dict(who="Đèn", ready="Chọn chế độ", say="Tối và có người", x=-40, start=-40, wear=1, bug=dict(x=-40, say="Sai chế độ", wear=0), twice=1),
    "S311": dict(who="Ếch", ready="Chọn lá", say="Tới gần", x=-40, y=70, start=-40, bug=dict(x=-40, y=-30, say="Chỉ lá gần"), twice=1),
    "S321": dict(who="Bạn nhỏ", ready="Chạm tâm", say="Lần 2", x=-40, start=-40, var=("Lần", 2), bug=dict(x=-40, say="Lần 0", var=("Lần", 0)), twice=1),
    "S328": dict(who="Giỏ sao", ready="Đặt giỏ", say="Hụt 30", x=20, start=20, var=("Hụt", 30), bug=dict(x=20, say="Đỡ được", var=("Hụt", 0)), twice=1),
    "S337": dict(who="Thỏ", ready="Đổi làn", say="Đổi 2", x=0, y=50, start=-80, bug=dict(x=40, y=50, say="Đổi 3"), twice=1),
    "S343": dict(who="Ếch", ready="Chọn lá", say="Về chỗ", x=-30, start=-30, var=("Khớp", 3), bug=dict(x=-30, say="Lạc", var=("Khớp", 0)), twice=1),
    "S361": dict(who="Thỏ", ready="Bước đi", say="Hết giờ", x=-60, start=-60, var=("Bậc", 4), bug=dict(x=-60, say="Hết giờ", var=("Bậc", 2)), twice=1),
    "S371": dict(who="Ếch", ready="Chọn màu", say="Tầng 4", x=-20, start=-20, var=("Tầng", 4), bug=dict(x=-20, say="Tầng 2", var=("Tầng", 2)), twice=1),
    "S379": dict(who="Giỏ sao", ready="Hứng ngọc", say="Qua màn", x=-30, start=-30, var=("Vạch", 2), bug=dict(x=-30, say="Ngập", var=("Vạch", 1)), twice=1),
    "S387": dict(who="Ếch", ready="Chọn nhánh", say="Điểm 4", x=-40, start=-40, var=("Điểm", 4), bug=dict(x=-40, say="Điểm 10", var=("Điểm", 10)), twice=1),
    "S393": dict(who="Bạn nhỏ", ready="Chọn tầng", say="Tầng 5", x=80, y=-20, start=-40, wear=1, bug=dict(x=-16, y=-20, say="Tầng 1", wear=0), twice=1),
    "S411": dict(who="Mặt Trời", ready="Kéo nắng", say="Ngày", x=-40, y=40, start=-40, bug=dict(x=-40, y=40, say="Còn đêm"), twice=1),
    "S418": dict(who="Bạn nhỏ", ready="Bỏ phiếu", say="Niêm", x=-50, start=-50, var=("Số", 2), bug=dict(x=-50, say="Thừa", var=("Số", 3)), twice=1),
    "S425": dict(who="Bạn nhỏ", ready="Chọn chai", say="Tránh 3", x=-40, start=-40, var=("Tránh", 3), bug=dict(x=-40, say="Tránh 1", var=("Tránh", 1)), twice=1),
    "S433": dict(who="Bạn nhỏ", ready="Chọn thùng", say="Giấy 2", x=-30, start=-30, var=("Giấy", 2), bug=dict(x=-30, say="Giấy 4", var=("Giấy", 4)), twice=1),
    "S443": dict(who="Mầm cây", ready="Lập lịch", say="Lớn 6", x=-20, start=-20, wear=1, var=("Lớn", 6), bug=dict(x=-20, say="Lớn 3", wear=0, var=("Lớn", 3)), twice=1),
    "S461": dict(who="Bạn nhỏ", ready="Đặt vé", say="Hợp lệ", x=-40, start=-40, bug=dict(x=-40, say="Vào ngày 5"), twice=1),
    "S471": dict(who="Cú", ready="Nhập kho", say="Kệ 3", x=-50, start=-50, var=("Kệ", 3), bug=dict(x=-50, say="Kệ 2", var=("Kệ", 2)), twice=1),
    "S481": dict(who="Bạn nhỏ", ready="Tô lịch", say="Giờ 3", x=-40, start=-40, var=("Giờ", 3), bug=dict(x=-40, say="Không gặp", var=("Giờ", 0)), twice=1),
    "S490": dict(who="Xe nhỏ", ready="Đặt chốt", say="Về 2", x=0, start=-80, bug=dict(x=80, say="Về 4"), twice=1),
    "S497": dict(who="Bạn nhỏ", ready="Chọn lớp", say="Xếp 2", x=-40, start=-40, var=("Xếp", 2), bug=dict(x=-40, say="Xếp 1", var=("Xếp", 1)), twice=1),
    "S012": dict(who="Chim sẻ", ready="Kéo cánh", say="Khép", x=-18, y=20, start=-80, bug=dict(x=-18, y=-20, say="Khép"), twice=1),
    "S018": dict(who="Bạn nhỏ", ready="Tan học", say="Khép", x=-200, y=10, start=-30, bug=dict(x=-200, y=10, say="Còn trong"), twice=1),
    "S025": dict(who="Bạn nhỏ", ready="Chọn hướng", say="Bật 1", x=-40, start=-40, var=("Chạm", 1), bug=dict(x=-40, say="Hụt", var=("Chạm", 0)), twice=1),
    "S034": dict(who="Xe nhỏ", ready="Chặn phố", say="Lùi 5", x=20, start=-80, var=("Gần", 5), bug=dict(x=-80, say="Lùi 0", var=("Gần", 0)), twice=1),
    "S044": dict(who="Chim sẻ", ready="Kéo đỉnh", say="Khớp 3", x=-40, y=-20, start=40, var=("Khớp", 3), bug=dict(x=40, y=20, say="Khớp 0", var=("Khớp", 0)), twice=1),
    "S062": dict(who="Cú", ready="Mở sách", say="Tựa", x=-40, start=-40, var=("Chữ", 2), bug=dict(x=-40, say="Thiếu", var=("Chữ", 1)), twice=1),
    "S068": dict(who="Bạn nhỏ", ready="Chọn lời", say="Làm hòa", x=-40, start=-40, var=("Nhận", 1), bug=dict(x=-40, say="Thử lại", var=("Nhận", 0)), twice=1),
    "S075": dict(who="Đèn", ready="Di đèn", say="Hiện", x=30, y=-10, start=-80, var=("Thấy", 1), bug=dict(x=30, y=-10, say="Tối", var=("Thấy", 0)), twice=1),
    "S084": dict(who="Bạn nhỏ", ready="Chọn khách", say="2 giờ 10", x=-40, start=-40, var=("Giờ", 10), bug=dict(x=-40, say="Thiếu", var=("Giờ", 0)), twice=1),
    "S094": dict(who="Cú", ready="Gắn nhãn", say="Hợp 2", x=-40, start=-40, var=("Hợp", 2), bug=dict(x=-40, say="Hợp 1", var=("Hợp", 1)), twice=1),
    "S112": dict(who="Bạn nhỏ", ready="Gõ trống", say="Cúi đầu", x=-50, y=2, start=-50, bug=dict(x=-50, y=42, say="Cúi đầu"), twice=1),
    "S118": dict(who="Thuyền buồm", ready="Chọn còi", say="Quay lại", x=-90, y=10, start=-90, var=("Tiếng", 2), bug=dict(x=50, y=10, say="Rời bến", var=("Tiếng", 1)), twice=1),
    "S125": dict(who="Nốt nhạc", ready="Hát thử", say="Nối được", x=-40, start=-40, var=("Chọn", 60), bug=dict(x=-40, say="Đứt câu", var=("Chọn", 0)), twice=1),
    "S134": dict(who="Xe nhỏ", ready="Chọn còi", say="Ghé trạm", x=20, y=20, start=-40, var=("Phải", 2), bug=dict(x=-100, y=20, say="Lạc hướng", var=("Phải", 0)), twice=1),
    "S144": dict(who="Bạn nhỏ", ready="Chọn bè", say="Sáng 1", x=-30, start=-30, var=("Sáng", 1), bug=dict(x=-30, say="Sáng 0", var=("Sáng", 0)), twice=1),
    "S162": dict(who="Bút vẽ", ready="Kéo cánh", say="Khép cánh", x=-20, y=0, start=-20, bug=dict(x=40, y=0, say="Khép cánh"), twice=1),
    "S169": dict(who="Bút vẽ", ready="Chọn cạnh", say="Ba cạnh", x=-30, y=-20, start=-30, bug=dict(x=-30, y=-70, say="Ba cạnh"), twice=1),
    "S175": dict(who="Bút vẽ", ready="Chạm cánh", say="Mở cánh", x=0, y=10, start=0, var=("Xoay", 60), bug=dict(x=0, y=10, say="Khép mép", var=("Xoay", 0)), twice=1),
    "S184": dict(who="Bút vẽ", ready="Chọn hai ô", say="Chéo 1", x=80, y=40, start=0, var=("Chéo", 1), bug=dict(x=80, y=0, say="Chưa chéo", var=("Chéo", 0)), twice=1),
    "S194": dict(who="Bút vẽ", ready="Chọn tầng", say="Lệch tầng", x=0, y=0, start=0, var=("Lệch", 108), bug=dict(x=0, y=0, say="Che khuất", var=("Lệch", 0)), twice=1),
    "S212": dict(who="Bạn nhỏ", ready="Chọn bạn", say="Phần 3", x=-40, start=-40, var=("Phần", 3), bug=dict(x=-40, say="Phần 2", var=("Phần", 2)), twice=1),
    "S219": dict(who="Thẻ số", ready="Chọn thẻ", say="Cân", x=-20, start=-20, var=("Trái", 7), bug=dict(x=-20, say="Lệch", var=("Trái", 8)), twice=1),
    "S225": dict(who="Cú", ready="Chọn trang", say="Mở 6", x=-40, start=-40, var=("Đối", 6), bug=dict(x=-40, say="Thiếu trang", var=("Đối", 0)), twice=1),
    "S234": dict(who="Thẻ số", ready="Chọn màu", say="Đỏ 4", x=-20, start=-20, var=("Đỏ", 4), bug=dict(x=-20, say="Đỏ 3", var=("Đỏ", 3)), twice=1),
    "S244": dict(who="Giỏ sao", ready="Đổi cỡ", say="Cỡ 6", x=-20, start=-20, var=("Chọn", 6), bug=dict(x=-20, say="Cỡ 2", var=("Chọn", 2)), twice=1),
    "S262": dict(who="Ổ khóa", ready="Chạm số", say="Mở", x=-10, start=-10, var=("Tổng", 9), bug=dict(x=-10, say="Lệch", var=("Tổng", 7)), twice=1),
    "S269": dict(who="Cáo", ready="Chạm điểm", say="Trái", x=-120, y=10, start=-40, bug=dict(x=0, y=10, say="Trên"), twice=1),
    "S275": dict(who="Ếch", ready="Giữ rót", say="Vừa", x=-50, start=-50, var=("Mực", 7), bug=dict(x=-50, say="Non", var=("Mực", 4)), twice=1),
    "S284": dict(who="Đèn", ready="Bật đèn", say="Hết 9", x=-30, start=-30, var=("Tắt", 9), bug=dict(x=-30, say="Hết 6", var=("Tắt", 6)), twice=1),
    "S294": dict(who="Đồng hồ", ready="Chọn giờ", say="Còn 3", x=-20, start=-20, var=("Chờ", 3), bug=dict(x=-20, say="Còn 5", var=("Chờ", 5)), twice=1),
    "S312": dict(who="Giỏ sao", ready="Kéo giỏ", say="Chín", x=-40, start=-40, var=("Màu", 1), bug=dict(x=-40, say="Bỏ", var=("Màu", 2)), twice=1),
    "S322": dict(who="Ong", ready="Nhìn vườn", say="Nở 2", x=-40, start=-40, var=("Số", 2), bug=dict(x=-40, say="Chưa thấy", var=("Số", 0)), twice=1),
    "S329": dict(who="Bạn nhỏ", ready="Vuốt bóng", say="Về ô", x=-40, start=-40, var=("Về", 1), bug=dict(x=-40, say="Sai thành", var=("Về", 0)), twice=1),
    "S338": dict(who="Ong", ready="Chạm nhịp", say="Phải 1", x=-30, start=-30, var=("Vị", 1), bug=dict(x=-30, say="Trái", var=("Vị", -5)), twice=1),
    "S344": dict(who="Giỏ sao", ready="Xoay giỏ", say="Lẫn 1", x=-20, start=-20, var=("Lẫn", 1), bug=dict(x=-20, say="Lẫn 2", var=("Lẫn", 2)), twice=1),
    "S362": dict(who="Bạn nhỏ", ready="Chạm cửa", say="Chào", x=-20, start=-20, var=("Sáng", 1), bug=dict(x=-20, say="Nhầm", var=("Sáng", 2)), twice=1),
    "S372": dict(who="Ong", ready="Chạm hoa", say="Hạt", x=-40, start=-40, var=("Lệch", 1), bug=dict(x=-40, say="Lệch", var=("Lệch", 3)), twice=1),
    "S380": dict(who="Ong", ready="Chọn bông", say="Mật 12", x=-36, start=-36, var=("Mật", 12), bug=dict(x=-36, say="Mật 11", var=("Mật", 11)), twice=1),
    "S388": dict(who="Ong", ready="Nối bông", say="Chuỗi 3", x=-30, start=-30, var=("Dài", 3), bug=dict(x=-30, say="Chuỗi 2", var=("Dài", 2)), twice=1),
    "S394": dict(who="Thỏ", ready="Đánh dấu", say="Cờ 2", x=-30, start=-30, var=("Sai", 2), bug=dict(x=-30, say="Cờ 1", var=("Sai", 1)), twice=1),
    "S412": dict(who="Bạn nhỏ", ready="Đặt gang", say="Gang 3", x=-30, start=-30, var=("Trọn", 3), bug=dict(x=-30, say="Gang 2", var=("Trọn", 2)), twice=1),
    "S419": dict(who="Mặt Trời", ready="Chọn nắng", say="Khô 5", x=-40, start=-40, var=("Giọt", 0), bug=dict(x=-40, say="Còn 5", var=("Giọt", 5)), twice=1),
    "S426": dict(who="Bạn nhỏ", ready="Chia quả", say="Trái 2", x=-36, start=-36, var=("A", 2), bug=dict(x=-36, say="Đều", var=("A", 0)), twice=1),
    "S434": dict(who="Bạn nhỏ", ready="Kéo thẻ", say="Chênh 4", x=-30, start=-30, var=("Chênh", 4), bug=dict(x=-30, say="Chênh 2", var=("Chênh", 2)), twice=1),
    "S444": dict(who="Bạn nhỏ", ready="Kéo bàn", say="Thiếu 6", x=-24, start=-24, var=("Thiếu", 6), bug=dict(x=-24, say="Thiếu 12", var=("Thiếu", 12)), twice=1),
    "S462": dict(who="Thỏ", ready="Bấm bước", say="Vượt 20", x=-40, start=-40, var=("Vượt", 20), bug=dict(x=-40, say="Vượt 60", var=("Vượt", 60)), twice=1),
    "S472": dict(who="Giỏ sao", ready="Chọn quả", say="Lệch 1", x=-40, start=-40, var=("Mới", 1), bug=dict(x=-40, say="Nặng thêm", var=("Mới", 7)), twice=1),
    "S482": dict(who="Xe nhỏ", ready="Chọn đường", say="Vòng 11", x=-36, start=-36, var=("Vòng", 11), bug=dict(x=-36, say="Chờ 15", var=("Vòng", 16)), twice=1),
    "S491": dict(who="Thuyền buồm", ready="Chọn sóng", say="Êm 3", x=-30, start=-30, var=("Dài", 3), bug=dict(x=-30, say="Êm 2", var=("Dài", 2)), twice=1),
    "S498": dict(who="Bạn nhỏ", ready="Chọn điểm", say="Còn 1", x=-28, start=-28, var=("Còn", 1), bug=dict(x=-28, say="Còn 2", var=("Còn", 2)), twice=1),
}

pw = sync_playwright().start()
browser = pw.chromium.launch(
    executable_path=chrome,
    args=["--enable-unsafe-swiftshader", "--use-angle=swiftshader", "--autoplay-policy=no-user-gesture-required"],
)
page = browser.new_page(viewport={"width": 1410, "height": 920}, has_touch=True)
page.on("pageerror", lambda e: print("error", str(e)[:250]))
page.route("**/*", serve)
page.goto("http://localhost/")
page.wait_for_timeout(3800)
page.evaluate("""()=>{const root=document.querySelector('#app')._reactRootContainer._internalRoot.current;
function walk(t){if(!t||window.vm)return;let x=t.memoizedProps;
 if(x?.vm?.runtime)window.vm=x.vm;
 walk(t.child);walk(t.sibling)}walk(root)}""")
assert page.evaluate("!!window.vm && typeof Blockly.getMainWorkspace === 'function'")
canvas = page.locator("canvas").first.bounding_box()


def load(file):
    import base64

    data = base64.b64encode(Path(file).read_bytes()).decode()
    page.evaluate(
        """async data=>{await vm.loadProject(Uint8Array.from(atob(data),c=>c.charCodeAt(0)).buffer); vm.emitWorkspaceUpdate();vm.runtime.requestRedraw()}""",
        data,
    )
    page.wait_for_timeout(700)
    page.evaluate(
        "window.said=[];if(!window.heard)vm.runtime.on('SAY',(t,k,s)=>{if(s)window.said.push(s)});window.heard=true"
    )


def shot(code, name):
    page.screenshot(path=out / f"{code}-{name}.jpg", quality=80)


def start():
    page.evaluate("window.said=[]")
    page.locator("img[class*=green-flag]").first.click()
    page.wait_for_timeout(350)


def pos(name):
    return page.evaluate(
        "name=>{const t=vm.runtime.targets.find(t=>t.getName()===name);return [Math.round(t.x),Math.round(t.y),t.currentCostume]}",
        name,
    )


def hit_name(name):
    x, y, _ = pos(name)
    bb = canvas
    page.mouse.click(bb["x"] + bb["width"] * (240 + x) / 480, bb["y"] + bb["height"] * (180 - y) / 360)


def wait_say(text):
    page.wait_for_function("t => window.said.includes(t)", arg=text, timeout=6000)


def said():
    return page.evaluate("window.said")


def value(name):
    return page.evaluate(
        """name=>{const v=Object.values(vm.runtime.getTargetForStage().variables).find(v=>v.name===name);return v?v.value:null}""",
        name,
    )


def backdrop():
    return page.evaluate("vm.runtime.getTargetForStage().currentCostume")


def check(code, spec, bug=False):
    want = spec["bug"] if bug else spec
    xy = pos(spec["who"])
    if "x" in want:
        assert xy[0] == want["x"], (code, "x", xy, want["x"])
    if "y" in want:
        assert xy[1] == want["y"], (code, "y", xy, want["y"])
    if "wear" in want:
        assert xy[2] == want["wear"], (code, "wear", xy[2], want["wear"])
    if "back" in want:
        assert backdrop() == want["back"], (code, "back", backdrop())
    if "var" in want:
        key, num = want["var"]
        assert int(value(key)) == num, (code, key, value(key), num)
    assert want["say"] in said(), (code, said(), want["say"])


def play(code, spec, bug=False):
    taps = spec["twice"] if bug else 1
    phrase = (spec["bug"] if bug else spec)["say"]
    start()
    if not bug:
        wait_say(spec["ready"])
        xy = pos(spec["who"])
        assert xy[0] == spec.get("start", xy[0]), (code, "start", xy)
    for i in range(taps):
        if i:
            page.evaluate("window.said=[]")
        hit_name(spec["who"])
        wait_say(phrase if i == taps - 1 else spec["say"])
    check(code, spec, bug)


codes = sys.argv[1:] or list(CASES)
try:
    for code in codes:
        spec = CASES[code]
        if code in recipes:
            load(tmp.name + f"/{code}-1-canh-mau.sb3")
            shot(code, "starter")
            assemble(page, code)
            shot(code, "blocks")
            play(code, spec)
            shot(code, "assembled")
            print(code, "assembled OK", said())
        load(tmp.name + f"/{code}-2-hoan-chinh.sb3")
        play(code, spec)
        shot(code, "end")
        start()
        assert spec["ready"] in said(), (code, "reset", said())
        xy = pos(spec["who"])
        assert xy[0] == spec.get("start", xy[0]), (code, "reset-x", xy)
        hit_name(spec["who"])
        wait_say(spec["say"])
        hit_name(spec["who"])
        page.wait_for_timeout(400)
        check(code, spec)
        print(code, "twice OK")
        load(tmp.name + f"/{code}-3-tim-loi.sb3")
        play(code, spec, bug=True)
        shot(code, "bug")
        print(code, "bug OK", said())
finally:
    browser.close()
    pw.stop()
    tmp.cleanup()
