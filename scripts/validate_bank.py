#!/usr/bin/env python3
"""
Bộ kiểm tra tự động toàn diện cho ngân hàng bài Tin Học Trẻ Bảng A (Python).
Đo trực tiếp trên toàn bộ các tệp tht-a1/data/batch_*.js.
"""
import ast
import glob
import hashlib
import io
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import testgen

DATA_DIR = os.path.join(ROOT, "tht-a1", "data")
META_DIR = os.path.join(DATA_DIR, "meta")
DETAIL_DIR = os.path.join(DATA_DIR, "details")

VALID_CATS = {
    "so-hoc", "chu-so", "day-so", "chu-ky", "xau-ky-tu", "thoi-gian",
    "danh-sach", "dem-to-hop", "mo-phong", "luoi-hinh", "toi-uu", "thuc-te"
}
VALID_DIFFS = {"easy", "medium", "hard"}
VALID_OUTS = {"number", "yes_no", "string", "multi_num", "multi_line"}

ALLOWED_BUILTINS = {
    "input", "int", "str", "print", "range", "len", "min", "max", "sum",
    "abs", "list", "ord", "chr", "sorted", "reversed", "enumerate",
    "round", "float", "bool", "pow", "set", "dict", "tuple", "zip", "map"
}

FORBIDDEN_TEMPLATES = [
    "dữ liệu vào là",
    "kết quả cần in là",
    "kết quả bài toán là",
    "đầu vào là",
    "đầu ra là",
    "với dữ liệu trên ta được",
]

DRAWING_KEYWORDS = ["turtle", "scratch", "vẽ hình", "bút vẽ", "con rùa", "nhân vật di chuyển trên sân khấu"]
OLD_ADMIN_RE = re.compile(r"\b(quận|huyện)\b", re.I)


def load_all_problems():
    meta_files = sorted(glob.glob(os.path.join(META_DIR, "meta_*.js")))
    if meta_files:
        problems = []
        for mfp in meta_files:
            tag = re.search(r"meta_(\d+)\.js$", mfp).group(1)
            dfp = os.path.join(DETAIL_DIR, f"detail_{tag}.js")
            raw_m = open(mfp, encoding="utf-8").read()
            mm = re.search(r"THT_BANK_META_BATCHES\.push\((\[.*\])\)\s*;?\s*$", raw_m, re.S)
            if not mm:
                raise ValueError(f"Không đọc được JSON mảng trong {mfp}")
            arr = json.loads(mm.group(1))
            raw_d = open(dfp, encoding="utf-8").read()
            md = re.search(r'THT_BANK_DETAIL_CHUNKS\["\d+"\]\s*=\s*(\{.*\})\s*;?\s*$', raw_d, re.S)
            if not md:
                raise ValueError(f"Không đọc được JSON chi tiết trong {dfp}")
            dmap = json.loads(md.group(1))
            for p in arr:
                det = dmap.get(p["id"], {})
                merged = dict(p)
                merged["solution"] = det.get("solution", "")
                merged["starterCode"] = det.get("starterCode", "")
                merged["testGeneratorNote"] = det.get("testGeneratorNote", "")
                raw_tests = det.get("tests", [])
                merged["tests"] = [
                    {
                        "input": testgen.decode_input(t["input"]),
                        "output": t["output"],
                        "subtest": t.get("subtest", 1 if idx < 4 else 2),
                    }
                    for idx, t in enumerate(raw_tests)
                ]
                merged["_file"] = os.path.basename(mfp)
                problems.append(merged)
        return meta_files, problems

    files = sorted(glob.glob(os.path.join(DATA_DIR, "batch_*.js")))
    problems = []
    for fp in files:
        raw = open(fp, encoding="utf-8").read()
        m = re.search(r"THT_BANK_BATCHES\.push\((\[.*\])\)\s*;?\s*$", raw, re.S)
        if not m:
            raise ValueError(f"Không đọc được JSON mảng trong {fp}")
        arr = json.loads(m.group(1))
        for p in arr:
            p["_file"] = os.path.basename(fp)
            problems.append(p)
    return files, problems


def check_forbidden_python(code):
    """Kiểm tra AST: cấm def, import, lambda, class, comprehension."""
    issues = []
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return [f"SyntaxError: {e}"]
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            issues.append("def")
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            issues.append("import")
        elif isinstance(node, ast.Lambda):
            issues.append("lambda")
        elif isinstance(node, ast.ClassDef):
            issues.append("class")
        elif isinstance(node, (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)):
            issues.append("comprehension")
    return sorted(set(issues))


class AlgoNormalizer(ast.NodeTransformer):
    """Chuẩn hóa tên biến, hằng số và phép so sánh đối ngược để dò trùng thuật toán."""

    def visit_Name(self, node):
        if node.id in ALLOWED_BUILTINS:
            return node
        return ast.copy_location(ast.Name(id="V", ctx=node.ctx), node)

    def visit_Constant(self, node):
        if isinstance(node.value, bool):
            return ast.copy_location(ast.Constant(value=True), node)
        if isinstance(node.value, (int, float)):
            # Giữ phân biệt 0 và 1 với hằng số lớn hơn một chút? Đề yêu cầu chuẩn hóa hằng số
            return ast.copy_location(ast.Constant(value=9), node)
        if isinstance(node.value, str):
            return ast.copy_location(ast.Constant(value="S"), node)
        return node

    def visit_Compare(self, node):
        self.generic_visit(node)
        new_ops = []
        for op in node.ops:
            if isinstance(op, (ast.Lt, ast.Gt)):
                new_ops.append(ast.Lt())
            elif isinstance(op, (ast.LtE, ast.GtE)):
                new_ops.append(ast.LtE())
            elif isinstance(op, (ast.Eq, ast.NotEq)):
                new_ops.append(ast.Eq())
            else:
                new_ops.append(op)
        node.ops = new_ops
        return node


def algo_signature(code):
    tree = ast.parse(code)
    norm = AlgoNormalizer().visit(tree)
    ast.fix_missing_locations(norm)
    return ast.dump(norm, annotate_fields=False)


class _Timeout(Exception):
    pass


def _alarm_handler(signum, frame):
    raise _Timeout("TLE")


def run_python_code(code, stdin_text, timeout_sec=2):
    old_in, old_out, old_err = sys.stdin, sys.stdout, sys.stderr
    buf_out = io.StringIO()
    buf_err = io.StringIO()
    sys.stdin = io.StringIO(stdin_text + "\n")
    sys.stdout = buf_out
    sys.stderr = buf_err
    ns = {"__name__": "__main__"}
    old_handler = signal.signal(signal.SIGALRM, _alarm_handler)
    signal.alarm(timeout_sec)
    try:
        exec(compile(code, "<solution>", "exec"), ns, ns)
        signal.alarm(0)
        return "OK", buf_out.getvalue(), buf_err.getvalue()
    except _Timeout:
        return "TLE", "", "Quá thời gian"
    except SystemExit:
        signal.alarm(0)
        return "OK", buf_out.getvalue(), buf_err.getvalue()
    except Exception as e:
        signal.alarm(0)
        return "RE", buf_out.getvalue(), f"{type(e).__name__}: {e}"
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)
        sys.stdin, sys.stdout, sys.stderr = old_in, old_out, old_err


def norm_out(s):
    lines = str(s).replace("\r\n", "\n").replace("\r", "\n").split("\n")
    return "\n".join(l.rstrip(" \t") for l in lines).rstrip("\n")


def split_sentences(text):
    t = re.sub(r"\s+", " ", text.strip())
    if not t:
        return []
    # Split on . ? ! followed by space and non-digit (avoid splitting numbers like 2.5)
    parts = re.split(r"(?<=[.!?])\s+(?=[^\d])", t)
    return [p.strip() for p in parts if p.strip()]


def starts_with_lowercase(sentence):
    s = sentence.lstrip("\"'“‘( ")
    if not s:
        return False
    ch = s[0]
    return ch.isalpha() and ch.islower()


def _parse_bound_num(s):
    s = s.strip().replace(" ", "").replace(",", "").replace(".", "")
    m = re.match(r"^10\^(\d+)$", s)
    if m:
        return 10 ** int(m.group(1))
    m = re.match(r"^(\d+)\s*[x×\*]\s*10\^(\d+)$", s)
    if m:
        return int(m.group(1)) * (10 ** int(m.group(2)))
    if s.isdigit():
        return int(s)
    return None


def parse_upper_bounds(text):
    """Trích các cận trên số học ghi trong ràng buộc/subtest (vd 10^6, 1 000, ...)."""
    t = text.replace("≤", "<=").replace("≥", ">=")
    bounds = {}
    for m in re.finditer(
        r"(?:[0-9\^\s]+<=?\s*)?([A-Za-z_][A-Za-z0-9_,\s\{\}\|]*?)\s*<=\s*([0-9]+(?:\s*[x×\*]\s*10\^\d+|\^\d+|\s+[0-9]{3})*)",
        t,
    ):
        hi = _parse_bound_num(m.group(2))
        if hi is None:
            continue
        for v in m.group(1).split(","):
            v = v.strip().lower()
            if v and len(v) <= 14:
                bounds[v] = hi
    # Bắt cụm tiếng Việt kiểu "không vượt quá 10^9", "từ 0 đến 10^9", "không quá 1000"
    extra_vals = []
    for m in re.finditer(
        r"(?:không vượt quá|không quá|tối đa|đến)\s+([0-9]+(?:\s*[x×\*]\s*10\^\d+|\^\d+|\s+[0-9]{3})*)",
        t,
        re.I,
    ):
        hi = _parse_bound_num(m.group(1))
        if hi is not None:
            extra_vals.append(hi)
    return bounds, extra_vals


def check_test_bounds(p, tests):
    """Kiểm tra mọi test nằm trong ràng buộc chung và mọi test ST1 nằm trong giới hạn ST1."""
    errs = []
    pid = p.get("id", "?")
    c_str = p.get("constraints", "")
    st1_str = p.get("subtests", ["", ""])[0]
    c_low = c_str.lower()

    # Bỏ qua kiểm tra trị số thuần cho bài đầu vào là xâu chữ số lớn / nhị phân / văn bản
    is_digit_string = (
        ("chữ số" in c_low and any(k in c_low for k in ("đến 200", "tối đa 100", "độ dài", "không quá 100", "không quá 200")))
        or "nhị phân" in c_low
        or "len(s)" in c_low
        or "|s|" in c_low
        or "độ dài xâu" in c_low
        or "độ dài s" in c_low
        or "dòng 1" in c_low and "xâu" in p.get("inputDesc", "").lower()
    )
    if is_digit_string:
        return errs

    g_bounds, g_extra = parse_upper_bounds(c_str)
    s1_bounds, s1_extra = parse_upper_bounds(st1_str)

    all_g = list(g_bounds.values()) + g_extra
    g_max = max(all_g) if all_g else None
    if re.search(r"<=\s*M\s*\*\s*N", c_str, re.I) and "m" in g_bounds and "n" in g_bounds:
        g_max = max(g_max or 0, g_bounds["m"] * g_bounds["n"])
    if re.search(r"<\s*A\s*\*\s*B", c_str, re.I) and "a" in g_bounds and "b" in g_bounds:
        g_max = max(g_max or 0, g_bounds["a"] * g_bounds["b"])
    if re.search(r"<=\s*9\s*\*\s*M", c_str, re.I) and "m" in g_bounds:
        g_max = max(g_max or 0, 9 * g_bounds["m"])
    if re.search(r"<=\s*3\s*\*\s*N", c_str, re.I) and "n" in g_bounds:
        g_max = max(g_max or 0, 3 * g_bounds["n"])
    if re.search(r"<=\s*2\s*\*\s*N", c_str, re.I) and "n" in g_bounds:
        g_max = max(g_max or 0, 2 * g_bounds["n"])
    if re.search(r"<\s*P1\s*\+\s*P2\s*\+\s*P3", c_str, re.I) and "p1" in g_bounds:
        g_max = max(g_max or 0, 3 * g_bounds["p1"])
    if "tổng các" in c_low:
        # Bài có M <= tổng mảng w_i
        if "n" in g_bounds and all_g:
            g_max = max(g_max or 0, g_bounds["n"] * max(all_g))
    if "ngày hợp lệ" in c_low:
        g_max = max(g_max or 0, 31)

    has_matrix_or_array_vals = bool(
        re.search(r"(a_i|a_1|a_\{|w_i|p_i|x_i|s_i|t_i|b_i|c_i|v_i|h_i|phần tử|mỗi ô|mỗi thanh|mỗi món|mã thẻ|giá trị)", c_low)
    )

    for ti, t in enumerate(tests, 1):
        inp = t["input"]
        lines = inp.splitlines()
        # Bỏ qua dòng toàn ký tự 0/1 dài (lưới đảo/nhị phân)
        is_bin_grid = ("'0'" in p.get("inputDesc", "") and "'1'" in p.get("inputDesc", "")) or ("ký tự 0" in p.get("inputDesc", "").lower())
        num_tokens = []
        for lidx, ln in enumerate(lines):
            st = ln.strip()
            if lidx > 0 and is_bin_grid and re.match(r"^[01]+$", st):
                continue
            if re.match(r"^[01]{5,}$", st) and "nhị phân" not in c_low:
                continue
            for tok in re.findall(r"\b\d+\b", st):
                num_tokens.append(int(tok))
        if not num_tokens:
            continue
        mx = max(num_tokens)
        if g_max is not None and mx > g_max:
            errs.append(f"[{pid}] Test {ti} có giá trị {mx} vượt ràng buộc chung (max={g_max}): {c_str}")
        if t.get("subtest") == 1 and s1_bounds:
            s1_all = list(s1_bounds.values()) + s1_extra
            s1_max = max(s1_all)
            if len(num_tokens) == 1:
                if num_tokens[0] > s1_max:
                    errs.append(f"[{pid}] Test {ti} (ST1) giá trị {num_tokens[0]} vượt giới hạn ST1 ({s1_max}): {st1_str}")
            elif not has_matrix_or_array_vals and set(s1_bounds.keys()) >= set(g_bounds.keys()) and g_bounds:
                if mx > s1_max:
                    errs.append(f"[{pid}] Test {ti} (ST1) giá trị {mx} vượt giới hạn ST1 ({s1_max}): {st1_str}")
            elif "n" in s1_bounds and len(lines) >= 2 and lines[0].strip().isdigit():
                n_val = int(lines[0].strip())
                if len(lines[1].split()) == n_val and n_val > s1_bounds["n"]:
                    errs.append(f"[{pid}] Test {ti} (ST1) N={n_val} vượt giới hạn ST1 (N<={s1_bounds['n']}): {st1_str}")
    return errs


def infer_large_limit(p):
    """Tự suy luận largeLimit từ ràng buộc chung (có cận trên > 10^6)."""
    g_bounds, g_extra = parse_upper_bounds(p.get("constraints", ""))
    vals = list(g_bounds.values()) + g_extra
    return (max(vals) > 10 ** 6) if vals else False


def infer_output_type(p, real_outputs):
    """Tự suy luận outputType từ toàn bộ đầu ra thực tế (ví dụ + test)."""
    outs = [norm_out(o).strip() for o in real_outputs if o is not None]
    if not outs:
        return p.get("outputType")
    if any("\n" in o for o in outs):
        return "multi_line"
    if all(o in ("YES", "NO") for o in outs):
        return "yes_no"
    if all(re.match(r"^\d+$", o) for o in outs):
        return "number"
    if all(re.match(r"^\d+(\s+\d+)*$", o) for o in outs) and any(" " in o for o in outs):
        return "multi_num"
    return "string"


def check_js_python_testgen_parity():
    """So sánh đầu vào sinh bởi tht-a1/js/testgen.js (JS thật) với scripts/testgen.py (Python)."""
    errs = []
    detail_files = sorted(glob.glob(os.path.join(DETAIL_DIR, "detail_*.js")))
    if not detail_files:
        return errs, 0

    node_bin = shutil.which("node")
    jsc_bin = "/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc"
    if node_bin:
        runtime = ("node", node_bin)
    elif os.path.exists(jsc_bin):
        runtime = ("jsc", jsc_bin)
    else:
        errs.append("[testgen JS/Python] Không tìm thấy runtime JS (node hoặc jsc) để đối chiếu testgen.js.")
        return errs, 0

    testgen_js = os.path.join(ROOT, "tht-a1", "js", "testgen.js")
    # Thu thập kỳ vọng từ Python cho mọi test có đặc tả bộ sinh (dict)
    py_expected = {}
    for dfp in detail_files:
        raw_d = open(dfp, encoding="utf-8").read()
        md = re.search(r'THT_BANK_DETAIL_CHUNKS\["(\d+)"\]\s*=\s*(\{.*\})\s*;?\s*$', raw_d, re.S)
        if not md:
            continue
        dmap = json.loads(md.group(2))
        for pid, det in dmap.items():
            for ti, t in enumerate(det.get("tests", []), 1):
                inp = t.get("input")
                if isinstance(inp, dict):
                    gen = inp.get("gen")
                    if gen == "gz":
                        py_expected[f"{pid}#{ti}"] = ("gz", inp.get("b64", ""))
                    else:
                        decoded = testgen.decode_input(inp)
                        h = hashlib.sha256(decoded.encode("utf-8")).hexdigest()
                        py_expected[f"{pid}#{ti}"] = ("gen", len(decoded), h)

    if not py_expected:
        return errs, 0

    # Chạy JS thật (node hoặc jsc) nạp trực tiếp testgen.js và tất cả detail_*.js
    js_files_json = json.dumps(detail_files)
    testgen_js_json = json.dumps(testgen_js)
    harness_js = f"""
var isNode = (typeof process !== 'undefined' && process.versions && process.versions.node);
var fsMod = isNode ? require('fs') : null;
var vmMod = isNode ? require('vm') : null;
var cryptoMod = isNode ? require('crypto') : null;
globalThis.window = globalThis;

function loadFile(p) {{
  if (isNode) {{
    vmMod.runInThisContext(fsMod.readFileSync(p, 'utf8'), {{ filename: p }});
  }} else {{
    load(p);
  }}
}}

function sha256Hex(str) {{
  if (isNode) {{
    return cryptoMod.createHash('sha256').update(str, 'utf8').digest('hex');
  }}
  // UTF-8 encode + SHA-256 thuần JS cho jsc
  var bytes = [];
  for (var i = 0; i < str.length; i++) {{
    var c = str.charCodeAt(i);
    if (c < 128) bytes.push(c);
    else if (c < 2048) bytes.push(192 | (c >> 6), 128 | (c & 63));
    else if (c < 55296 || c >= 57344) bytes.push(224 | (c >> 12), 128 | ((c >> 6) & 63), 128 | (c & 63));
    else {{
      i++;
      c = 65536 + (((c & 1023) << 10) | (str.charCodeAt(i) & 1023));
      bytes.push(240 | (c >> 18), 128 | ((c >> 12) & 63), 128 | ((c >> 6) & 63), 128 | (c & 63));
    }}
  }}
  var bitLen = bytes.length * 8;
  bytes.push(0x80);
  while ((bytes.length % 64) !== 56) bytes.push(0);
  var hi = Math.floor(bitLen / 4294967296), lo = bitLen >>> 0;
  bytes.push((hi>>>24)&255,(hi>>>16)&255,(hi>>>8)&255,hi&255,(lo>>>24)&255,(lo>>>16)&255,(lo>>>8)&255,lo&255);
  var K = [
    0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
    0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
    0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
    0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
    0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
    0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
    0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
    0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
  ];
  var H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
  var W = new Int32Array(64);
  for (var off = 0; off < bytes.length; off += 64) {{
    for (var j = 0; j < 16; j++) {{
      W[j] = (bytes[off+j*4]<<24)|(bytes[off+j*4+1]<<16)|(bytes[off+j*4+2]<<8)|bytes[off+j*4+3];
    }}
    for (var j = 16; j < 64; j++) {{
      var x = W[j-15], y = W[j-2];
      var s0 = ((x>>>7)|(x<<25)) ^ ((x>>>18)|(x<<14)) ^ (x>>>3);
      var s1 = ((y>>>17)|(y<<15)) ^ ((y>>>19)|(y<<13)) ^ (y>>>10);
      W[j] = (W[j-16] + s0 + W[j-7] + s1) | 0;
    }}
    var a=H[0],b=H[1],c=H[2],d=H[3],e=H[4],f=H[5],g=H[6],h=H[7];
    for (var j = 0; j < 64; j++) {{
      var S1 = ((e>>>6)|(e<<26)) ^ ((e>>>11)|(e<<21)) ^ ((e>>>25)|(e<<7));
      var ch = (e & f) ^ (~e & g);
      var t1 = (h + S1 + ch + K[j] + W[j]) | 0;
      var S0 = ((a>>>2)|(a<<30)) ^ ((a>>>13)|(a<<19)) ^ ((a>>>22)|(a<<10));
      var maj = (a & b) ^ (a & c) ^ (b & c);
      var t2 = (S0 + maj) | 0;
      h=g; g=f; f=e; e=(d+t1)|0; d=c; c=b; b=a; a=(t1+t2)|0;
    }}
    H[0]=(H[0]+a)|0; H[1]=(H[1]+b)|0; H[2]=(H[2]+c)|0; H[3]=(H[3]+d)|0;
    H[4]=(H[4]+e)|0; H[5]=(H[5]+f)|0; H[6]=(H[6]+g)|0; H[7]=(H[7]+h)|0;
  }}
  var hex = '';
  for (var j = 0; j < 8; j++) hex += (H[j] >>> 0).toString(16).padStart(8, '0');
  return hex;
}}

function hasUnsafeNumber(v) {{
  if (typeof v === 'number') return !Number.isSafeInteger(v);
  if (Array.isArray(v)) {{
    for (var i = 0; i < v.length; i++) if (hasUnsafeNumber(v[i])) return true;
  }} else if (v && typeof v === 'object') {{
    var ks = Object.keys(v);
    for (var i = 0; i < ks.length; i++) if (hasUnsafeNumber(v[ks[i]])) return true;
  }}
  return false;
}}

loadFile({testgen_js_json});
var files = {js_files_json};
for (var fi = 0; fi < files.length; fi++) loadFile(files[fi]);

var results = {{}};
var unsafeKeys = [];
var chunks = window.THT_BANK_DETAIL_CHUNKS || {{}};
var tasks = [];
var ckeys = Object.keys(chunks);
for (var ci = 0; ci < ckeys.length; ci++) {{
  var dmap = chunks[ckeys[ci]];
  var pids = Object.keys(dmap);
  for (var pi = 0; pi < pids.length; pi++) {{
    var pid = pids[pi];
    var tests = dmap[pid].tests || [];
    for (var ti = 0; ti < tests.length; ti++) {{
      var inp = tests[ti].input;
      if (inp && typeof inp === 'object') {{
        var key = pid + '#' + (ti + 1);
        if (hasUnsafeNumber(inp)) unsafeKeys.push(key);
        if (inp.gen === 'gz') {{
          results[key] = ['gz', String(inp.b64 || '')];
        }} else {{
          (function(k, spec) {{
            tasks.push(window.THTTestGen.materializeInput(spec).then(function(txt) {{
              results[k] = ['gen', txt.length, sha256Hex(txt)];
            }}));
          }})(key, inp);
        }}
      }}
    }}
  }}
}}

Promise.all(tasks).then(function() {{
  var out = JSON.stringify({{ results: results, unsafe: unsafeKeys }});
  if (isNode) console.log(out);
  else print(out);
}}).catch(function(err) {{
  var msg = 'ERR: ' + (err && err.stack ? err.stack : String(err));
  if (isNode) {{ console.error(msg); process.exit(1); }}
  else {{ print(msg); quit(1); }}
}});
if (!isNode && typeof drainMicrotasks === 'function') drainMicrotasks();
"""
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
        tf.write(harness_js)
        tmp_js = tf.name
    try:
        proc = subprocess.run([runtime[1], tmp_js], capture_output=True, text=True, timeout=60)
        if proc.returncode != 0:
            errs.append(f"[testgen JS/Python] Lỗi chạy {runtime[0]}: {proc.stderr.strip() or proc.stdout.strip()}")
            return errs, 0
        payload = json.loads(proc.stdout.strip())
    except Exception as e:
        errs.append(f"[testgen JS/Python] Ngoại lệ khi chạy {runtime[0]}: {e}")
        return errs, 0
    finally:
        if os.path.exists(tmp_js):
            os.remove(tmp_js)

    js_results = payload.get("results", {})
    for ukey in payload.get("unsafe", []):
        errs.append(f"[{ukey}] Đặc tả testgen chứa số nguyên vượt Number.MAX_SAFE_INTEGER (cần lưu dạng chuỗi)!")

    checked = 0
    for key, py_val in py_expected.items():
        checked += 1
        js_val = js_results.get(key)
        if js_val is None:
            errs.append(f"[{key}] Thiếu kết quả đối chiếu JS testgen.js")
            continue
        if tuple(js_val) != py_val:
            errs.append(f"[{key}] Input testgen JS khác Python! JS={js_val} vs Py={py_val}")
    return errs, checked


def main():
    t_start = time.perf_counter()
    files, problems = load_all_problems()
    total = len(problems)

    errors = []
    warnings = []

    diff_counts = Counter()
    cat_counts = Counter()
    out_counts = Counter()
    hard_big_count = 0
    forbidden_sol_count = 0
    forbidden_starter_count = 0
    starter_autopass_count = 0

    word_counts = []
    story_sentences = defaultdict(list)  # normalized sentence -> [pid]
    truncated_count = 0
    lowercase_start_count = 0
    template_expl_count = 0
    drawing_count = 0

    algo_sigs = defaultdict(list)  # sig -> [pid]
    algo_norm_tokens = {}  # pid -> list of normalized AST node tags

    seen_ids = set()
    seen_titles = set()
    seen_fnames = set()

    total_tests_run = 0
    test_failures = 0
    example_failures = 0

    for p in problems:
        pid = p.get("id", "UNKNOWN")
        if pid in seen_ids:
            errors.append(f"[{pid}] Trùng mã bài (id)")
        seen_ids.add(pid)

        title = p.get("title", "").strip()
        if not title or title.lower() in seen_titles:
            errors.append(f"[{pid}] Thiếu hoặc trùng tên bài: {title}")
        seen_titles.add(title.lower())

        fname = p.get("filename", "").strip()
        if not re.match(r"^[A-Z0-9_]+\.PY$", fname) or fname in seen_fnames:
            errors.append(f"[{pid}] Tên tệp không hợp lệ hoặc bị trùng: {fname}")
        seen_fnames.add(fname)

        diff = p.get("difficulty")
        cat = p.get("category")
        otype = p.get("outputType")
        if diff not in VALID_DIFFS:
            errors.append(f"[{pid}] Mức độ không hợp lệ: {diff}")
        if cat not in VALID_CATS:
            errors.append(f"[{pid}] Dạng bài không hợp lệ: {cat}")
        if otype not in VALID_OUTS:
            errors.append(f"[{pid}] Kiểu kết quả không hợp lệ: {otype}")

        diff_counts[diff] += 1
        cat_counts[cat] += 1
        out_counts[otype] += 1
        if diff == "hard" and p.get("largeLimit"):
            hard_big_count += 1

        # Drawing check
        full_text = (title + " " + p.get("story", "") + " " + p.get("requirement", "")).lower()
        if any(kw in full_text for kw in DRAWING_KEYWORDS):
            drawing_count += 1
            errors.append(f"[{pid}] Có dấu hiệu bài vẽ hình/Scratch")

        # Outdated admin unit check (Đà Nẵng bỏ cấp quận/huyện từ 01/07/2025)
        admin_text = " ".join([
            title, p.get("story", ""), p.get("requirement", ""),
            p.get("inputDesc", ""), p.get("outputDesc", ""),
            " ".join(e.get("explanation", "") for e in p.get("examples", []))
        ])
        if OLD_ADMIN_RE.search(admin_text):
            errors.append(f"[{pid}] Còn dùng đơn vị hành chính cũ (quận/huyện): {OLD_ADMIN_RE.findall(admin_text)}")

        # Story checks
        story = p.get("story", "").strip()
        words = story.split()
        wc = len(words)
        word_counts.append(wc)
        if wc < 60 or wc > 120:
            errors.append(f"[{pid}] Số chữ câu chuyện ngoài [60, 120]: {wc} chữ")
        if not story or story[-1] not in ".?!":
            truncated_count += 1
            errors.append(f"[{pid}] Câu chuyện bị cắt cụt (không kết thúc bằng dấu câu)")
        sents = split_sentences(story)
        for s in sents:
            if starts_with_lowercase(s):
                lowercase_start_count += 1
                errors.append(f"[{pid}] Câu chuyện có câu bắt đầu chữ thường: {s[:45]}")
            norm_s = re.sub(r"\s+", " ", s.lower().strip())
            if len(norm_s) >= 20:
                story_sentences[norm_s].append(pid)

        # Examples checks
        exs = p.get("examples", [])
        if len(exs) != 2:
            errors.append(f"[{pid}] Phải có đúng 2 ví dụ, hiện có {len(exs)}")
        else:
            o0 = norm_out(exs[0].get("output", ""))
            o1 = norm_out(exs[1].get("output", ""))
            if o0 == "0" or o1 == "0":
                errors.append(f"[{pid}] Ví dụ có kết quả bằng 0")
            if o0 == o1:
                errors.append(f"[{pid}] Hai ví dụ bị trùng kết quả ({o0})")
            for ei, ex in enumerate(exs):
                expl = ex.get("explanation", "").strip()
                if not expl or expl[-1] not in ".?!":
                    truncated_count += 1
                    errors.append(f"[{pid}] Giải thích ví dụ {ei+1} bị cắt cụt")
                expl_low = expl.lower()
                if any(tpl in expl_low for tpl in FORBIDDEN_TEMPLATES):
                    template_expl_count += 1
                    errors.append(f"[{pid}] Giải thích ví dụ {ei+1} dùng khuôn cấm")
                esents = split_sentences(expl)
                if len(esents) < 2 or len(esents) > 5:
                    warnings.append(f"[{pid}] Giải thích ví dụ {ei+1} có {len(esents)} câu")
                for es in esents:
                    if starts_with_lowercase(es):
                        lowercase_start_count += 1
                        errors.append(f"[{pid}] Giải thích ví dụ {ei+1} bắt đầu chữ thường: {es[:40]}")

        # Forbidden Python syntax
        sol = p.get("solution", "")
        if "#" not in sol:
            errors.append(f"[{pid}] Lời giải mẫu chưa có chú thích tiếng Việt (# ...)")
        steps = p.get("steps", [])
        if not isinstance(steps, list) or len(steps) < 3:
            errors.append(f"[{pid}] Thiếu mục 'Lời giải từng bước' (cần ít nhất 3 bước)")
        f_sol = check_forbidden_python(sol)
        if f_sol:
            forbidden_sol_count += 1
            errors.append(f"[{pid}] Lời giải mẫu dùng cú pháp cấm: {f_sol}")
        else:
            sig = algo_signature(sol)
            algo_sigs[sig].append(pid)
            algo_norm_tokens[pid] = re.findall(r"[A-Za-z_][A-Za-z0-9_]*", sig)

        starter = p.get("starterCode", "")
        if not starter.strip():
            errors.append(f"[{pid}] Thiếu starterCode")
        else:
            f_st = check_forbidden_python(starter)
            if f_st:
                forbidden_starter_count += 1
                errors.append(f"[{pid}] Bài mẫu khởi đầu dùng cú pháp cấm: {f_st}")

        # Run solution on examples
        for ei, ex in enumerate(exs):
            st, out, err = run_python_code(sol, ex["input"])
            total_tests_run += 1
            if st != "OK" or norm_out(out) != norm_out(ex["output"]):
                example_failures += 1
                test_failures += 1
                errors.append(f"[{pid}] Ví dụ {ei+1} KHÔNG KHỚP (status={st}, expected={norm_out(ex['output'])!r}, got={norm_out(out)!r}, err={err})")

        # Run solution on all tests
        tests = p.get("tests", [])
        if len(tests) < 10:
            errors.append(f"[{pid}] Chỉ có {len(tests)} test (cần >= 10)")
        st1_n = sum(1 for t in tests if t.get("subtest") == 1)
        st2_n = sum(1 for t in tests if t.get("subtest") == 2)
        if st1_n < 4 or st2_n < 6:
            errors.append(f"[{pid}] Phân chia Subtest chưa chuẩn 40/60 (ST1={st1_n}, ST2={st2_n})")

        errors.extend(check_test_bounds(p, tests))

        starter_passed_any = False
        starter_pass_tests = []
        for ti, t in enumerate(tests):
            # Check no negative numbers in numeric inputs/outputs
            if otype in ("number", "multi_num"):
                if re.search(r"(^|\s)-\d", t["output"]):
                    errors.append(f"[{pid}] Test {ti+1} có số âm trong kết quả: {t['output']}")
            st, out, err = run_python_code(sol, t["input"])
            total_tests_run += 1
            if st != "OK" or norm_out(out) != norm_out(t["output"]):
                test_failures += 1
                errors.append(f"[{pid}] Test {ti+1} THẤT BẠI (status={st}, expected={norm_out(t['output'])!r}, got={norm_out(out)!r}, err={err})")
            # starterCode chạy trên TẤT CẢ test: mỗi bài phải 0/10
            if starter.strip():
                sst, sout, _ = run_python_code(starter, t["input"])
                if sst == "OK" and norm_out(sout) == norm_out(t["output"]):
                    starter_passed_any = True
                    starter_pass_tests.append(ti + 1)
        if starter_passed_any:
            starter_autopass_count += 1
            errors.append(f"[{pid}] starterCode tự ăn điểm ở Test {starter_pass_tests} (phải 0/{len(tests)})!")

        # Tự đối chiếu lại largeLimit và outputType từ ràng buộc và output thật
        expected_ll = infer_large_limit(p)
        if bool(p.get("largeLimit", False)) != expected_ll:
            errors.append(f"[{pid}] Cờ largeLimit={p.get('largeLimit')} lệch với ràng buộc (suy luận={expected_ll}): {p.get('constraints')}")
        real_outs = [t["output"] for t in tests] + [ex.get("output", "") for ex in exs]
        expected_ot = infer_output_type(p, real_outs)
        if otype != expected_ot:
            errors.append(f"[{pid}] Nhãn outputType={otype!r} lệch với output thật (suy luận={expected_ot!r})")

    dup_sentences = {s: pids for s, pids in story_sentences.items() if len(set(pids)) > 1}
    dup_algos = [pids for pids in algo_sigs.values() if len(pids) > 1]

    js_py_errs, js_py_checked = check_js_python_testgen_parity()
    errors.extend(js_py_errs)

    # Dò gần trùng thuật toán bằng Jaccard trên 5-gram AST đã chuẩn hóa
    near_dups = []
    pids_list = sorted(algo_norm_tokens.keys())
    grams = {}
    for pid in pids_list:
        toks = algo_norm_tokens[pid]
        if len(toks) >= 5:
            grams[pid] = set(tuple(toks[i:i+5]) for i in range(len(toks) - 4))
        else:
            grams[pid] = set(toks)
    exact_pairs = set()
    for grp in dup_algos:
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                exact_pairs.add((min(grp[i], grp[j]), max(grp[i], grp[j])))
    for i in range(len(pids_list)):
        pi = pids_list[i]
        gi = grams[pi]
        if len(gi) < 6:
            continue
        for j in range(i + 1, len(pids_list)):
            pj = pids_list[j]
            if (pi, pj) in exact_pairs:
                continue
            gj = grams[pj]
            if len(gj) < 6:
                continue
            inter = len(gi & gj)
            union = len(gi | gj)
            if union and (inter / union) >= 0.88:
                near_dups.append((pi, pj, round(inter / union, 3)))

    non_single = sum(v for k, v in out_counts.items() if k != "number")
    non_single_pct = (non_single / total * 100) if total else 0.0
    hard_n = diff_counts["hard"]
    hard_big_pct = (hard_big_count / hard_n * 100) if hard_n else 0.0

    elapsed = time.perf_counter() - t_start

    print("=" * 68)
    print(f"BÁO CÁO KIỂM TRA TỰ ĐỘNG NGÂN HÀNG BÀI THT BẢNG A ({len(files)} đợt)")
    print("=" * 68)
    print(f"Tổng số bài gốc           : {total}")
    print(f"Theo mức độ               : Dễ={diff_counts['easy']}, Trung bình={diff_counts['medium']}, Nâng cao={diff_counts['hard']}")
    print(f"Nâng cao giới hạn > 10^6  : {hard_big_count}/{hard_n} ({hard_big_pct:.1f}%)")
    print("Theo 12 dạng bài:")
    for c in sorted(VALID_CATS):
        cnt = cat_counts[c]
        pct = (cnt / total * 100) if total else 0.0
        print(f"  - {c:12s}: {cnt:4d} ({pct:5.1f}%)")
    print("Theo kiểu kết quả:")
    for o in ["number", "yes_no", "string", "multi_num", "multi_line"]:
        cnt = out_counts[o]
        pct = (cnt / total * 100) if total else 0.0
        print(f"  - {o:12s}: {cnt:4d} ({pct:5.1f}%)")
    print(f"Tỷ lệ KHÔNG phải 1 số     : {non_single}/{total} ({non_single_pct:.1f}%)")
    print("-" * 68)
    print(f"Cú pháp cấm (lời giải)    : {forbidden_sol_count}")
    print(f"Cú pháp cấm (bài mẫu)     : {forbidden_starter_count}")
    print(f"Bài mẫu tự ăn điểm        : {starter_autopass_count}")
    print(f"Bài vẽ hình / Scratch     : {drawing_count}")
    if word_counts:
        print(f"Số chữ câu chuyện         : min={min(word_counts)}, avg={sum(word_counts)/len(word_counts):.1f}, max={max(word_counts)}")
    print(f"Câu lặp giữa các bài      : {len(dup_sentences)}")
    print(f"Câu bị cắt cụt            : {truncated_count}")
    print(f"Chữ thường đầu câu        : {lowercase_start_count}")
    print(f"Giải thích dùng khuôn     : {template_expl_count}")
    print(f"Nhóm trùng thuật toán AST : {len(dup_algos)}")
    print(f"Cặp gần trùng (>=88% AST) : {len(near_dups)}")
    print("-" * 68)
    print(f"Tổng test đã chạy (gồm VD): {total_tests_run}")
    print(f"Đối chiếu testgen JS/Py   : {js_py_checked} test sinh tự động ({len(js_py_errs)} lệch)")
    print(f"Số lỗi chạy test / ví dụ  : {test_failures} (ví dụ: {example_failures})")
    print(f"Thời gian chạy kiểm tra   : {elapsed:.2f} giây")
    print("=" * 68)

    if dup_sentences:
        print("\n[CÂU LẶP GIỮA CÁC BÀI]")
        for s, pids in list(dup_sentences.items())[:10]:
            print(f"  {pids}: {s}")

    if dup_algos:
        print("\n[NHÓM TRÙNG THUẬT TOÁN AST]")
        for grp in dup_algos[:15]:
            print(f"  Nhóm trùng: {grp}")

    if near_dups:
        print("\n[CẶP GẦN TRÙNG THUẬT TOÁN (>=88% 5-gram AST)]")
        for a, b, sim in near_dups[:15]:
            print(f"  {a} ~ {b} (sim={sim})")

    if errors:
        print(f"\n[CÓ {len(errors)} LỖI CẦN SỬA]")
        for e in errors[:40]:
            print("  !", e)
        if len(errors) > 40:
            print(f"  ... và {len(errors) - 40} lỗi khác.")
        sys.exit(1)

    if dup_sentences or dup_algos:
        print("\n[PHÁT HIỆN TRÙNG CÂU HOẶC TRÙNG THUẬT TOÁN – CẦN XỬ LÝ]")
        sys.exit(1)

    print("\nTẤT CẢ KIỂM TRA ĐỀU ĐẠT 100% (0 LỖI)!")


if __name__ == "__main__":
    main()
