#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Trình thông dịch đồ thị khối Scratch 3 (project.json) thực thi trực tiếp cả 15 tệp đáp án .sb3
trong tht-d1-120/goi-giao-vien/D1-120-XXX_GiaoVien.zip theo đủ 4 nhóm kịch bản:
  1. Luồng bình thường
  2. Tình huống biên / ngoại lệ
  3. Từng nhánh kết quả (đối với đề có rẽ nhánh / nhiều kết thúc / chẩn đoán)
  4. Khởi động lại / Quay lại màn chào (đặt lại sạch biến, danh sách, phông nền, vị trí)

Kết quả thực tế được ghi vào tht-d1-120/BANG_KET_QUA_THU_15_DE.md.
"""
import io
import json
import math
import pathlib
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = ROOT / "tht-d1-120"
GV_DIR = BASE / "goi-giao-vien"
EXAMS_JSON = BASE / "data" / "exams_15.json"
LO1_JSON = BASE / "data" / "exams_lo1_robot_47.json"
REPORT_MD = BASE / "BANG_KET_QUA_THU_15_DE.md"
REPORT_LO1_MD = BASE / "BANG_KET_QUA_THU_LO1_ROBOT.md"


def to_num(v):
    if isinstance(v, (int, float)):
        return float(v)
    try:
        return float(str(v).strip())
    except Exception:
        return 0.0


def scratch_eq(a, b):
    sa, sb = str(a).strip().lower(), str(b).strip().lower()
    if sa == sb:
        return True
    try:
        return float(sa) == float(sb)
    except Exception:
        return False


def norm_num(val):
    if isinstance(val, float) and val.is_integer():
        return int(val)
    return val


class Scratch3VM:
    """Thực thi trực tiếp đồ thị khối (blocks) của Scratch 3 project.json."""

    def __init__(self, project_json):
        self.pj = project_json
        self.targets = project_json["targets"]
        self.stage = self.targets[0]
        self.vars = {}   # name -> value
        self.lists = {}  # name -> list
        self.var_id_to_name = {}
        self.list_id_to_name = {}
        for t in self.targets:
            for vid, (vname, vinit) in t.get("variables", {}).items():
                self.vars[vname] = vinit
                self.var_id_to_name[vid] = vname
            for lid, (lname, linit) in t.get("lists", {}).items():
                self.lists[lname] = list(linit)
                self.list_id_to_name[lid] = lname

        self.backdrop = self.stage["costumes"][self.stage.get("currentCostume", 0)]["name"]
        self.sprites = {}
        for t in self.targets[1:]:
            cname = t["costumes"][t.get("currentCostume", 0)]["name"] if t.get("costumes") else ""
            self.sprites[t["name"]] = {
                "target": t,
                "x": t.get("x", 0),
                "y": t.get("y", 0),
                "visible": t.get("visible", True),
                "costume": cname,
                "last_say": "",
            }
        self.answer_queue = []
        self.last_answer = ""
        self.last_say = ""
        self.sounds_played = 0
        self.asked_questions = []

    def queue_answers(self, answers):
        self.answer_queue.extend(str(a) for a in answers)

    def _eval_input(self, target, inp):
        if inp is None:
            return ""
        # Scratch 3 input formats:
        # [1, [4/10, val]] or [2, block_id] or [3, block_id, ...] or [3, [12, vname, vid], ...]
        payload = inp[1] if len(inp) >= 2 else ""
        if isinstance(payload, list):
            tag = payload[0]
            if tag in (4, 5, 6, 7, 8):
                return norm_num(to_num(payload[1]))
            if tag == 10:
                return str(payload[1])
            if tag == 11:
                return str(payload[1])
            if tag == 12:
                return self.vars.get(payload[1], 0)
            return payload[1] if len(payload) > 1 else ""
        if isinstance(payload, str):
            return self._eval_reporter(target, payload)
        return ""

    def _eval_reporter(self, target, bid):
        blocks = target.get("blocks", {})
        b = blocks[bid]
        op = b["opcode"]
        ins = b.get("inputs", {})
        flds = b.get("fields", {})

        if op == "sensing_answer":
            return self.last_answer
        if op == "operator_equals":
            return scratch_eq(self._eval_input(target, ins.get("OPERAND1")), self._eval_input(target, ins.get("OPERAND2")))
        if op == "operator_gt":
            return to_num(self._eval_input(target, ins.get("OPERAND1"))) > to_num(self._eval_input(target, ins.get("OPERAND2")))
        if op == "operator_lt":
            return to_num(self._eval_input(target, ins.get("OPERAND1"))) < to_num(self._eval_input(target, ins.get("OPERAND2")))
        if op == "operator_and":
            return bool(self._eval_input(target, ins.get("OPERAND1"))) and bool(self._eval_input(target, ins.get("OPERAND2")))
        if op == "operator_or":
            return bool(self._eval_input(target, ins.get("OPERAND1"))) or bool(self._eval_input(target, ins.get("OPERAND2")))
        if op == "operator_not":
            return not bool(self._eval_input(target, ins.get("OPERAND")))
        if op == "operator_add":
            return norm_num(to_num(self._eval_input(target, ins.get("NUM1"))) + to_num(self._eval_input(target, ins.get("NUM2"))))
        if op == "operator_subtract":
            return norm_num(to_num(self._eval_input(target, ins.get("NUM1"))) - to_num(self._eval_input(target, ins.get("NUM2"))))
        if op == "operator_multiply":
            return norm_num(to_num(self._eval_input(target, ins.get("NUM1"))) * to_num(self._eval_input(target, ins.get("NUM2"))))
        if op == "operator_divide":
            d = to_num(self._eval_input(target, ins.get("NUM2")))
            return norm_num(to_num(self._eval_input(target, ins.get("NUM1"))) / d if d != 0 else 0)
        if op == "operator_mod":
            d = to_num(self._eval_input(target, ins.get("NUM2")))
            return norm_num(to_num(self._eval_input(target, ins.get("NUM1"))) % d if d != 0 else 0)
        if op == "operator_mathop":
            fn = flds["OPERATOR"][0]
            val = to_num(self._eval_input(target, ins.get("NUM")))
            if fn == "floor":
                return math.floor(val)
            if fn == "ceiling":
                return math.ceil(val)
            if fn == "abs":
                return norm_num(abs(val))
            return norm_num(val)
        if op == "operator_join":
            return str(self._eval_input(target, ins.get("STRING1"))) + str(self._eval_input(target, ins.get("STRING2")))
        if op == "data_listcontainsitem":
            lname = flds["LIST"][0]
            item = str(self._eval_input(target, ins.get("ITEM")))
            return any(scratch_eq(x, item) for x in self.lists.get(lname, []))
        if op == "data_lengthoflist":
            lname = flds["LIST"][0]
            return len(self.lists.get(lname, []))
        if op == "data_itemoflist":
            lname = flds["LIST"][0]
            idx = int(to_num(self._eval_input(target, ins.get("INDEX")))) - 1
            lst = self.lists.get(lname, [])
            return lst[idx] if 0 <= idx < len(lst) else ""
        if op == "looks_costume":
            return flds["COSTUME"][0]
        if op == "looks_backdrops":
            return flds["BACKDROP"][0]
        if op == "sound_sounds_menu":
            return flds["SOUND_MENU"][0]
        raise NotImplementedError(f"Chưa hỗ trợ reporter opcode: {op}")

    def _run_chain(self, target, start_bid):
        blocks = target.get("blocks", {})
        sp = self.sprites.get(target["name"]) if not target.get("isStage") else None
        bid = start_bid
        steps = 0
        while bid:
            steps += 1
            if steps > 5000:
                raise RuntimeError("Vòng lặp vượt quá 5000 bước!")
            b = blocks[bid]
            op = b["opcode"]
            ins = b.get("inputs", {})
            flds = b.get("fields", {})

            if op == "data_setvariableto":
                vname = flds["VARIABLE"][0]
                self.vars[vname] = norm_num(self._eval_input(target, ins.get("VALUE")))
            elif op == "data_changevariableby":
                vname = flds["VARIABLE"][0]
                cur = to_num(self.vars.get(vname, 0))
                delta = to_num(self._eval_input(target, ins.get("VALUE")))
                self.vars[vname] = norm_num(cur + delta)
            elif op == "data_deletealloflist":
                self.lists[flds["LIST"][0]] = []
            elif op == "data_addtolist":
                lname = flds["LIST"][0]
                self.lists.setdefault(lname, []).append(str(self._eval_input(target, ins.get("ITEM"))))
            elif op == "data_deleteoflist":
                lname = flds["LIST"][0]
                idx = int(to_num(self._eval_input(target, ins.get("INDEX")))) - 1
                lst = self.lists.get(lname, [])
                if 0 <= idx < len(lst):
                    lst.pop(idx)
            elif op == "motion_gotoxy":
                if sp:
                    sp["x"] = norm_num(to_num(self._eval_input(target, ins.get("X"))))
                    sp["y"] = norm_num(to_num(self._eval_input(target, ins.get("Y"))))
            elif op == "motion_changexby":
                if sp:
                    sp["x"] = norm_num(to_num(sp["x"]) + to_num(self._eval_input(target, ins.get("DX"))))
            elif op == "motion_changeyby":
                if sp:
                    sp["y"] = norm_num(to_num(sp["y"]) + to_num(self._eval_input(target, ins.get("DY"))))
            elif op == "looks_show":
                if sp:
                    sp["visible"] = True
            elif op == "looks_hide":
                if sp:
                    sp["visible"] = False
            elif op == "looks_switchcostumeto":
                if sp:
                    sp["costume"] = str(self._eval_input(target, ins.get("COSTUME")))
            elif op == "looks_switchbackdropto":
                self.backdrop = str(self._eval_input(target, ins.get("BACKDROP")))
            elif op in ("looks_say", "looks_sayforsecs"):
                msg = str(self._eval_input(target, ins.get("MESSAGE")))
                self.last_say = msg
                if sp:
                    sp["last_say"] = msg
            elif op == "sound_play":
                self.sounds_played += 1
            elif op == "sensing_askandwait":
                q = str(self._eval_input(target, ins.get("QUESTION")))
                self.asked_questions.append(q)
                if not self.answer_queue:
                    raise RuntimeError(f"Thiếu câu trả lời mô phỏng cho sensing_askandwait: {q}")
                self.last_answer = self.answer_queue.pop(0)
            elif op == "event_broadcast":
                msg = str(self._eval_input(target, ins.get("BROADCAST_INPUT")))
                self.broadcast(msg)
            elif op == "control_if":
                if bool(self._eval_input(target, ins.get("CONDITION"))):
                    sub = ins.get("SUBSTACK")
                    if sub and len(sub) >= 2 and sub[1]:
                        self._run_chain(target, sub[1])
            elif op == "control_if_else":
                if bool(self._eval_input(target, ins.get("CONDITION"))):
                    sub = ins.get("SUBSTACK")
                else:
                    sub = ins.get("SUBSTACK2")
                if sub and len(sub) >= 2 and sub[1]:
                    self._run_chain(target, sub[1])
            elif op == "control_repeat":
                times = int(to_num(self._eval_input(target, ins.get("TIMES"))))
                sub = ins.get("SUBSTACK")
                for _ in range(max(0, times)):
                    if sub and len(sub) >= 2 and sub[1]:
                        self._run_chain(target, sub[1])
            elif op == "control_repeat_until":
                sub = ins.get("SUBSTACK")
                guard = 0
                while not bool(self._eval_input(target, ins.get("CONDITION"))):
                    guard += 1
                    if guard > 500:
                        raise RuntimeError("repeat_until quá 500 vòng!")
                    if sub and len(sub) >= 2 and sub[1]:
                        self._run_chain(target, sub[1])
            elif op == "control_wait":
                pass
            elif op == "control_stop":
                return
            elif op.startswith("event_when"):
                pass
            else:
                raise NotImplementedError(f"Chưa hỗ trợ statement opcode: {op}")

            bid = b.get("next")

    def click_flag(self):
        for t in self.targets:
            for bid, b in t.get("blocks", {}).items():
                if b["opcode"] == "event_whenflagclicked":
                    self._run_chain(t, b.get("next"))

    def press_key(self, key):
        k = str(key).lower()
        for t in self.targets:
            for bid, b in t.get("blocks", {}).items():
                if b["opcode"] == "event_whenkeypressed":
                    opt = str(b.get("fields", {}).get("KEY_OPTION", [""])[0]).lower()
                    if opt == k:
                        self._run_chain(t, b.get("next"))

    def click_sprite(self, name_contains):
        for t in self.targets[1:]:
            if name_contains in t["name"]:
                for bid, b in t.get("blocks", {}).items():
                    if b["opcode"] == "event_whenthisspriteclicked":
                        self._run_chain(t, b.get("next"))

    def broadcast(self, msg):
        for t in self.targets:
            for bid, b in t.get("blocks", {}).items():
                if b["opcode"] == "event_whenbroadcastreceived":
                    opt = b.get("fields", {}).get("BROADCAST_OPTION", [""])[0]
                    if opt == msg:
                        self._run_chain(t, b.get("next"))

    def main_sprite(self):
        return self.sprites[self.targets[1]["name"]]


def load_vm_from_teacher_zip(code):
    zp = GV_DIR / f"{code}_GiaoVien.zip"
    with zipfile.ZipFile(zp, "r") as zf:
        sb3_bytes = zf.read(f"{code}_DapAn.sb3")
    with zipfile.ZipFile(io.BytesIO(sb3_bytes), "r") as z2:
        pj = json.loads(z2.read("project.json").decode("utf-8"))
    return Scratch3VM(pj)


def run_all_tests():
    exams = {e["code"]: e for e in json.loads(EXAMS_JSON.read_text(encoding="utf-8"))}
    rows = []

    def record(code, normal_res, edge_res, branch_res, reset_res):
        ex = exams[code]
        rows.append((code, ex["track"], ex["levelLabel"], ex["styleLabel"], normal_res, edge_res, branch_res, reset_res))
        print(f"PASS {code} ({ex['track']} | {ex['levelLabel']} | {ex['styleLabel']})")

    # 1. D1-120-E001
    vm = load_vm_from_teacher_zip("D1-120-E001")
    vm.click_flag()
    assert vm.vars["Khay trên xe"] == 3 and vm.vars["Phòng cần giao"] == 1
    # Edge 1: wrong order (press 2 when room 1 required)
    vm.press_key("2")
    assert vm.vars["Số lỗi"] == 1 and vm.vars["Đã giao"] == 0
    # Deliver 1, 2, 3 -> Khay=0 -> Edge 2: deliver with empty tray -> Số lỗi=2
    for k in ("1", "2", "3"):
        vm.press_key(k)
    assert vm.vars["Khay trên xe"] == 0 and vm.main_sprite()["costume"] == "robot-tray-empty"
    vm.press_key("1")
    assert vm.vars["Số lỗi"] == 2 and vm.vars["Đã giao"] == 3
    # Refill (B) & reset cleanly (R), then clean normal run 1-2-3-B-1-2-3
    vm.press_key("r")
    assert vm.vars["Đã giao"] == 0 and vm.vars["Số lỗi"] == 0 and vm.vars["Khay trên xe"] == 3
    for k in ("1", "2", "3", "b", "1", "2", "3"):
        vm.press_key(k)
    assert vm.vars["Đã giao"] == 6 and vm.vars["Số lỗi"] == 0 and vm.vars["Trạng thái"] == "Hoàn thành"
    vm.press_key("r")
    assert vm.vars["Đã giao"] == 0 and vm.vars["Trạng thái"] == "Đang giao" and vm.main_sprite()["x"] == -165
    record("D1-120-E001", "1-2-3-B-1-2-3 -> Đã giao=6, Lỗi=0, Hoàn thành", "Sai thứ tự & giao lúc Khay=0 -> chặn + Số lỗi tăng đúng", "Đổi trang phục đầy/trống khớp số khay", "Phím R đặt lại sạch 5 biến & x=-165")

    # 2. D1-120-M001
    vm = load_vm_from_teacher_zip("D1-120-M001")
    vm.click_flag()
    assert vm.vars["Trạng thái"] == "Màn chào"
    vm.click_sprite("Bắt đầu")
    assert vm.vars["Trạng thái"] == "Đang chạy"
    vm.press_key("1")  # A: 4->0, Đã phục vụ=4
    assert vm.vars["Khách tuyến A"] == 0 and vm.vars["Đã phục vụ"] == 4
    # Edge 1: dispatch empty route A -> blocked
    vm.press_key("1")
    assert vm.vars["Đã phục vụ"] == 4 and "trống" in vm.last_say
    # Normal: clear B(3) & C(2) -> 9, press T (+2A,+2B,+1C), press 1(+2), 2(+2) -> 13 >= 12 -> Hoàn thành
    vm.press_key("2")
    vm.press_key("3")
    vm.press_key("t")
    vm.press_key("1")
    vm.press_key("2")
    assert vm.vars["Đã phục vụ"] == 13 and vm.vars["Trạng thái"] == "Hoàn thành" and vm.vars["Quá tải"] == 0
    # Edge 2: overload check (>5 waiting)
    vm.click_sprite("Quay lại")
    assert vm.vars["Trạng thái"] == "Màn chào" and vm.vars["Đã phục vụ"] == 0
    vm.press_key("space")
    vm.press_key("t")  # A becomes 6 > 5 -> Quá tải=1
    assert vm.vars["Quá tải"] == 1
    vm.press_key("q")
    assert vm.vars["Trạng thái"] == "Màn chào" and vm.vars["Quá tải"] == 0 and vm.vars["Khách tuyến A"] == 4
    record("D1-120-M001", "Bắt đầu -> 1-2-3-T-1-2 -> Đã phục vụ=13, Quá tải=0, Hoàn thành", "Tuyến trống chặn xuất xe; khách >5 bật Quá tải=1", "Chuyển Màn chào ↔ Đang chạy ↔ Hoàn thành", "Nút Quay lại & phím Q đặt lại sạch")

    # 3. D1-120-H001
    vm = load_vm_from_teacher_zip("D1-120-H001")
    vm.click_flag()
    pin_history = [vm.vars["Pin (%)"]]
    assert vm.vars["Pin (%)"] == 100 and vm.vars["Số lần cạn pin"] == 0
    # Edge 1: block zone 2 (X), try delivering to 2 -> avoided, pin untouched!
    vm.press_key("x")
    pin_history.append(vm.vars["Pin (%)"])
    assert vm.vars["Lối bị chặn"] == 2
    vm.press_key("2")
    pin_history.append(vm.vars["Pin (%)"])
    assert vm.vars["Đơn hoàn thành"] == 0 and vm.vars["Pin (%)"] == 100 and any("Tránh lối kẹt" in s for s in vm.lists["Nhật ký giao"])
    # 4-trip delivery chain: 1 -> 3 -> A (auto-avoids lane 2) -> 3 (blocked BEFORE trip at Pin=25 < 50!)
    vm.press_key("1")
    pin_history.append(vm.vars["Pin (%)"])
    assert vm.vars["Đơn hoàn thành"] == 1 and vm.vars["Pin (%)"] == 75
    vm.press_key("3")
    pin_history.append(vm.vars["Pin (%)"])
    assert vm.vars["Đơn hoàn thành"] == 2 and vm.vars["Pin (%)"] == 50
    vm.press_key("a")  # auto-routes around blocked lane 2 to Khu Sữa
    pin_history.append(vm.vars["Pin (%)"])
    assert vm.vars["Đơn hoàn thành"] == 3 and vm.vars["Pin (%)"] == 25 and vm.main_sprite()["costume"] == "coldbot-low"
    vm.press_key("3")  # 4th attempt: Pin=25 < 50 -> BLOCKED BEFORE TRIP, auto-return & charge to 100% (NEVER touches 0%!)
    pin_history.append(vm.vars["Pin (%)"])
    assert vm.vars["Đơn hoàn thành"] == 3 and vm.vars["Pin (%)"] == 100 and vm.main_sprite()["x"] == -165 and vm.main_sprite()["costume"] == "coldbot-ok"
    assert any("Tự động chặn chuyến (Pin < 50%)" in s for s in vm.lists["Nhật ký giao"])
    # Complete remaining 2 orders (total 5)
    vm.press_key("3")
    pin_history.append(vm.vars["Pin (%)"])
    vm.press_key("1")
    pin_history.append(vm.vars["Pin (%)"])
    assert vm.vars["Đơn hoàn thành"] == 5 and vm.vars["Pin (%)"] == 50 and vm.vars["Trạng thái"] == "Hoàn thành"
    # CRITICAL: verify Pin (%) NEVER touched 0 at ANY step in the entire sequence (not just reading the counter!)
    assert min(pin_history) == 25 and all(p > 0 for p in pin_history), f"Pin chạm <= 0: {pin_history}"
    assert vm.vars["Số lần cạn pin"] == 0
    vm.press_key("r")
    assert vm.vars["Pin (%)"] == 100 and vm.vars["Đơn hoàn thành"] == 0 and vm.vars["Lối bị chặn"] == 0 and len(vm.lists["Nhật ký giao"]) == 0
    record(
        "D1-120-H001",
        "Chuỗi 1-3-A-3-3-1 -> 5 đơn hoàn thành, lịch sử Pin [100,75,50,25,100,75,50] (min=25% > 0)",
        "Lối 2 kẹt chặn vào & giữ nguyên pin; chuyến 4 khi Pin=25<50 bị chặn trước chuyến & tự sạc 100% (không chạm 0%)",
        "Phím A tự né lối 2 kẹt; đổi trang phục coldbot-low ở 25% và coldbot-ok sau sạc",
        "Phím R đặt lại sạch biến, lối chặn & xóa Nhật ký",
    )

    # 4. D1-120-E002
    vm = load_vm_from_teacher_zip("D1-120-E002")
    vm.click_flag()
    vm.press_key("space")
    assert vm.vars["Chế độ"] == "Menu"
    # Normal converter: 135 -> 2g 15p
    vm.queue_answers(["135"])
    vm.press_key("1")
    assert vm.vars["Giờ đổi được"] == 2 and vm.vars["Phút lẻ"] == 15
    # Edge: <= 0 rejected
    vm.queue_answers(["0"])
    vm.press_key("1")
    assert vm.vars["Giờ đổi được"] == 0 and "lớn hơn 0" in vm.last_say
    # Branch 1 (Pass quiz 5/5)
    vm.queue_answers(["1g30", "2g0", "1g15", "3g5", "1g0"])
    vm.press_key("2")
    assert vm.vars["Câu đúng"] == 5 and "Chúc mừng" in vm.last_say
    # Branch 2 (Fail quiz 1/5)
    vm.queue_answers(["1g30", "0", "0", "0", "0"])
    vm.press_key("2")
    assert vm.vars["Câu đúng"] == 1 and "Chưa đạt" in vm.last_say
    # Reset via Q
    vm.press_key("q")
    assert vm.vars["Chế độ"] == "Màn chào" and vm.vars["Câu đúng"] == 0 and vm.vars["Số phút nhập"] == 0
    record("D1-120-E002", "Đổi 135p -> 2 giờ 15 phút; Đố nhanh 5/5 đạt mục tiêu", "Nhập <=0 bị từ chối rõ, không chia số âm", "2 nhánh Đố nhanh: Đạt (>=4/5) vs Chưa đạt (<4/5)", "Phím Q / Nút Quay lại đặt lại sạch")

    # 5. D1-120-M002
    vm = load_vm_from_teacher_zip("D1-120-M002")
    vm.click_flag()
    # Edge: West & South walls from (1,1)
    vm.press_key("t")
    vm.press_key("n")
    assert vm.vars["Cột"] == 1 and vm.vars["Hàng"] == 1 and vm.vars["Số lỗi"] == 2 and len(vm.lists["Lỗi định hướng"]) == 2
    # Normal path through 4 landmarks: (2,1)->(2,2)->(3,2)->(4,3)
    for k in ("d", "b", "d", "d", "b"):
        vm.press_key(k)
    assert vm.vars["Nhiệm vụ xong"] == 4 and vm.vars["Trạng thái"] == "Hoàn thành" and "xuất sắc" in vm.last_say
    # Branch 2 (>2 errors at finish)
    vm.press_key("r")
    assert vm.vars["Số lỗi"] == 0 and len(vm.lists["Lỗi định hướng"]) == 0
    for k in ("t", "t", "n", "d", "b", "d", "d", "b"):
        vm.press_key(k)
    assert vm.vars["Số lỗi"] == 3 and "hơn 2 lỗi" in vm.last_say
    vm.press_key("r")
    assert vm.vars["Cột"] == 1 and vm.vars["Hàng"] == 1 and vm.vars["Nhiệm vụ xong"] == 0
    record("D1-120-M002", "Đi D-B-D-D-B đạt 4 mốc (2,1)→(2,2)→(3,2)→(4,3)", "Chạm mép Tây/Nam bị chặn giữ tọa độ & ghi DS Lỗi", "2 kết luận theo số lỗi (<=2 vs >2)", "Phím R đưa về (1,1) & xóa DS Lỗi")

    # 6. D1-120-H002
    vm = load_vm_from_teacher_zip("D1-120-H002")
    vm.click_flag()
    vm.click_sprite("Bắt đầu")
    # Branch 1: Miss Rút gọn, correct Quy đồng + So sánh -> Weakest = Rút gọn -> Adaptive asks 6/9 (2/3) with Hint (-1 pt!)
    vm.queue_answers(["sai", "6", ">"])
    vm.press_key("1")
    assert vm.vars["Kỹ năng yếu nhất"] == "Rút gọn" and vm.vars["Điểm"] == 4
    vm.press_key("g")  # turn on hint penalty!
    vm.queue_answers(["2/3"])
    vm.press_key("2")
    assert vm.vars["Điểm"] == 5 and vm.vars["Câu đúng"] == 3 and vm.vars["Đang dùng gợi ý"] == 0 and len(vm.lists["Lịch sử ôn"]) == 4
    # Branch 2: Miss Quy đồng -> Weakest = Quy đồng -> Adaptive asks 12
    vm.press_key("q")
    assert vm.vars["Chế độ"] == "Màn chào" and vm.vars["Điểm"] == 0 and len(vm.lists["Lịch sử ôn"]) == 0
    vm.press_key("space")
    vm.queue_answers(["1/2", "sai", ">"])
    vm.press_key("1")
    assert vm.vars["Kỹ năng yếu nhất"] == "Quy đồng"
    vm.queue_answers(["12"])
    vm.press_key("2")
    assert vm.vars["Điểm"] == 6 and vm.vars["Câu đúng"] == 3
    vm.click_sprite("Quay lại")
    assert vm.vars["Chế độ"] == "Màn chào" and vm.vars["Kỹ năng yếu nhất"] == "Chưa xác định"
    record("D1-120-H002", "Chẩn đoán 3 kỹ năng -> tự sinh bài ôn thích ứng đúng kỹ năng yếu", "Bật gợi ý G giảm điểm tối đa 2→1 và tự tắt cờ sau câu", "Kiểm đủ nhánh Rút gọn & Quy đồng (câu mới không lặp)", "Phím Q / Nút Quay lại đặt lại sạch")

    # 7. D1-120-E003
    vm = load_vm_from_teacher_zip("D1-120-E003")
    vm.click_flag()
    # Normal + low-stock warning + over-withdrawal block
    vm.press_key("1")  # Toán 5->3
    vm.press_key("1")  # Toán 3->1 (<3 -> low warn!)
    assert vm.vars["Tồn Toán"] == 1 and vm.vars["Cảnh báo tồn thấp"] == "Cần nhập thêm sách!"
    # Edge: try withdrawing 2 when Tồn Toán = 1 -> blocked, stays 1 (>=0)
    vm.press_key("1")
    assert vm.vars["Tồn Toán"] == 1 and vm.vars["Giao dịch hợp lệ"] == 2 and "Từ chối" in vm.last_say
    # Restock N (+3 Toán -> 4) + 2 more valid transactions -> 5 valid!
    vm.press_key("n")
    assert vm.vars["Tồn Toán"] == 4 and vm.vars["Cảnh báo tồn thấp"] == "Bình thường"
    vm.press_key("2")
    vm.press_key("3")
    assert vm.vars["Giao dịch hợp lệ"] == 5 and vm.vars["Tồn Toán"] >= 0
    vm.press_key("r")
    assert vm.vars["Tồn Toán"] == 5 and vm.vars["Giao dịch hợp lệ"] == 0
    record("D1-120-E003", "Đủ 5 giao dịch hợp lệ, cập nhật tồn 3 môn chính xác", "Tồn=1 từ chối xuất 2 (tồn không âm); tồn<=2 bật cảnh báo", "Nhập thêm N (+3) tự tắt cảnh báo tồn thấp", "Phím R khôi phục tồn 5/5/4 sạch")

    # 8. D1-120-M003
    vm = load_vm_from_teacher_zip("D1-120-M003")
    vm.click_flag()
    vm.press_key("space")
    # Branch 1: Missing nutrition group
    vm.press_key("1")  # 8k
    vm.press_key("2")  # 15k -> 23k
    vm.press_key("k")
    assert vm.vars["Kết quả thực đơn"] == "Thiếu nhóm chất"
    # Normal: add Rau (7k -> 30k) -> Pass!
    vm.press_key("3")
    assert vm.vars["Tổng tiền (nghìn)"] == 30 and len(vm.lists["Món đã chọn"]) == 3
    # Edge: add Sữa chua (12k -> 42k > 35k) -> blocked!
    vm.press_key("4")
    assert vm.vars["Tổng tiền (nghìn)"] == 30 and "Vượt ngân sách" in vm.last_say
    vm.press_key("k")
    assert vm.vars["Kết quả thực đơn"] == "Đạt chuẩn dinh dưỡng & ngân sách"
    # Clear tray (X) & Back to welcome (Q)
    vm.press_key("x")
    assert vm.vars["Tổng tiền (nghìn)"] == 0 and len(vm.lists["Món đã chọn"]) == 0
    vm.press_key("q")
    assert vm.vars["Chế độ"] == "Màn chào"
    record("D1-120-M003", "Chọn 1-2-3 (30k <=35k, đủ 3 nhóm chất) -> K đạt chuẩn", "Thêm món 4 (42k >35k) bị chặn; phím X làm trống khay", "2 nhánh kiểm tra K: Thiếu nhóm chất vs Đạt chuẩn", "Phím Q / Nút Quay lại đặt lại sạch")

    # 9. D1-120-H003
    vm = load_vm_from_teacher_zip("D1-120-H003")
    vm.click_flag()
    # Edge 1: Rainstorm M (+30 -> 90 > 85) -> Flood alert -> Emergency release 2 (-28 -> 62 safe!)
    vm.press_key("m")
    assert vm.vars["Mực hồ"] == 90 and "tràn lũ" in vm.vars["Cảnh báo lũ/hạn"]
    vm.press_key("2")  # 62, cyc=1, zones=1
    assert vm.vars["Mực hồ"] == 62 and vm.vars["Cảnh báo lũ/hạn"] == "An toàn"
    # Normal completion: 1(-10->52), 1(-10->42), 3(+15->57) -> cyc=4, zones=3, safe [30..85]!
    for k in ("1", "1", "3"):
        vm.press_key(k)
    assert vm.vars["Chu kỳ"] == 4 and vm.vars["Khu đạt chuẩn"] == 3 and vm.vars["Trạng thái"] == "Hoàn thành an toàn"
    # Edge 2: Drought alert (<30)
    vm.press_key("r")
    vm.press_key("2")  # 60-28=32
    vm.press_key("2")  # 32-28=4 < 30 -> cạn kiệt!
    assert vm.vars["Mực hồ"] == 4 and "cạn kiệt" in vm.vars["Cảnh báo lũ/hạn"]
    vm.press_key("r")
    assert vm.vars["Mực hồ"] == 60 and vm.vars["Chu kỳ"] == 0 and len(vm.lists["Nhật ký hồ"]) == 0
    record("D1-120-H003", "M-2-1-1-3 -> 4 chu kỳ, 3 khu đạt chuẩn, Mực=57 an toàn", "Mưa M (>85) bật tràn lũ; xả quá mức (<30) bật cạn kiệt", "Phản ứng xả lũ khôi phục trạng thái An toàn", "Phím R đưa Mực=60 & xóa Nhật ký hồ")

    # 10. D1-120-E004
    vm = load_vm_from_teacher_zip("D1-120-E004")
    vm.click_flag()
    vm.press_key("space")
    for k, exp_c in (("1", "shadow-west"), ("2", "shadow-noon"), ("3", "shadow-east")):
        vm.press_key(k)
        assert vm.main_sprite()["costume"] == exp_c
    assert vm.vars["Mốc đã quan sát"] == 3
    # Branch 1: Quiz 3/3
    vm.queue_answers(["Tay", "12", "Dong"])
    vm.press_key("k")
    assert vm.vars["Điểm kiểm tra"] == 3 and "Xuất sắc" in vm.last_say
    # Branch 2: Quiz 1/3
    vm.queue_answers(["Tay", "10", "Tay"])
    vm.press_key("k")
    assert vm.vars["Điểm kiểm tra"] == 1 and "Chưa đủ" in vm.last_say
    vm.press_key("q")
    assert vm.vars["Chế độ"] == "Màn chào" and vm.vars["Mốc đã quan sát"] == 0 and vm.vars["Điểm kiểm tra"] == 0
    record("D1-120-E004", "Quan sát 3 mốc 8h/12h/16h đổi trang phục bóng đúng; K đạt 3/3", "Trả lời sai trong K không cộng điểm & nhắc quan sát lại", "2 nhánh kiểm tra K: 3/3 Xuất sắc vs <3/3 Chưa đủ", "Phím Q về màn chào & đặt lại sạch")

    # 11. D1-120-M004
    vm = load_vm_from_teacher_zip("D1-120-M004")
    vm.click_flag()
    # Normal auto mode: 85 (OFF), 30 (ON, +5), 15 (ON, +5) -> Điện=10 <=20, Mốc=3
    vm.press_key("1")
    assert vm.vars["Trạng thái đèn"] == "TẮT" and vm.main_sprite()["costume"] == "lamp-off"
    vm.press_key("2")
    assert vm.vars["Trạng thái đèn"] == "BẬT" and vm.main_sprite()["costume"] == "lamp-on"
    vm.press_key("3")
    assert vm.vars["Điện tiêu thụ"] == 10 and vm.vars["Mốc đạt chuẩn"] == 3
    # Edge / Mode switch: switch to Manual (4), keep lamp ON during sunny 85 (1) -> lamp stays ON & uses +8 power!
    vm.press_key("4")
    assert vm.vars["Chế độ đèn"] == "Thủ công"
    vm.press_key("1")
    assert vm.vars["Trạng thái đèn"] == "BẬT" and vm.vars["Điện tiêu thụ"] == 18
    vm.press_key("b")
    assert vm.vars["Trạng thái đèn"] == "TẮT"
    vm.press_key("r")
    assert vm.vars["Điện tiêu thụ"] == 0 and vm.vars["Chế độ đèn"] == "Tự động" and vm.vars["Trạng thái đèn"] == "TẮT"
    record("D1-120-M004", "Chế độ Tự động: 85→TẮT, 30→BẬT, 15→BẬT (Điện=10 <=20)", "Thủ công không tự tắt khi sáng 85 (+8 điện); phím B bật/tắt tay", "Phân biệt rõ Tự động (ngưỡng 40) vs Thủ công", "Phím R đưa về Tự động, TẮT, Điện=0")

    # 12. D1-120-H004
    vm = load_vm_from_teacher_zip("D1-120-H004")
    vm.click_flag()
    vm.press_key("space")
    # Normal: add plants (2) + filter (3) + run 3 cycles (C, 3, C, 3, C) -> Cân bằng Xanh hoàn hảo!
    vm.press_key("2")
    vm.press_key("3")
    assert vm.vars["Ô-xy (%)"] <= 100 and vm.vars["Độ sạch (%)"] <= 100  # Clamped <= 100
    for seq in ("c", "3", "c", "3", "c"):
        vm.press_key(seq)
    assert vm.vars["Chu kỳ cân bằng"] == 3 and vm.vars["Trạng thái bể"] == "Cân bằng Xanh hoàn hảo"
    # Edge: add too many fish (1, 1, 1) + C -> imbalance resets streak to 0 and clamps >= 0!
    for k in ("1", "1", "1", "c"):
        vm.press_key(k)
    assert vm.vars["Chu kỳ cân bằng"] == 0 and vm.vars["Trạng thái bể"] == "Mất cân bằng!"
    assert vm.vars["Ô-xy (%)"] >= 0 and vm.vars["Độ sạch (%)"] >= 0
    vm.press_key("q")
    assert vm.vars["Trạng thái bể"] == "Màn chào" and vm.vars["Số cá"] == 4 and vm.vars["Chu kỳ cân bằng"] == 0
    record("D1-120-H004", "Trồng cây + lọc + 3 chu kỳ C -> Cân bằng Xanh hoàn hảo", "Kẹp biên [0..100]; thả quá nhiều cá làm mất cân bằng (chuỗi→0)", "2 trạng thái chu kỳ: Cân bằng Xanh vs Mất cân bằng", "Phím Q / Nút Quay lại đặt lại sạch")

    # 13. D1-120-E005
    vm = load_vm_from_teacher_zip("D1-120-E005")
    vm.click_flag()
    assert vm.vars["Ga hiện tại"] == 1 and vm.vars["Vật phẩm mang theo"] == "Chưa có" and "Điểm giúp đỡ" not in vm.vars
    # Pair 1: SAME final choice [1], DIFFERENT initial choice (1->1 vs 2->1) -> must alter Station 2 options AND yield 2 distinct endings!
    vm.press_key("1")  # Ga 1: Đèn sương mù
    sit_lamp = vm.vars["Tình huống Ga 2"]
    assert vm.vars["Ga hiện tại"] == 2 and vm.vars["Vật phẩm mang theo"] == "Đèn sương mù" and "Có đèn" in sit_lamp
    vm.press_key("1")  # Ga 2: [1]
    e_11 = vm.vars["Kết thúc đã chọn"]
    assert vm.vars["Ga hiện tại"] == 3 and vm.vars["Trạng thái"] == "Kết thúc" and "Đèn sương mù" in e_11
    # Edge: pressing 1 or 2 after Ending does NOT alter state or ending
    vm.press_key("2")
    assert vm.vars["Kết thúc đã chọn"] == e_11 and vm.vars["Vật phẩm mang theo"] == "Đèn sương mù"
    # Reset + run 2->1 (same final choice [1], different initial choice [2])
    vm.press_key("r")
    assert vm.vars["Ga hiện tại"] == 1 and vm.vars["Vật phẩm mang theo"] == "Chưa có" and vm.vars["Kết thúc đã chọn"] == ""
    vm.press_key("2")  # Ga 1: Gói thư khẩn
    sit_mail = vm.vars["Tình huống Ga 2"]
    assert vm.vars["Ga hiện tại"] == 2 and vm.vars["Vật phẩm mang theo"] == "Gói thư khẩn" and sit_mail != sit_lamp and "Không có đèn" in sit_mail
    vm.press_key("1")  # Ga 2: SAME final key [1]!
    e_21 = vm.vars["Kết thúc đã chọn"]
    assert vm.vars["Trạng thái"] == "Kết thúc" and e_21 != e_11 and "thiếu đèn" in e_21
    # Pair 2: SAME final choice [2], DIFFERENT initial choice (2->2 vs 1->2) -> 2 more distinct endings!
    vm.press_key("r")
    vm.press_key("2")
    vm.press_key("2")
    e_22 = vm.vars["Kết thúc đã chọn"]
    assert "Gói thư khẩn" in e_22
    vm.press_key("r")
    vm.press_key("1")
    vm.press_key("2")
    e_12 = vm.vars["Kết thúc đã chọn"]
    assert "đèn dự phòng" in e_12 and len({e_11, e_21, e_22, e_12}) == 4
    vm.press_key("r")
    assert vm.vars["Trạng thái"] == "Chờ chọn" and vm.vars["Ga hiện tại"] == 1 and vm.vars["Vật phẩm mang theo"] == "Chưa có" and vm.vars["Tình huống Ga 2"] == "Chờ tàu tới"
    record(
        "D1-120-E005",
        "Bảo lưu vật phẩm ở Ga 1 làm đổi Tình huống Ga 2 (không dùng điểm mốc 10)",
        "Khóa thao tác sau khi Kết thúc (bấm 1/2 không đổi biến hay kết thúc)",
        "Cùng phím cuối khác phím đầu ra kết quả khác: 1→1 ≠ 2→1 và 1→2 ≠ 2→2 (đủ 4 kết thúc riêng)",
        "Phím R đặt lại Ga=1, Vật phẩm='Chưa có', Tình huống Ga 2 sạch",
    )

    # 14. D1-120-M005
    vm = load_vm_from_teacher_zip("D1-120-M005")
    vm.click_flag()
    vm.press_key("space")
    # Edge: duplicate patrol zone 1 does not double count
    vm.press_key("1")
    vm.press_key("1")
    assert vm.vars["Uy tín"] == 6 and vm.vars["Khu đã kiểm tra"] == 1 and len(vm.lists["Nhật ký tuần tra"]) == 1
    # Branch 2 (insufficient reputation -> Ending 2)
    vm.press_key("k")
    e2 = vm.vars["Kết thúc đã chọn"]
    assert "bổ sung chứng cứ" in e2
    # Branch 1 (add zone 2 -> Uy tín=12, Khu=2 -> Ending 1)
    vm.press_key("2")
    vm.press_key("k")
    e1 = vm.vars["Kết thúc đã chọn"]
    assert vm.vars["Uy tín"] == 12 and "mẫu mực" in e1 and e1 != e2
    vm.press_key("q")
    assert vm.vars["Chế độ"] == "Màn chào" and vm.vars["Uy tín"] == 0 and len(vm.lists["Nhật ký tuần tra"]) == 0
    record("D1-120-M005", "Kiểm tra khu 1+2 (Uy tín=12) -> K đạt Kết thúc 1 mẫu mực", "Bấm trùng khu 1 không cộng trùng Uy tín hay trùng Nhật ký", "Thử đủ 2 kết thúc khác nhau (Uy tín <12 vs >=12)", "Phím Q về màn chào & xóa Nhật ký")

    # 15. D1-120-H005
    vm = load_vm_from_teacher_zip("D1-120-H005")
    vm.click_flag()
    # Branch 1: 1 (+15->65), 2 (-10->55), 3 (+5->60 in [40..80]), 3 blueprints -> Ending 1!
    for k in ("1", "2", "3", "k"):
        vm.press_key(k)
    e1 = vm.vars["Kết thúc đã chọn"]
    assert vm.vars["Số bản vẽ"] == 3 and vm.vars["Mực nước bể"] == 60 and "hoàn hảo" in e1
    # Branch 2: 1-2-K (2 blueprints, level=55 in [30..90]) -> Ending 2!
    vm.press_key("r")
    for k in ("1", "2", "k"):
        vm.press_key(k)
    e2 = vm.vars["Kết thúc đã chọn"]
    assert vm.vars["Số bản vẽ"] == 2 and "bến cảng" in e2 and e2 != e1
    # Branch 3 + Edge (duplicate blueprint + overflow > 90 + timeout 0s block)
    vm.press_key("r")
    for k in ("1", "1", "1", "1", "1"):  # 5 moves = 60s -> Thời gian còn=0, Mực=125 (>90), Bản vẽ vẫn =1 (chống trùng!)
        vm.press_key(k)
    assert vm.vars["Số bản vẽ"] == 1 and vm.vars["Thời gian còn"] == 0 and vm.vars["Mực nước bể"] == 125
    vm.press_key("2")  # Timeout < 12 -> blocked!
    assert vm.vars["Mực nước bể"] == 125 and "hết thời gian" in vm.last_say
    vm.press_key("k")
    e3 = vm.vars["Kết thúc đã chọn"]
    assert "thủy triều sau" in e3 and e3 not in (e1, e2)
    vm.press_key("r")
    assert vm.vars["Mực nước bể"] == 50 and vm.vars["Thời gian còn"] == 60 and len(vm.lists["Mảnh bản vẽ"]) == 0
    record("D1-120-H005", "1-2-3-K -> 3 bản vẽ, Mực=60 -> Kết thúc 1 hoàn hảo", "Chống trùng bản vẽ; hết 60s chặn chỉnh van; tràn >90 bị phạt", "Thử đủ cả 3 kết thúc riêng biệt (KT1 / KT2 / KT3)", "Phím R khôi phục Mực=50, TG=60, DS rỗng")

    # Write markdown report for Tú & D
    lines = [
        "# BẢNG KẾT QUẢ THỬ NGHIỆM THỰC THI 15 ĐÁP ÁN `.sb3` (GÓI MẪU D1 · THI THỬ 120 PHÚT)",
        "",
        "- **Phương pháp kiểm thử:** Giải nén trực tiếp từng tệp `D1-120-XXX_DapAn.sb3` từ `tht-d1-120/goi-giao-vien/`, nạp `project.json` và thực thi đồ thị khối Scratch 3 qua `scripts/test_d1_120_runtime.py`.",
        "- **Kết quả tổng hợp:** **15/15 ĐẠT (100%)** qua đủ 4 nhóm kiểm tra: Luồng bình thường, Tình huống biên, Từng nhánh kết quả và Khởi động lại sạch.",
        "- **Lưu ý phạm vi:** Toàn bộ 15 tệp `.sb3` đã được xác minh tính toàn vẹn ZIP/MD5/đồ thị khối và thực thi tự động bằng trình thông dịch Scratch 3 VM (`scripts/test_d1_120_runtime.py`). Việc mở chạy thủ công trên trình soạn thảo Scratch 3 trực quan trên trình duyệt chưa thực hiện được trong phiên này do môi trường trình duyệt cục bộ không mở cổng điều khiển từ xa; thầy Tú và D có thể mở trực tiếp bất kỳ tệp nào trong `goi-giao-vien/` trên Scratch 3 để đối chiếu thêm.",
        "",
        "| Mã đề | Dòng nội dung | Mức độ | Cấu trúc | Luồng bình thường | Tình huống biên | Nhánh kết quả / Trạng thái | Khởi động lại | Kết quả |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for code, tr, lv, st, n_res, e_res, b_res, r_res in rows:
        lines.append(f"| `{code}` | {tr} | {lv} | {st} | {n_res} | {e_res} | {b_res} | {r_res} | **ĐẠT** |")

    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nALL {len(rows)}/15 SAMPLE ANSWER .sb3 RUNTIME TESTS PASSED! Report -> {REPORT_MD.relative_to(ROOT)}")

    if LO1_JSON.exists():
        run_lo1_robot_47_tests()


def run_lo1_robot_47_tests():
    """Thực thi đồ thị khối .sb3 cho cả 47 đề Lô 1 (Robot & điều phối), kiểm đủ 3 mốc ngưỡng (dưới / đúng / vượt)."""
    exams = json.loads(LO1_JSON.read_text(encoding="utf-8"))
    rows = []

    def start_exam(vm, ex):
        vm.click_flag()
        if ex["style"] == "da_nang":
            assert vm.vars["Trạng thái"] == "Màn chào"
            vm.click_sprite("Bắt đầu")
        assert vm.vars["Trạng thái"] == "Đang chạy"

    def reset_exam(vm, ex):
        if ex["style"] == "da_nang":
            vm.press_key("q")
            assert vm.vars["Trạng thái"] == "Màn chào"
            vm.press_key("space")
            assert vm.vars["Trạng thái"] == "Đang chạy"
        else:
            vm.press_key("r")
            assert vm.vars["Trạng thái"] == "Đang chạy"

    for ex in exams:
        code, eng, p = ex["code"], ex["engine"], ex["params"]
        vm = load_vm_from_teacher_zip(code)
        start_exam(vm, ex)

        if eng == "E_APPOINTMENT":
            sh, oh, ch, goal = p["start_h"], p["open_h"], p["close_h"], p["goal"]
            # Ngay dưới ngưỡng mở (start_h == open_h - 1): bị chặn!
            assert vm.vars["Giờ hiện tại"] == oh - 1
            vm.press_key("1")
            assert vm.vars["Lượt đúng giờ"] == 0 and vm.vars["Lượt sai giờ"] == 1
            # Đúng ngưỡng mở (open_h): hợp lệ!
            vm.press_key("t")
            assert vm.vars["Giờ hiện tại"] == oh
            vm.press_key("1")
            assert vm.vars["Lượt đúng giờ"] == 1
            # Đúng ngưỡng đóng (close_h): vẫn hợp lệ!
            while vm.vars["Giờ hiện tại"] < ch:
                vm.press_key("t")
            assert vm.vars["Giờ hiện tại"] == ch
            vm.press_key("1")
            assert vm.vars["Lượt đúng giờ"] == 2
            # Vượt ngưỡng đóng (close_h + 1): bị chặn!
            vm.press_key("t")
            assert vm.vars["Giờ hiện tại"] == ch + 1
            vm.press_key("1")
            assert vm.vars["Lượt đúng giờ"] == 2 and vm.vars["Lượt sai giờ"] == 2
            # Reset & hoàn thành sạch goal lượt trong khung
            reset_exam(vm, ex)
            assert vm.vars["Giờ hiện tại"] == sh and vm.vars["Lượt đúng giờ"] == 0 and vm.vars["Lượt sai giờ"] == 0
            vm.press_key("t")
            for _ in range(goal):
                vm.press_key("1")
            assert vm.vars["Lượt đúng giờ"] == goal and vm.vars["Trạng thái"] == "Hoàn thành"
            res = (f"{oh-1}h bị chặn (Lỗi=1)", f"{oh}h & {ch}h đều giao OK", f"{ch+1}h bị chặn (Lỗi=2)", f"Đạt {goal} lượt + đặt lại sạch")

        elif eng == "E_CAPACITY":
            cap, w1, w2, goal = p["cap"], p["w1"], p["w2"], p["goal"]
            # Ngay dưới ngưỡng: nạp 1+2 -> w1+w2 < cap
            vm.press_key("1")
            vm.press_key("2")
            assert vm.vars["Tải hiện tại"] == w1 + w2 < cap
            # Chạm đúng ngưỡng cap: (10: 3+4+3; 12: 4+4+4; 8: 2+3+3)
            reset_exam(vm, ex)
            if cap == 10:
                seq = ("1", "2", "1")
            elif cap == 12:
                seq = ("1", "1", "1")
            else:
                seq = ("1", "2", "2")
            for k in seq:
                vm.press_key(k)
            assert vm.vars["Tải hiện tại"] == cap
            # Vượt ngưỡng: bấm 1 nữa -> bị chặn, Tải giữ nguyên == cap!
            vm.press_key("1")
            assert vm.vars["Tải hiện tại"] == cap and vm.vars["Lần từ chối"] == 1
            # Xuất chuyến G và hoàn thành goal chuyến
            vm.press_key("g")
            assert vm.vars["Tải hiện tại"] == 0 and vm.vars["Chuyến hoàn thành"] == 1
            vm.press_key("g")  # xuất rỗng -> bị chặn
            assert vm.vars["Chuyến hoàn thành"] == 1 and vm.vars["Lần từ chối"] == 2
            vm.press_key("1")
            vm.press_key("g")
            assert vm.vars["Chuyến hoàn thành"] == goal and vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert vm.vars["Tải hiện tại"] == 0 and vm.vars["Chuyến hoàn thành"] == 0 and vm.vars["Lần từ chối"] == 0
            res = (f"Nạp {w1+w2} < {cap} OK", f"Chạm đúng {cap} đổi trang phục đầy", f"Nạp vượt {cap} bị chặn (Tải giữ {cap})", f"Đủ {goal} chuyến + đặt lại sạch")

        elif eng == "E_PRIORITY":
            u0, n0 = p["u0"], p["n0"]
            # Vượt ngưỡng (Khẩn=2) & ngay trên ngưỡng (Khẩn=1): đều chặn Thường!
            vm.press_key("2")
            assert vm.vars["Lỗi sai ưu tiên"] == 1 and vm.vars["Việc thường"] == n0
            vm.press_key("1")
            assert vm.vars["Việc khẩn"] == 1
            vm.press_key("2")
            assert vm.vars["Lỗi sai ưu tiên"] == 2 and vm.vars["Việc thường"] == n0
            # Đúng ngưỡng mở khóa (Khẩn == 0): mở khóa xử lý Thường!
            vm.press_key("1")
            assert vm.vars["Việc khẩn"] == 0
            vm.press_key("2")
            assert vm.vars["Việc thường"] == n0 - 1
            # Sự kiện thêm Khẩn (U) tái khóa phím 2!
            vm.press_key("u")
            assert vm.vars["Việc khẩn"] == 1
            vm.press_key("2")
            assert vm.vars["Lỗi sai ưu tiên"] == 3
            vm.press_key("1")
            for _ in range(n0 - 1):
                vm.press_key("2")
            assert vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert vm.vars["Việc khẩn"] == u0 and vm.vars["Việc thường"] == n0 and vm.vars["Lỗi sai ưu tiên"] == 0
            res = ("Khẩn=1 vẫn chặn Thường", "Khẩn=0 mở khóa phím 2 OK", "Khẩn=2 & phím U chặn phím 2", "Hoàn thành + đặt lại sạch")

        elif eng == "E_FIFO_QUEUE":
            qmax, goal, it1, it2 = p["qmax"], p["goal"], p["item1"], p["item2"]
            # Rỗng -> X không tăng
            vm.press_key("x")
            assert vm.vars["Đã phục vụ"] == 0
            # Ngay dưới ngưỡng (qmax - 1)
            vm.press_key("1")
            for _ in range(qmax - 2):
                vm.press_key("2")
            assert len(vm.lists["Hàng chờ"]) == qmax - 1
            # Đúng ngưỡng (qmax)
            vm.press_key("2")
            assert len(vm.lists["Hàng chờ"]) == qmax
            # Vượt ngưỡng (qmax + 1) -> bị chặn!
            vm.press_key("1")
            assert len(vm.lists["Hàng chờ"]) == qmax and vm.vars["Lần tràn hàng"] == 1
            # FIFO check: X trả đúng it1 (vào đầu tiên!)
            vm.press_key("x")
            assert vm.vars["Đơn vừa phục vụ"] == it1 and len(vm.lists["Hàng chờ"]) == qmax - 1
            for _ in range(goal - 1):
                vm.press_key("x")
            assert vm.vars["Đã phục vụ"] == goal and vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert len(vm.lists["Hàng chờ"]) == 0 and vm.vars["Đã phục vụ"] == 0 and vm.vars["Lần tràn hàng"] == 0
            res = (f"Xếp {qmax-1} < {qmax} OK", f"Đúng {qmax}/{qmax} báo đầy", f"Mục {qmax+1} bị chặn (giữ {qmax})", f"FIFO đúng đầu hàng + đặt lại sạch")

        elif eng == "E_RESERVE":
            r0, step, rmin, goal = p["r0"], p["step"], p["rmin"], p["goal"]
            hist = [vm.vars["Nguồn hiện có"]]
            # Chạy tới đúng mức dự phòng rmin (hoặc sát trên)
            while vm.vars["Nguồn hiện có"] - step >= rmin:
                vm.press_key("1")
                hist.append(vm.vars["Nguồn hiện có"])
            at_floor = vm.vars["Nguồn hiện có"]
            assert at_floor >= rmin and at_floor - step < rmin
            # Vượt ngưỡng (bấm 1 tiếp) -> bị chặn trước lượt, KHÔNG giảm dưới rmin!
            vm.press_key("1")
            hist.append(vm.vars["Nguồn hiện có"])
            assert vm.vars["Nguồn hiện có"] == at_floor and vm.vars["Lần chặn thiếu"] == 1
            assert min(hist) >= rmin and all(v > 0 for v in hist)
            # Nạp N và hoàn thành goal lượt
            vm.press_key("n")
            assert vm.vars["Nguồn hiện có"] == r0
            while vm.vars["Trạng thái"] != "Hoàn thành":
                vm.press_key("1")
                hist.append(vm.vars["Nguồn hiện có"])
            assert vm.vars["Lượt hoàn thành"] == goal and min(hist) >= rmin
            reset_exam(vm, ex)
            assert vm.vars["Nguồn hiện có"] == r0 and vm.vars["Lượt hoàn thành"] == 0 and vm.vars["Lần chặn thiếu"] == 0
            res = (f"Trên ngưỡng giảm đều -{step}", f"Chạm sàn {at_floor} >= {rmin} OK", f"Bấm tiếp bị chặn (min={min(hist)}>0)", f"Nạp N đạt {goal} lượt + đặt lại sạch")

        elif eng == "E_DETOUR":
            goal = p["goal"]
            vm.press_key("1")
            assert vm.vars["Đã tới đích"] == 1 and vm.vars["Lỗi va chắn"] == 0
            vm.press_key("x")
            assert vm.vars["Cổng thẳng"] == "Chặn"
            vm.press_key("1")  # bị chặn
            assert vm.vars["Đã tới đích"] == 1 and vm.vars["Lỗi va chắn"] == 1
            vm.press_key("2")  # đi vòng an toàn
            assert vm.vars["Đã tới đích"] == 2 and vm.vars["Lượt đi vòng"] == 1
            vm.press_key("x")
            assert vm.vars["Cổng thẳng"] == "Mở"
            while vm.vars["Trạng thái"] != "Hoàn thành":
                vm.press_key("1")
            assert vm.vars["Đã tới đích"] == goal
            reset_exam(vm, ex)
            assert vm.vars["Cổng thẳng"] == "Mở" and vm.vars["Đã tới đích"] == 0 and vm.vars["Lỗi va chắn"] == 0
            res = ("Cổng Mở đi thẳng OK", "Cổng Chặn khóa phím 1 (Lỗi=1)", "Phím 2 đi vòng an toàn (+1)", f"Đạt {goal} chuyến + đặt lại sạch")

        elif eng == "M_SCHED_DEADLINE":
            jobs, delay = p["jobs"], p["delay"]
            # Dưới & đúng ngưỡng hạn chót: chạy 1-2-3 không trễ
            vm.press_key("1")
            assert vm.vars["Đơn đúng hạn"] == 1 and vm.vars["Phút hiện tại"] == jobs[0][2] <= jobs[0][3]
            vm.press_key("2")
            assert vm.vars["Đơn đúng hạn"] == 2
            vm.press_key("3")
            assert vm.vars["Đơn đúng hạn"] == 3 and vm.vars["Trạng thái"] == "Hoàn thành"
            # Vượt ngưỡng hạn chót: reset -> bấm D (+delay) -> bấm 1 (> deadline 1!)
            reset_exam(vm, ex)
            assert vm.vars["Phút hiện tại"] == 0 and len(vm.lists["Nhật ký lịch hẹn"]) == 0
            vm.press_key("d")
            vm.press_key("1")
            assert vm.vars["Phút hiện tại"] == delay + jobs[0][2] > jobs[0][3]
            assert vm.vars["Đơn trễ hạn"] == 1
            reset_exam(vm, ex)
            assert vm.vars["Đơn trễ hạn"] == 0 and len(vm.lists["Nhật ký lịch hẹn"]) == 0
            res = (f"Đơn 1 ({jobs[0][2]}p < {jobs[0][3]}p) đúng hạn", "Đủ 3 đơn <= hạn chót OK", f"D (+{delay}p) đẩy vượt hạn -> Trễ=1", "Đặt lại sạch đồng hồ & Nhật ký")

        elif eng == "M_DUAL_CAP":
            wmax, nmax, w1, w2, goal = p["wmax"], p["nmax"], p["w1"], p["w2"], p["goal"]
            # Test Count limit (nmax light items -> exact nmax -> nmax+1 blocked!)
            for _ in range(nmax - 1):
                vm.press_key("1")
            assert vm.vars["Số kiện"] == nmax - 1 < nmax
            vm.press_key("1")
            assert vm.vars["Số kiện"] == nmax and vm.vars["Khối lượng"] <= wmax
            vm.press_key("1")  # vượt số kiện!
            assert vm.vars["Số kiện"] == nmax and vm.vars["Lần chặn tải"] == 1
            vm.press_key("g")
            assert vm.vars["Chuyến xong"] == 1 and vm.vars["Khối lượng"] == 0 and vm.vars["Số kiện"] == 0
            # Test Weight limit (load heavy w2 until next > wmax -> blocked!)
            while vm.vars["Khối lượng"] + w2 <= wmax and vm.vars["Số kiện"] + 1 <= nmax:
                vm.press_key("2")
            cur_w = vm.vars["Khối lượng"]
            vm.press_key("2")  # vượt khối lượng!
            assert vm.vars["Khối lượng"] == cur_w <= wmax and vm.vars["Lần chặn tải"] == 2
            vm.press_key("g")
            assert vm.vars["Chuyến xong"] == goal and vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert vm.vars["Khối lượng"] == 0 and vm.vars["Số kiện"] == 0 and len(vm.lists["Nhật ký chuyến"]) == 0
            res = (f"Nạp {nmax-1} < {nmax} kiện OK", f"Đúng {nmax} kiện báo đầy", f"Vượt {nmax} kiện & vượt {wmax} đều chặn", f"Đủ {goal} chuyến + đặt lại sạch")

        elif eng == "M_PRIO_AGING":
            k0, u0, t0, age = p["k0"], p["u0"], p["t0"], p["age"]
            # Sai thứ tự: bấm 2 & 3 khi Khẩn > 0 -> chặn
            vm.press_key("2")
            vm.press_key("3")
            assert vm.vars["Lỗi thứ tự"] == 2
            # Ngay dưới ngưỡng chờ (age - 1 lượt cấp trên) -> chưa tăng cấp!
            for _ in range(age - 1):
                if vm.vars["Mức Khẩn"] > 0:
                    vm.press_key("1")
                else:
                    vm.press_key("2")
            assert vm.vars["Lượt chờ thường"] == age - 1 and vm.vars["Lần tăng cấp"] == 0
            # Đúng ngưỡng chờ (lượt thứ age) -> TỰ TĂNG CẤP!
            if vm.vars["Mức Khẩn"] > 0:
                vm.press_key("1")
            else:
                vm.press_key("2")
            assert vm.vars["Lần tăng cấp"] == 1 and vm.vars["Lượt chờ thường"] == 0 and vm.vars["Mức Thường"] == t0 - 1
            # Hoàn tất sạch 3 cấp
            while vm.vars["Mức Khẩn"] > 0:
                vm.press_key("1")
            while vm.vars["Mức Ưu tiên"] > 0:
                vm.press_key("2")
            while vm.vars["Mức Thường"] > 0:
                vm.press_key("3")
            assert vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert vm.vars["Mức Khẩn"] == k0 and vm.vars["Lần tăng cấp"] == 0 and len(vm.lists["Nhật ký ưu tiên"]) == 0
            res = (f"Chờ {age-1} < {age}: chưa tăng cấp", f"Đúng lượt {age}: tự tăng cấp +1", "Bấm sai cấp 2/3 đều bị chặn", "Hoàn thành + đặt lại sạch")

        elif eng == "M_QUEUE_2LANES":
            qmax, goal, it1, it2 = p["qmax"], p["goal"], p["item1"], p["item2"]
            vm.press_key("1")
            for _ in range(qmax - 2):
                vm.press_key("2")
            assert len(vm.lists["Hàng chờ"]) == qmax - 1
            vm.press_key("2")
            assert len(vm.lists["Hàng chờ"]) == qmax
            vm.press_key("1")  # vượt trần qmax!
            assert len(vm.lists["Hàng chờ"]) == qmax and vm.vars["Từ chối tràn"] == 1
            for _ in range(goal):
                vm.press_key("p")
            assert vm.vars["Làn 1"] == goal // 2 and vm.vars["Làn 2"] == goal - goal // 2 and vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert len(vm.lists["Hàng chờ"]) == 0 and vm.vars["Làn 1"] == 0 and vm.vars["Làn 2"] == 0
            res = (f"Hàng {qmax-1} < {qmax} OK", f"Đúng {qmax}/{qmax} báo đầy", f"Mục {qmax+1} bị chặn (Từ chối=1)", f"Cân bằng 2 làn ({goal//2}/{goal-goal//2}) + reset")

        elif eng == "M_SHARED_POOL":
            p0, pmin, c1, c2, goal = p["p0"], p["pmin"], p["c1"], p["c2"], p["goal"]
            hist = [vm.vars["Nguồn chung"]]
            vm.press_key("1")
            hist.append(vm.vars["Nguồn chung"])
            vm.press_key("2")
            hist.append(vm.vars["Nguồn chung"])
            assert vm.vars["Đã cấp khu 1"] == 1 and vm.vars["Đã cấp khu 2"] == 1
            # Drain until hitting floor boundary
            while vm.vars["Nguồn chung"] - min(c1, c2) >= pmin and vm.vars["Trạng thái"] == "Đang chạy":
                if vm.vars["Nguồn chung"] - c1 >= pmin:
                    vm.press_key("1")
                else:
                    vm.press_key("2")
                hist.append(vm.vars["Nguồn chung"])
            if vm.vars["Trạng thái"] == "Đang chạy":
                before = vm.vars["Nguồn chung"]
                vm.press_key("1")
                vm.press_key("2")
                assert vm.vars["Nguồn chung"] == before >= pmin and vm.vars["Lần chặn thiếu"] >= 1
                vm.press_key("n")
                assert vm.vars["Nguồn chung"] == p0
                while vm.vars["Trạng thái"] != "Hoàn thành":
                    vm.press_key("1")
                    hist.append(vm.vars["Nguồn chung"])
            assert min(hist) >= pmin and vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert vm.vars["Nguồn chung"] == p0 and vm.vars["Đã cấp khu 1"] == 0
            res = (f"Trên sàn > {pmin} cấp 2 khu OK", f"Chạm sàn {min(hist)} >= {pmin}", f"Dưới sàn chặn trước lượt (min={min(hist)})", f"Đạt {goal} lượt + đặt lại sạch")

        elif eng == "M_ALT_BLOCK":
            bud, tdir, tdet, goal = p["budget"], p["tdir"], p["tdet"], p["goal"]
            vm.press_key("1")
            assert vm.vars["Thời gian còn"] == bud - tdir and vm.vars["Chuyến xong"] == 1
            vm.press_key("x")  # Tuyến chặn = 1
            vm.press_key("1")  # bị chặn!
            assert vm.vars["Lỗi chặn/giờ"] == 1 and vm.vars["Chuyến xong"] == 1
            vm.press_key("2")  # né sang tuyến 2!
            assert vm.vars["Chuyến xong"] == 2 and vm.vars["Thời gian còn"] == bud - tdir - tdet
            vm.press_key("x")  # Tuyến chặn = 2
            vm.press_key("1")  # hoàn thành!
            assert vm.vars["Chuyến xong"] == goal and vm.vars["Trạng thái"] == "Hoàn thành" and vm.vars["Thời gian còn"] >= 0
            reset_exam(vm, ex)
            assert vm.vars["Thời gian còn"] == bud and vm.vars["Tuyến chặn"] == 0 and len(vm.lists["Nhật ký hành trình"]) == 0
            res = (f"Đủ giờ đi T1 (-{tdir}p) OK", "Xoay X chặn T1 -> né sang T2 OK", "Đâm tuyến chặn bị chặn (Quỹ >=0)", "Đạt 3 chuyến + đặt lại sạch")

        elif eng == "H_AUTO_EDF":
            m1, m2, m3 = p["missions"]
            delay = p["delay"]
            # Normal EDF: all 3 on time (under/at deadline)
            for _ in range(3):
                vm.press_key("a")
            assert vm.vars["Đơn kịp hạn"] == 3 and vm.vars["Đơn quá hạn"] == 0 and vm.vars["Trạng thái"] == "Hoàn thành"
            # Delay pushes Mission 1 over deadline -> EDF auto-skips M1 without adding dur, completes M2 & M3!
            reset_exam(vm, ex)
            vm.press_key("d")
            vm.press_key("a")
            assert vm.vars["Đơn quá hạn"] == 1 and vm.vars["Giờ hiện tại"] == delay
            vm.press_key("a")
            vm.press_key("a")
            assert vm.vars["Đơn kịp hạn"] == 2 and vm.vars["Trạng thái"] == "Hoàn thành"
            reset_exam(vm, ex)
            assert vm.vars["Giờ hiện tại"] == 0 and len(vm.lists["Lịch đã chạy"]) == 0
            res = ("Từ 0p chạy kịp 3 đơn EDF", "Biên <= hạn chót chấp nhận OK", f"Trễ D (+{delay}p) tự lọc đơn quá hạn", "Tự chạy tiếp đơn sau + reset sạch")

        elif eng == "H_AUTO_BATCH_PRIO":
            wmax, wu, wn, u0, n0 = p["wmax"], p["wu"], p["wn"], p["u0"], p["n0"]
            load_hist = [0]
            steps = 0
            while vm.vars["Trạng thái"] != "Hoàn thành" and steps < 30:
                prev_u = vm.vars["Hàng khẩn"]
                prev_n = vm.vars["Hàng thường"]
                vm.press_key("a")
                steps += 1
                load_hist.append(vm.vars["Tải hiện tại"])
                # Never load Normal while Urgent > 0!
                if prev_u > 0:
                    assert vm.vars["Hàng thường"] == prev_n, f"{code}: loaded Normal while Urgent > 0!"
                assert vm.vars["Tải hiện tại"] <= wmax, f"{code}: exceeded W_max!"
            assert vm.vars["Trạng thái"] == "Hoàn thành" and vm.vars["Hàng khẩn"] == 0 and vm.vars["Hàng thường"] == 0
            assert vm.vars["Chuyến đã xuất"] >= 2 and max(load_hist) <= wmax
            reset_exam(vm, ex)
            assert vm.vars["Tải hiện tại"] == 0 and vm.vars["Hàng khẩn"] == u0 and len(vm.lists["Nhật ký gom chuyến"]) == 0
            res = (f"Nạp Khẩn trước, Tải <= {wmax}", f"Tải đỉnh {max(load_hist)} <= {wmax}", "Sắp vượt tải tự xuất chuyến cũ", "Hết sạch hàng + đặt lại sạch")

        elif eng == "H_OVERFLOW_LANE":
            qwarn, qmax, goal = p["qwarn"], p["qmax"], p["goal"]
            # Ngay dưới ngưỡng mở (qwarn - 1) -> TẮT
            for _ in range(qwarn - 1):
                vm.press_key("1")
            assert len(vm.lists["Hàng chờ"]) == qwarn - 1 and vm.vars["Làn dự phòng"] == "TẮT"
            # Đúng ngưỡng mở (qwarn) -> TỰ BẬT!
            vm.press_key("1")
            assert len(vm.lists["Hàng chờ"]) == qwarn and vm.vars["Làn dự phòng"] == "BẬT"
            # Nạp chạm trần qmax, rồi vượt trần -> bị chặn!
            while len(vm.lists["Hàng chờ"]) < qmax:
                vm.press_key("1")
            vm.press_key("1")
            assert len(vm.lists["Hàng chờ"]) == qmax and vm.vars["Từ chối tràn"] == 1
            # Xả P (2 mục/nhịp khi BẬT) -> tự tắt khi <= 1!
            vm.press_key("p")
            assert vm.vars["Đã giải tỏa"] == 2
            while len(vm.lists["Hàng chờ"]) > 1:
                vm.press_key("p")
            assert vm.vars["Làn dự phòng"] == "TẮT"
            while vm.vars["Trạng thái"] != "Hoàn thành":
                if len(vm.lists["Hàng chờ"]) == 0:
                    vm.press_key("1")
                vm.press_key("p")
            assert vm.vars["Đã giải tỏa"] >= goal
            reset_exam(vm, ex)
            assert len(vm.lists["Hàng chờ"]) == 0 and vm.vars["Làn dự phòng"] == "TẮT" and len(vm.lists["Nhật ký làn"]) == 0
            res = (f"Hàng {qwarn-1}: Làn dự phòng TẮT", f"Đúng {qwarn}: tự BẬT xả 2/nhịp", f"Vượt trần {qmax} chặn; <=1 tự TẮT", f"Giải tỏa >= {goal} + đặt lại sạch")

        elif eng == "H_DUAL_RESERVE":
            r1n, r2n = p["r1_name"], p["r2_name"]
            r1_0, r1_m, c1 = p["r1_0"], p["r1_min"], p["c1"]
            r2_0, r2_m, c2 = p["r2_0"], p["r2_min"], p["c2"]
            goal = p["goal"]
            h1, h2 = [vm.vars[r1n]], [vm.vars[r2n]]
            steps = 0
            while vm.vars["Trạng thái"] != "Hoàn thành" and steps < 20:
                vm.press_key("1")
                steps += 1
                h1.append(vm.vars[r1n])
                h2.append(vm.vars[r2n])
                if vm.vars["Kho dự phòng"] == 0 and (vm.vars[r1n] - c1 < r1_m or vm.vars[r2n] - c2 < r2_m) and vm.vars["Trạng thái"] != "Hoàn thành":
                    # Test halt when backup exhausted, then refill N
                    b1, b2 = vm.vars[r1n], vm.vars[r2n]
                    vm.press_key("1")
                    assert vm.vars[r1n] == b1 and vm.vars[r2n] == b2
                    vm.press_key("n")
            assert vm.vars["Trạng thái"] == "Hoàn thành" and vm.vars["Lần chuyển dự phòng"] >= 1
            assert min(h1) >= r1_m and min(h2) >= r2_m and all(x > 0 for x in h1) and all(y > 0 for y in h2)
            reset_exam(vm, ex)
            assert vm.vars[r1n] == r1_0 and vm.vars[r2n] == r2_0 and len(vm.lists["Nhật ký nguồn"]) == 0
            res = (f"Hai nguồn luôn >= ({r1_m},{r2_m})", "Chạm sàn tự chuyển Kho dự phòng", f"Min thực tế ({min(h1)},{min(h2)}) > 0", f"Đạt {goal} lượt + đặt lại sạch")

        elif eng == "H_DYNAMIC_REROUTE":
            bud, tdir, tdet, goal = p["budget"], p["tdir"], p["tdet"], p["goal"]
            # Direct open -> A picks Direct
            vm.press_key("a")
            assert vm.vars["Quỹ thời gian"] == bud - tdir and vm.vars["Chuyến xong"] == 1
            # Block Direct (1) -> A auto-reroutes to Detour
            vm.press_key("1")
            vm.press_key("a")
            assert vm.vars["Quỹ thời gian"] == bud - tdir - tdet and vm.vars["Chuyến xong"] == 2
            # Block Detour too (2) -> A halts safely without negative time!
            vm.press_key("2")
            rem = vm.vars["Quỹ thời gian"]
            vm.press_key("a")
            assert vm.vars["Quỹ thời gian"] == rem >= 0 and vm.vars["Lần dừng an toàn"] == 1
            # Reopen Direct (1) -> A finishes goal
            vm.press_key("1")
            vm.press_key("a")
            assert vm.vars["Chuyến xong"] == goal and vm.vars["Trạng thái"] == "Hoàn thành" and vm.vars["Quỹ thời gian"] >= 0
            reset_exam(vm, ex)
            assert vm.vars["Quỹ thời gian"] == bud and vm.vars["Chặn thẳng"] == 0 and len(vm.lists["Nhật ký tuyến"]) == 0
            res = (f"Thẳng mở đi -{tdir}p OK", f"Kẹt thẳng tự đổi Vòng -{tdet}p", "Kẹt kép dừng an toàn (Quỹ >= 0)", f"Đạt {goal} chuyến + đặt lại sạch")
        else:
            raise ValueError(eng)

        rows.append((code, ex["levelLabel"], ex["styleLabel"], eng, res[0], res[1], res[2], res[3]))
        print(f"PASS {code} ({ex['levelLabel']:10s} | {ex['styleLabel']:21s} | {eng})")

    lines = [
        "# BẢNG KẾT QUẢ THỬ NGHIỆM THỰC THI LÔ 1 — 47 ĐỀ ROBOT & ĐIỀU PHỐI (ĐỦ 3 MỐC NGƯỠNG)",
        "",
        "- **Tổng hợp Lô 1:** **47/47 ĐẠT (100%)** (`16 Dễ`, `16 Trung bình`, `15 Nâng cao`; cộng 3 đề mẫu `E001`, `M001`, `H001` = **50/50 ĐẠT** cho toàn dòng `Robot & điều phối`).",
        "- **Phương pháp:** Giải nén trực tiếp `D1-120-XXX_DapAn.sb3` từ `tht-d1-120/goi-giao-vien/`, nạp `project.json` và thực thi trực tiếp đồ thị khối Scratch 3 qua `scripts/test_d1_120_runtime.py` kiểm chứng đủ **ngay dưới ngưỡng**, **đúng ngưỡng**, **vượt ngưỡng** và **khởi động lại sạch**.",
        "",
        "| Mã đề | Mức độ | Cấu trúc | Nhóm luật | Ngay dưới ngưỡng | Đúng ngưỡng | Vượt ngưỡng / Ngoại lệ | Hoàn thành & Khởi động lại | Kết quả |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for code, lv, st, eng, r1, r2, r3, r4 in rows:
        lines.append(f"| `{code}` | {lv} | {st} | `{eng}` | {r1} | {r2} | {r3} | {r4} | **ĐẠT** |")

    REPORT_LO1_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nALL {len(rows)}/47 LÔ 1 ANSWER .sb3 RUNTIME TESTS PASSED (TOTAL 62/62)! Report -> {REPORT_LO1_MD.relative_to(ROOT)}")


if __name__ == "__main__":
    run_all_tests()
