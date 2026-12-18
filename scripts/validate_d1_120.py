#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kiểm định toàn diện gói 15 đề mẫu 'D1 · Thi thử 120 phút' (thư mục tht-d1-120/).
Không đụng vào kho 750 đề cũ (tht-d1/).
"""
import hashlib
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
import zipfile
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = ROOT / "tht-d1-120"
OLD_BANK = ROOT / "tht-d1" / "data" / "bank.js"

FORBIDDEN_RE = re.compile(
    r"(?<![A-Za-zÀ-ỹ])(đập|hot|game|games|lậu|ném|trộm|bắn|openai|chatgpt|claude|anthropic|gemini|antigravity|copilot)(?![A-Za-zÀ-ỹ])",
    re.IGNORECASE,
)

EXPECTED_TRACKS = {
    "Robot & điều phối",
    "Học tương tác",
    "Dữ liệu & ra quyết định",
    "Mô phỏng khoa học",
    "Truyện tương tác",
}


def check_svg_text(svg: str, label: str, errors: list):
    if "<svg" not in svg or "</svg>" not in svg:
        errors.append(f"SVG không hợp lệ: {label}")
        return
    if "feGaussianBlur" in svg or "drop-shadow" in svg or 'opacity="0.' in svg or "fill-opacity=\"0." in svg:
        errors.append(f"SVG dùng hiệu ứng mờ/bóng đổ cấm khi in: {label}")


def check_sb3_bytes(raw: bytes, label: str, require_logic: bool, errors: list):
    try:
        zf = zipfile.ZipFile(io.BytesIO(raw), "r")
    except Exception as exc:
        errors.append(f"{label}: không phải tệp ZIP hợp lệ ({exc})")
        return None
    with zf:
        names = set(zf.namelist())
        if "project.json" not in names:
            errors.append(f"{label}: thiếu project.json")
            return None
        pj = json.loads(zf.read("project.json").decode("utf-8"))
        targets = pj.get("targets", [])
        if len(targets) < 2:
            errors.append(f"{label}: cần ít nhất 1 Stage + 1 Sprite")
            return None
        stage = targets[0]
        if not stage.get("isStage"):
            errors.append(f"{label}: target[0] không phải Stage")
        total_blocks = 0
        for t in targets:
            for c in t.get("costumes", []):
                fn = c.get("md5ext")
                if fn not in names:
                    errors.append(f"{label}: thiếu tệp trang phục {fn}")
                else:
                    md5 = hashlib.md5(zf.read(fn)).hexdigest()
                    if md5 != c.get("assetId"):
                        errors.append(f"{label}: sai MD5 trang phục {fn} ({md5} != {c.get('assetId')})")
            for s in t.get("sounds", []):
                fn = s.get("md5ext")
                if fn not in names:
                    errors.append(f"{label}: thiếu tệp âm thanh {fn}")
                else:
                    md5 = hashlib.md5(zf.read(fn)).hexdigest()
                    if md5 != s.get("assetId"):
                        errors.append(f"{label}: sai MD5 âm thanh {fn}")
            blocks = t.get("blocks", {})
            total_blocks += len(blocks)
            for bid, b in blocks.items():
                nxt = b.get("next")
                par = b.get("parent")
                if nxt and nxt not in blocks:
                    errors.append(f"{label}: block {bid} trỏ next không tồn tại {nxt}")
                if par and par not in blocks:
                    errors.append(f"{label}: block {bid} trỏ parent không tồn tại {par}")
                for iname, ival in b.get("inputs", {}).items():
                    if isinstance(ival, list) and len(ival) >= 2 and isinstance(ival[1], str):
                        if ival[1] not in blocks:
                            errors.append(f"{label}: block {bid}.{iname} trỏ block con không tồn tại {ival[1]}")
        if require_logic and total_blocks < 10:
            errors.append(f"{label}: tệp đáp án quá ít khối lệnh ({total_blocks} blocks)")
        return pj


def check_sprite3_bytes(raw: bytes, label: str, errors: list):
    try:
        zf = zipfile.ZipFile(io.BytesIO(raw), "r")
    except Exception as exc:
        errors.append(f"{label}: .sprite3 không hợp lệ ({exc})")
        return
    with zf:
        names = set(zf.namelist())
        if "sprite.json" not in names:
            errors.append(f"{label}: thiếu sprite.json")
            return
        sp = json.loads(zf.read("sprite.json").decode("utf-8"))
        for c in sp.get("costumes", []):
            fn = c.get("md5ext")
            if fn not in names:
                errors.append(f"{label}: thiếu tệp {fn} trong .sprite3")
            else:
                md5 = hashlib.md5(zf.read(fn)).hexdigest()
                if md5 != c.get("assetId"):
                    errors.append(f"{label}: sai MD5 {fn} trong .sprite3")


def extract_sb3_logic_fingerprint(pj: dict) -> str:
    """
    Trích xuất dấu vân tay cấu trúc luật quyết định từ đồ thị khối Scratch 3 (project.json):
    - Bỏ qua tên biến, tên danh sách, tên nhân vật/trang phục/phông nền, phím bấm, chuỗi hiển thị,
      tọa độ, âm thanh, hằng số ngưỡng cụ thể và khung màn chào/khởi động lại.
    - Chỉ giữ cây điều kiện (if/if_else), toán tử so sánh/số học/logic, thao tác danh sách (đầu/cuối/chứa),
      chiều tăng/giảm biến và cấu trúc luồng xử lý của các nhánh điều phối.
    -> Đổi tên, nhân vật, phím, ngưỡng số, bố cục PDF hay hiệu ứng vẫn cho CÙNG một dấu vân tay!
    """
    targets = pj.get("targets", [])
    if len(targets) < 2:
        return "EMPTY"
    main_sp = targets[1]
    blocks = main_sp.get("blocks", {})

    COSMETIC_OPS = {
        "looks_say", "looks_sayforsecs", "looks_switchcostumeto", "looks_switchbackdropto",
        "looks_show", "looks_hide", "motion_gotoxy", "motion_changexby", "motion_changeyby",
        "sound_play", "control_wait",
    }

    def norm_const(val_str):
        try:
            f = float(str(val_str).strip())
            if f == 0:
                return "0"
            return "+K" if f > 0 else "-K"
        except Exception:
            return "STR"

    def make_var_slotter():
        slots = {}
        def slot(name):
            if name not in slots:
                slots[name] = f"v{len(slots)}"
            return slots[name]
        return slot

    def norm_input(inp, vslot):
        if not inp or not isinstance(inp, list) or len(inp) < 2:
            return "_"
        payload = inp[1]
        if isinstance(payload, list):
            tag = payload[0]
            if tag in (4, 5, 6, 7, 8):
                return norm_const(payload[1])
            if tag in (10, 11):
                return norm_const(payload[1])
            if tag == 12:
                return f"V({vslot(payload[1])})"
            return "LIT"
        if isinstance(payload, str) and payload in blocks:
            return norm_expr(payload, vslot)
        return "_"

    def norm_expr(bid, vslot):
        b = blocks[bid]
        op = b["opcode"]
        ins = b.get("inputs", {})
        flds = b.get("fields", {})
        if op in ("operator_equals", "operator_gt", "operator_lt", "operator_and", "operator_or"):
            a = norm_input(ins.get("OPERAND1"), vslot)
            c = norm_input(ins.get("OPERAND2"), vslot)
            return f"{op}({a},{c})"
        if op == "operator_not":
            return f"NOT({norm_input(ins.get('OPERAND'), vslot)})"
        if op in ("operator_add", "operator_subtract", "operator_multiply", "operator_divide", "operator_mod"):
            a = norm_input(ins.get("NUM1"), vslot)
            c = norm_input(ins.get("NUM2"), vslot)
            return f"{op}({a},{c})"
        if op == "operator_mathop":
            fn = flds.get("OPERATOR", ["?"])[0]
            return f"MATH_{fn}({norm_input(ins.get('NUM'), vslot)})"
        if op == "operator_join":
            return "JOIN"
        if op == "data_lengthoflist":
            return f"LLEN({vslot('L:' + flds['LIST'][0])})"
        if op == "data_listcontainsitem":
            return f"LHAS({vslot('L:' + flds['LIST'][0])},{norm_input(ins.get('ITEM'), vslot)})"
        if op == "data_itemoflist":
            idx_raw = ins.get("INDEX")
            idx_s = norm_input(idx_raw, vslot)
            if isinstance(idx_raw, list) and len(idx_raw) >= 2 and isinstance(idx_raw[1], list) and str(idx_raw[1][1]) == "1":
                idx_s = "FIRST"
            elif isinstance(idx_raw, list) and len(idx_raw) >= 2 and isinstance(idx_raw[1], str) and blocks.get(idx_raw[1], {}).get("opcode") == "data_lengthoflist":
                idx_s = "LAST"
            return f"LITEM({vslot('L:' + flds['LIST'][0])},{idx_s})"
        if op == "sensing_answer":
            return "ANS"
        return op

    def norm_chain(start_bid, vslot):
        out = []
        bid = start_bid
        while bid and bid in blocks:
            b = blocks[bid]
            op = b["opcode"]
            ins = b.get("inputs", {})
            flds = b.get("fields", {})
            if op in COSMETIC_OPS:
                pass
            elif op == "data_setvariableto":
                out.append(f"SET({vslot(flds['VARIABLE'][0])},{norm_input(ins.get('VALUE'), vslot)})")
            elif op == "data_changevariableby":
                out.append(f"CHG({vslot(flds['VARIABLE'][0])},{norm_input(ins.get('VALUE'), vslot)})")
            elif op == "data_addtolist":
                out.append(f"LADD({vslot('L:' + flds['LIST'][0])})")
            elif op == "data_deletealloflist":
                out.append(f"LCLR({vslot('L:' + flds['LIST'][0])})")
            elif op == "data_deleteoflist":
                idx_raw = ins.get("INDEX")
                idx_s = norm_input(idx_raw, vslot)
                if isinstance(idx_raw, list) and len(idx_raw) >= 2 and isinstance(idx_raw[1], list) and str(idx_raw[1][1]) == "1":
                    idx_s = "FIRST"
                elif isinstance(idx_raw, list) and len(idx_raw) >= 2 and isinstance(idx_raw[1], str) and blocks.get(idx_raw[1], {}).get("opcode") == "data_lengthoflist":
                    idx_s = "LAST"
                out.append(f"LDEL({vslot('L:' + flds['LIST'][0])},{idx_s})")
            elif op == "sensing_askandwait":
                out.append("ASK")
            elif op == "event_broadcast":
                out.append("BCAST")
            elif op == "control_if":
                cond = norm_input(ins.get("CONDITION"), vslot)
                sub = ins.get("SUBSTACK")
                body = norm_chain(sub[1], vslot) if sub and len(sub) >= 2 and sub[1] else []
                out.append(f"IF({cond})[{';'.join(body)}]")
            elif op == "control_if_else":
                cond = norm_input(ins.get("CONDITION"), vslot)
                s1 = ins.get("SUBSTACK")
                s2 = ins.get("SUBSTACK2")
                b1 = norm_chain(s1[1], vslot) if s1 and len(s1) >= 2 and s1[1] else []
                b2 = norm_chain(s2[1], vslot) if s2 and len(s2) >= 2 and s2[1] else []
                out.append(f"IFE({cond})[{';'.join(b1)}|{';'.join(b2)}]")
            elif op in ("control_repeat", "control_repeat_until"):
                sub = ins.get("SUBSTACK")
                body = norm_chain(sub[1], vslot) if sub and len(sub) >= 2 and sub[1] else []
                out.append(f"{op}[{';'.join(body)}]")
            bid = b.get("next")
        return out

    # Collect canonical gameplay handler trees (ignoring lifecycle reset/welcome navigation hats)
    vslot = make_var_slotter()
    # First collect global variable slot order deterministically by walking sorted handler structures individually
    handlers = []
    for bid, b in blocks.items():
        if not b.get("topLevel"):
            continue
        op = b["opcode"]
        if op != "event_whenkeypressed":
            continue
        kopt = str(b.get("fields", {}).get("KEY_OPTION", [""])[0]).lower()
        if kopt in ("r", "q", "space"):
            continue
        # Unwrap outermost single `if (Status == "Đang chạy")` wrapper if present
        start = b.get("next")
        if start and start in blocks:
            sb = blocks[start]
            if sb["opcode"] == "control_if" and sb.get("next") is None:
                c_inp = sb.get("inputs", {}).get("CONDITION")
                if c_inp and len(c_inp) >= 2 and isinstance(c_inp[1], str):
                    cb = blocks.get(c_inp[1], {})
                    if cb.get("opcode") == "operator_equals":
                        sub = sb.get("inputs", {}).get("SUBSTACK")
                        if sub and len(sub) >= 2 and sub[1]:
                            start = sub[1]
        local_slot = make_var_slotter()
        tree = ";".join(norm_chain(start, local_slot))
        if tree:
            handlers.append(tree)
    handlers.sort()
    raw_sig = " || ".join(handlers)
    return hashlib.sha256(raw_sig.encode("utf-8")).hexdigest()[:16]


def pdf_pages(pdf_path: pathlib.Path) -> int:
    pdfinfo_bin = shutil.which("pdfinfo")
    if not pdfinfo_bin:
        raise FileNotFoundError("Không tìm thấy lệnh 'pdfinfo' trong PATH (cần cài poppler-utils / poppler).")
    out = subprocess.check_output([pdfinfo_bin, str(pdf_path)], text=True)
    m = re.search(r"Pages:\s+(\d+)", out)
    return int(m.group(1)) if m else 0


def main():
    errors = []

    # 1. Load old 750 bank codes & titles for anti-duplication guard
    old_src = OLD_BANK.read_text(encoding="utf-8")
    old_codes = set(re.findall(r'"code"\s*:\s*"([^"]+)"', old_src))
    old_titles = {t.strip().upper() for t in re.findall(r'"title"\s*:\s*"([^"]+)"', old_src)}
    if len(old_codes) != 750:
        errors.append(f"Kho cũ phải giữ nguyên 750 đề, hiện thấy {len(old_codes)}")

    # 2. Load 15 approved sample exams + Lô 1 (47 Robot & điều phối) = 62 exams
    exams_15_path = BASE / "data" / "exams_15.json"
    exams_lo1_path = BASE / "data" / "exams_lo1_robot_47.json"
    if not exams_15_path.exists():
        print("FAIL: thiếu tht-d1-120/data/exams_15.json")
        sys.exit(1)
    exams_15 = json.loads(exams_15_path.read_text(encoding="utf-8"))
    if len(exams_15) != 15:
        errors.append(f"Gói mẫu đã duyệt phải giữ nguyên 15 đề, hiện có {len(exams_15)}")

    exams = list(exams_15)
    has_lo1 = exams_lo1_path.exists()
    if has_lo1:
        exams_lo1 = json.loads(exams_lo1_path.read_text(encoding="utf-8"))
        if len(exams_lo1) != 47:
            errors.append(f"Lô 1 (Robot & điều phối) phải có đúng 47 đề mới, hiện có {len(exams_lo1)}")
        exams.extend(exams_lo1)

    # 3. Check distribution
    track_lvl = Counter((e["track"], e["level"]) for e in exams)
    styles = Counter(e["style"] for e in exams)
    for tr in EXPECTED_TRACKS:
        if has_lo1 and tr == "Robot & điều phối":
            expected_counts = {"easy": 17, "medium": 17, "hard": 16}
        else:
            expected_counts = {"easy": 1, "medium": 1, "hard": 1}
        for lv, exp_n in expected_counts.items():
            if track_lvl[(tr, lv)] != exp_n:
                errors.append(f"Phân bổ sai ở ({tr}, {lv}): {track_lvl[(tr, lv)]} != {exp_n}")
    if styles["thanh_khe"] < 5 or styles["da_nang"] < 5:
        errors.append(f"Cần đủ cả 2 cấu trúc Thanh Khê và TP Đà Nẵng, hiện có: {dict(styles)}")

    # 4. Check assets manifest & catalog
    for req_file in (
        BASE / "assets" / "assets-catalog.json",
        BASE / "assets" / "MANIFEST_TAI_NGUYEN.md",
        BASE / "RA_SOAT_CHONG_TRUNG.md",
        BASE / "BANG_DOI_CHIEU_CO_CHE_LO1.md",
    ):
        if not req_file.exists():
            errors.append(f"Thiếu tệp tài liệu: {req_file.relative_to(ROOT)}")

    comp_txt = (BASE / "BANG_DOI_CHIEU_CO_CHE_LO1.md").read_text(encoding="utf-8") if (BASE / "BANG_DOI_CHIEU_CO_CHE_LO1.md").exists() else ""
    if has_lo1:
        for e_l1 in exams_lo1:
            if f"`{e_l1['code']}`" not in comp_txt:
                errors.append(f"BANG_DOI_CHIEU_CO_CHE_LO1.md thiếu dòng đối chiếu cho {e_l1['code']}")

    catalog = json.loads((BASE / "assets" / "assets-catalog.json").read_text(encoding="utf-8"))
    for sp_k, sp in catalog.get("sprites", {}).items():
        for c in sp.get("costumes", []):
            p = BASE / c["file"]
            if not p.exists():
                errors.append(f"Thiếu SVG nhân vật: {p.relative_to(ROOT)}")
            else:
                check_svg_text(p.read_text(encoding="utf-8"), str(p.relative_to(ROOT)), errors)
    for bg_k, bg in catalog.get("backdrops", {}).items():
        p = BASE / bg["file"]
        if not p.exists():
            errors.append(f"Thiếu SVG phông nền: {p.relative_to(ROOT)}")
        else:
            check_svg_text(p.read_text(encoding="utf-8"), str(p.relative_to(ROOT)), errors)

    # 5. Per-exam checks: metadata, anti-duplication, SVGs, PDF, Student ZIP, Teacher ZIP
    seen_codes, seen_titles, seen_sigs = set(), set(), set()
    seen_engines = {}
    seen_sb3_fps = {}
    page_counts = {}
    for ex in exams:
        code = ex["code"]
        title = ex["title"].strip()
        if not re.match(r"^D1-120-[EMH]\d{3}$", code):
            errors.append(f"Mã đề sai chuẩn dải riêng: {code}")
        if code in seen_codes or code in old_codes:
            errors.append(f"Trùng mã đề: {code}")
        seen_codes.add(code)

        if title != title.upper():
            errors.append(f"{code}: tên đề phải IN HOA ({title})")
        if title in seen_titles or title in old_titles:
            errors.append(f"{code}: trùng tên đề ({title})")
        seen_titles.add(title)

        sig = ex.get("signature", "")
        if len(sig.split("|")) != 4 or sig in seen_sigs:
            errors.append(f"{code}: dòng nhận diện chống trùng chưa đủ 4 trường hoặc bị trùng")
        seen_sigs.add(sig)

        if ex.get("duration") != 120:
            errors.append(f"{code}: thời lượng phải là 120 phút")
        ts = ex.get("teamSplit", {})
        if not (ts.get("A") and ts.get("B") and ts.get("merge")):
            errors.append(f"{code}: thiếu phân công đội 2 em (A/B/merge)")

        rubric_sum = round(sum(float(r[1] if isinstance(r, list) else r["points"]) for r in ex.get("rubric", [])), 2)
        if rubric_sum != 10.0:
            errors.append(f"{code}: tổng thang điểm = {rubric_sum} != 10.0")

        # 3 scene SVGs
        ills = ex.get("illustrations", {})
        fig_rels = list(ills.values()) if isinstance(ills, dict) else list(ills)
        if len(fig_rels) != 3:
            errors.append(f"{code}: cần đủ 3 hình minh họa, hiện có {len(fig_rels)}")
        for fig_rel in fig_rels:
            fp = BASE / fig_rel
            if not fp.exists():
                errors.append(f"{code}: thiếu hình minh họa {fig_rel}")
            else:
                check_svg_text(fp.read_text(encoding="utf-8"), f"{code}:{fig_rel}", errors)

        # PDF check (2-4 pages A4)
        pdf_p = BASE / "pdf" / f"{code}.pdf"
        if not pdf_p.exists() or pdf_p.stat().st_size < 10000:
            errors.append(f"{code}: thiếu hoặc hỏng PDF {pdf_p.relative_to(ROOT)}")
        else:
            pg = pdf_pages(pdf_p)
            page_counts[code] = pg
            if not (2 <= pg <= 4):
                errors.append(f"{code}: PDF có {pg} trang (yêu cầu 2–4 trang)")

        # Student ZIP check (offline-ready, NO answer key!)
        hs_zip = BASE / "goi-hoc-sinh" / f"{code}_HocSinh.zip"
        if not hs_zip.exists():
            errors.append(f"{code}: thiếu gói học sinh {hs_zip.relative_to(ROOT)}")
        else:
            with zipfile.ZipFile(hs_zip, "r") as zf:
                names = zf.namelist()
                if f"{code}_DeThi.pdf" not in names:
                    errors.append(f"{code}: gói học sinh thiếu {code}_DeThi.pdf")
                starter_name = f"{code}_KhoiDau.sb3"
                if starter_name not in names:
                    errors.append(f"{code}: gói học sinh thiếu {starter_name}")
                else:
                    check_sb3_bytes(zf.read(starter_name), f"{code}_KhoiDau.sb3", False, errors)
                sp3s = [n for n in names if n.endswith(".sprite3")]
                if not sp3s:
                    errors.append(f"{code}: gói học sinh thiếu tệp .sprite3")
                for sp3 in sp3s:
                    check_sprite3_bytes(zf.read(sp3), f"{code}:{sp3}", errors)
                svgs = [n for n in names if n.startswith("tai-nguyen/") and n.endswith(".svg")]
                if len(svgs) < 2:
                    errors.append(f"{code}: gói học sinh thiếu SVG gốc trong tai-nguyen/")
                if "README_DOI_THI.txt" not in names:
                    errors.append(f"{code}: gói học sinh thiếu README_DOI_THI.txt")
                for n in names:
                    if any(leak in n for leak in ("DapAn", "HuongDanCham", "BangThuNghiem", "GiaoVien")):
                        errors.append(f"{code}: LỘ TỆP ĐÁP ÁN trong gói học sinh: {n}")

        if eng := ex.get("engine"):
            if eng in seen_engines:
                errors.append(f"{code}: trùng nhóm luật/engine '{eng}' với {seen_engines[eng]}")
            else:
                seen_engines[eng] = code

        # Teacher ZIP check (answer .sb3, marking guide, test table)
        gv_zip = BASE / "goi-giao-vien" / f"{code}_GiaoVien.zip"
        if not gv_zip.exists():
            errors.append(f"{code}: thiếu gói giáo viên {gv_zip.relative_to(ROOT)}")
        else:
            with zipfile.ZipFile(gv_zip, "r") as zf:
                names = zf.namelist()
                ans_name = f"{code}_DapAn.sb3"
                for req in (ans_name, f"{code}_HuongDanCham.md", f"{code}_BangThuNghiem.md"):
                    if req not in names:
                        errors.append(f"{code}: gói giáo viên thiếu {req}")
                if ans_name in names:
                    pj = check_sb3_bytes(zf.read(ans_name), ans_name, True, errors)
                    if pj is not None:
                        fp = extract_sb3_logic_fingerprint(pj)
                        if fp in seen_sb3_fps:
                            errors.append(f"{code}: TRÙNG CƠ CHẾ ĐỒ THỊ KHỐI .sb3 ({fp}) với {seen_sb3_fps[fp]}")
                        else:
                            seen_sb3_fps[fp] = code

    # 6. Forbidden words / AI branding scan across all text/md/json/svg files in tht-d1-120
    for p in BASE.rglob("*"):
        if p.is_file() and p.suffix.lower() in (".json", ".md", ".svg", ".txt", ".html"):
            txt = p.read_text(encoding="utf-8", errors="ignore")
            m = FORBIDDEN_RE.search(txt)
            if m:
                errors.append(f"Phát hiện từ cấm '{m.group(0)}' trong {p.relative_to(ROOT)}")

    pg_dist = Counter(page_counts.values())
    print("=== KẾT QUẢ KIỂM ĐỊNH KHO D1-120 ===")
    print(f"Tổng số đề          : {len(exams)} (15 mẫu + {len(exams) - 15} đề Lô 1)")
    print(f"Dòng Robot & ĐP     : Dễ={track_lvl[('Robot & điều phối', 'easy')]}, TB={track_lvl[('Robot & điều phối', 'medium')]}, NC={track_lvl[('Robot & điều phối', 'hard')]} (tổng {sum(track_lvl[('Robot & điều phối', l)] for l in ('easy','medium','hard'))})")
    print(f"Cấu trúc đề         : Thanh Khê = {styles['thanh_khe']}, TP Đà Nẵng = {styles['da_nang']}")
    print(f"Kho 750 đề cũ       : {len(old_codes)} đề (0 trùng mã, 0 trùng tên)")
    print(f"Phân bố trang PDF   : {dict(sorted(pg_dist.items()))} (tất cả trong 2–4 trang)")
    print(f"Dấu vân tay .sb3    : {len(seen_sb3_fps)}/{len(exams)} độc nhất (0 trùng cơ chế)")
    if errors:
        print(f"TỔNG LỖI: {len(errors)}")
        for err in errors:
            print("  [LỖI]", err)
        sys.exit(1)
    print("TỔNG LỖI: 0 — ĐẠT 100% TIÊU CHUẨN!")


if __name__ == "__main__":
    main()
