#!/usr/bin/env python3
"""
Biên dịch một module nguồn Python (scripts/batches/batch_XX_src.py) thành tệp JS
tht-a1/data/batch_XX.js bằng cách tự chạy lời giải mẫu trên mọi ví dụ và bộ test
để tính kết quả chuẩn xác 100%, đồng thời cập nhật danh sách script trong tht-a1/index.html.
"""
import importlib.util
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "tht-a1", "data")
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
    batches = sorted(
        f for f in os.listdir(DATA_DIR) if re.match(r"^batch_\d+\.js$", f)
    )
    tags = "\n".join(f'  <script src="data/{b}"></script>' for b in batches)
    html = open(INDEX_HTML, encoding="utf-8").read()
    new_html = re.sub(
        r"<!-- BANK_BATCHES_START -->.*?<!-- BANK_BATCHES_END -->",
        f"<!-- BANK_BATCHES_START -->\n{tags}\n  <!-- BANK_BATCHES_END -->",
        html,
        flags=re.S,
    )
    open(INDEX_HTML, "w", encoding="utf-8").write(new_html)
    print(f"Updated tht-a1/index.html with {len(batches)} batch scripts.")


def build_batch(src_path, batch_num):
    spec = importlib.util.spec_from_file_location("batch_src", src_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    raw_items = mod.PROBLEMS

    built = []
    for item in raw_items:
        sol = item["solution"].strip()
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
                t_in, st = str(t[0]).strip(), int(t[1])
            elif isinstance(t, dict):
                t_in, st = str(t["input"]).strip(), int(t.get("subtest", 1 if idx < 4 else 2))
            else:
                t_in, st = str(t).strip(), (1 if idx < 4 else 2)
            t_out = run_sol(sol, t_in)
            tests.append({"input": t_in, "output": t_out, "subtest": st})

        built.append({
            "id": item["id"],
            "language": "python",
            "title": item["title"].strip(),
            "filename": item["filename"].strip().upper(),
            "difficulty": item["difficulty"],
            "category": item["category"],
            "outputType": item["outputType"],
            "largeLimit": bool(item.get("largeLimit", False)),
            "story": item["story"].strip(),
            "requirement": item["requirement"].strip(),
            "inputDesc": item["inputDesc"].strip(),
            "outputDesc": item["outputDesc"].strip(),
            "constraints": item["constraints"].strip(),
            "subtests": [item["subtests"][0].strip(), item["subtests"][1].strip()],
            "examples": exs,
            "solution": sol,
            "starterCode": item["starterCode"].strip(),
            "testGeneratorNote": item.get("testGeneratorNote", "Gồm 4 test Subtest 1 và 6 test Subtest 2 có test biên.").strip(),
            "tests": tests,
        })

    out_path = os.path.join(DATA_DIR, f"batch_{batch_num:02d}.js")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"// Ngân hàng bài Tin học trẻ Bảng A1 - Đợt {batch_num} ({len(built)} bài)\n")
        f.write("window.THT_BANK_BATCHES = window.THT_BANK_BATCHES || [];\n")
        f.write("window.THT_BANK_BATCHES.push(")
        json.dump(built, f, ensure_ascii=False, separators=(",", ":"))
        f.write(");\n")
    print(f"Built {out_path}: {len(built)} problems.")
    update_index_html()


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 scripts/build_batch.py <src_py> <batch_num>")
        sys.exit(1)
    build_batch(sys.argv[1], int(sys.argv[2]))
