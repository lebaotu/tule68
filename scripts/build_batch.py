#!/usr/bin/env python3
"""
Biên dịch module nguồn Python (scripts/batches/batch_XX_src.py) thành hai tệp nhỏ:
- tht-a1/data/meta/meta_XX.js   (nhẹ, nạp khi khởi động: đề bài, ví dụ, lời giải từng bước)
- tht-a1/data/details/detail_XX.js (nạp lười khi cần: lời giải mẫu, starterCode, bộ test có sinh test dài)
"""
import importlib.util
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import testgen

DATA_DIR = os.path.join(ROOT, "tht-a1", "data")
META_DIR = os.path.join(DATA_DIR, "meta")
DETAIL_DIR = os.path.join(DATA_DIR, "details")
INDEX_HTML = os.path.join(ROOT, "tht-a1", "index.html")


def run_sol(code, stdin_text):
    old_in, old_out = sys.stdin, sys.stdout
    buf = io.StringIO()
    sys.stdin = io.StringIO(str(stdin_text) + "\n")
    sys.stdout = buf
    ns = {"__name__": "__main__"}
    try:
        exec(compile(code, "<sol>", "exec"), ns, ns)
    finally:
        sys.stdin, sys.stdout = old_in, old_out
    lines = buf.getvalue().replace("\r\n", "\n").split("\n")
    return "\n".join(l.rstrip(" \t") for l in lines).rstrip("\n")


def update_index_html():
    os.makedirs(META_DIR, exist_ok=True)
    metas = sorted(
        f for f in os.listdir(META_DIR) if re.match(r"^meta_\d+\.js$", f)
    )
    tags = "\n".join(f'  <script src="data/meta/{b}"></script>' for b in metas)
    html = open(INDEX_HTML, encoding="utf-8").read()
    new_html = re.sub(
        r"<!-- BANK_BATCHES_START -->.*?<!-- BANK_BATCHES_END -->",
        f"<!-- BANK_BATCHES_START -->\n{tags}\n  <!-- BANK_BATCHES_END -->",
        html,
        flags=re.S,
    )
    open(INDEX_HTML, "w", encoding="utf-8").write(new_html)
    print(f"Updated tht-a1/index.html with {len(metas)} meta batch scripts.")


SENT_SPLIT_RE = re.compile(r"(?<=[.?])\s+(?=[A-ZĐÀ-Ỹ])")


def _load_endings():
    """Nạp các câu kết truyện viết lại (endings_group*.py: ENDINGS = {id: câu kết mới})."""
    endings = {}
    bdir = os.path.join(ROOT, "scripts", "batches")
    for name in sorted(os.listdir(bdir)):
        if not re.match(r"^endings_group\d+\.py$", name):
            continue
        sp = importlib.util.spec_from_file_location(name[:-3], os.path.join(bdir, name))
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        endings.update(getattr(m, "ENDINGS", {}))
    return endings


def apply_ending(story, new_last):
    sents = SENT_SPLIT_RE.split(story.strip())
    sents[-1] = new_last.strip()
    return " ".join(sents)


def _load_patch_maps():
    steps_map = {}
    sol_map = {}
    bdir = os.path.join(ROOT, "scripts", "batches")
    for name in ("steps_group1.py", "steps_group2.py", "steps_group3.py", "steps_group4.py"):
        fp = os.path.join(bdir, name)
        if not os.path.exists(fp):
            continue
        sp = importlib.util.spec_from_file_location(name[:-3], fp)
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        steps_map.update(getattr(m, "STEPS", {}))
        sol_map.update(getattr(m, "COMMENTED_SOLUTIONS", {}))
    return steps_map, sol_map


def build_batch(src_path, batch_num):
    os.makedirs(META_DIR, exist_ok=True)
    os.makedirs(DETAIL_DIR, exist_ok=True)
    patch_steps, patch_sols = _load_patch_maps()
    endings = _load_endings()
    spec = importlib.util.spec_from_file_location("batch_src", src_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    raw_items = mod.PROBLEMS

    batch_tag = f"{batch_num:02d}"
    meta_list = []
    detail_map = {}

    for item in raw_items:
        sol = item["solution"].strip()
        if "#" not in sol and item["id"] in patch_sols:
            sol = patch_sols[item["id"]].strip()
        exs = []
        for ex in item["examples"]:
            out = run_sol(sol, ex["input"])
            if "output" in ex and ex["output"] != out:
                raise ValueError(
                    f"[{item['id']}] Example output mismatch: declared {ex['output']!r} != computed {out!r}"
                )
            exs.append({
                "input": str(ex["input"]).strip(),
                "output": out,
                "explanation": ex["explanation"].strip(),
            })

        tests = []
        for idx, t in enumerate(item["tests"]):
            if isinstance(t, tuple):
                raw_in, st = t[0], int(t[1])
            elif isinstance(t, dict):
                raw_in, st = t["input"], int(t.get("subtest", 1 if idx < 4 else 2))
            else:
                raw_in, st = t, (1 if idx < 4 else 2)
            # Hỗ trợ cả chuỗi lẫn dict bộ sinh xác định trong file nguồn
            mat_in = testgen.decode_input(raw_in).strip() if isinstance(raw_in, dict) else str(raw_in).strip()
            t_out = run_sol(sol, mat_in)
            stored_in = raw_in if isinstance(raw_in, dict) else testgen.encode_input(mat_in)
            tests.append({"input": stored_in, "output": t_out, "subtest": st})

        steps = item.get("steps") or patch_steps.get(item["id"]) or []
        if isinstance(steps, str):
            steps = [s.strip() for s in steps.splitlines() if s.strip()]

        meta_list.append({
            "id": item["id"],
            "language": "python",
            "batch": batch_tag,
            "title": item["title"].strip(),
            "filename": item["filename"].strip().upper(),
            "difficulty": item["difficulty"],
            "category": item["category"],
            "outputType": item["outputType"],
            "largeLimit": bool(item.get("largeLimit", False)),
            "story": (apply_ending(item["story"], endings[item["id"]]) if item["id"] in endings else item["story"].strip()),
            "requirement": item["requirement"].strip(),
            "inputDesc": item["inputDesc"].strip(),
            "outputDesc": item["outputDesc"].strip(),
            "constraints": item["constraints"].strip(),
            "subtests": [item["subtests"][0].strip(), item["subtests"][1].strip()],
            "examples": exs,
            "steps": steps,
            "testCount": len(tests),
        })

        detail_map[item["id"]] = {
            "solution": sol,
            "starterCode": item["starterCode"].strip(),
            "testGeneratorNote": item.get("testGeneratorNote", "Gồm 4 test Subtest 1 và 6 test Subtest 2 có test biên.").strip(),
            "tests": tests,
        }

    meta_path = os.path.join(META_DIR, f"meta_{batch_tag}.js")
    with open(meta_path, "w", encoding="utf-8") as f:
        f.write(f"// Ngân hàng THT Bảng A1 - Metadata Đợt {batch_num} ({len(meta_list)} bài)\n")
        f.write("window.THT_BANK_META_BATCHES = window.THT_BANK_META_BATCHES || [];\n")
        f.write("window.THT_BANK_META_BATCHES.push(")
        json.dump(meta_list, f, ensure_ascii=False, separators=(",", ":"))
        f.write(");\n")

    detail_path = os.path.join(DETAIL_DIR, f"detail_{batch_tag}.js")
    with open(detail_path, "w", encoding="utf-8") as f:
        f.write(f"// Ngân hàng THT Bảng A1 - Chi tiết & Bộ test Đợt {batch_num} ({len(detail_map)} bài)\n")
        f.write("window.THT_BANK_DETAIL_CHUNKS = window.THT_BANK_DETAIL_CHUNKS || {};\n")
        f.write(f'window.THT_BANK_DETAIL_CHUNKS["{batch_tag}"] = ')
        json.dump(detail_map, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    print(
        f"Built batch {batch_tag}: {len(meta_list)} problems | "
        f"meta={os.path.getsize(meta_path)/1024:.1f}KB, "
        f"detail={os.path.getsize(detail_path)/1024:.1f}KB"
    )
    update_index_html()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 scripts/build_batch.py <src_py> <batch_num>")
        sys.exit(1)
    build_batch(sys.argv[1], int(sys.argv[2]))
