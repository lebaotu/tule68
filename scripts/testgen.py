#!/usr/bin/env python3
"""
Bộ mã hóa / sinh test dài xác định (dùng chung quy ước với tht-a1/js/testgen.js).
Biến các test đầu vào > 600 ký tự thành đặc tả bộ sinh gọn (~60-150 byte) hoặc gzip-base64.
"""
import base64
import gzip
import re

JS_MAX_SAFE_INT = 9007199254740991


def _make_arith(n, s, d):
    mx = max(abs(s), abs(d), abs(s + (n - 1) * d))
    if mx > JS_MAX_SAFE_INT:
        return {"k": "arith", "n": n, "s": str(s), "d": str(d)}
    return {"k": "arith", "n": n, "s": s, "d": d}


def _make_cyc_num(n, p):
    enc = [str(x) if abs(x) > JS_MAX_SAFE_INT else x for x in p]
    return {"k": "cyc_num", "n": n, "p": enc}


def _make_mod(n, b, d, m, o):
    mx = max(abs(b), abs(d), abs(m), abs(o), abs(b + (n - 1) * d))
    if mx > JS_MAX_SAFE_INT:
        return {"k": "mod", "n": n, "b": str(b), "d": str(d), "m": str(m), "o": str(o)}
    return {"k": "mod", "n": n, "b": b, "d": d, "m": m, "o": o}


def _detect_line_gen(line):
    """Nhận diện một dòng dữ liệu dài theo quy luật sinh xác định."""
    if len(line) < 400:
        return None
    # 1. Chuỗi lặp đơn vị ngắn (vd 'abac' * 25000 hoặc '10' * 5000)
    for ulen in range(1, min(33, len(line) // 4 + 1)):
        if len(line) % ulen == 0:
            unit = line[:ulen]
            if unit * (len(line) // ulen) == line:
                return {"k": "rep", "u": unit, "c": len(line) // ulen}
    # 2. Dãy số nguyên cách nhau bằng dấu cách
    parts = line.split(" ")
    n = len(parts)
    if n >= 50 and all(re.match(r"^(0|[1-9]\d*)$", x) for x in parts[:30]):
        if all(re.match(r"^(0|[1-9]\d*)$", x) for x in parts):
            vals = [int(x) for x in parts]
        else:
            vals = None
        if vals is not None:
            # 2a. Hằng số hoặc cấp số cộng
            d = vals[1] - vals[0]
            if all(vals[i] - vals[i - 1] == d for i in range(2, n)):
                return _make_arith(n, vals[0], d)
            # 2b. Cấp số cộng chia dư: (s + i * step) % mod + off (chỉ khi bước dương đều và wrap)
            # Kiểm tra chu kỳ ngắn <= 40 phần tử lặp lại
            for plen in range(2, min(41, n // 3 + 1)):
                if all(vals[i] == vals[i % plen] for i in range(plen, n)):
                    return _make_cyc_num(n, vals[:plen])
            # Kiểm tra wrap 1 điểm rơi: diff phổ biến là d1 > 0, thỉnh thoảng giảm đúng mod
            diffs = [vals[i] - vals[i - 1] for i in range(1, n)]
            pos_diffs = [x for x in diffs if x >= 0]
            neg_diffs = [x for x in diffs if x < 0]
            if pos_diffs and neg_diffs and len(set(pos_diffs)) == 1 and len(set(neg_diffs)) == 1:
                step = pos_diffs[0]
                drop = neg_diffs[0]
                mod = step - drop
                if mod > 0:
                    off = min(vals)
                    # Xác minh khớp 100%
                    base = vals[0] - off
                    if base >= 0 and all(((base + i * step) % mod) + off == vals[i] for i in range(n)):
                        return _make_mod(n, base, step, mod, off)
    return None


def encode_input(inp_str):
    """Trả về chuỗi gốc nếu ngắn (<= 600 ký tự), hoặc dict đặc tả bộ sinh nếu dài."""
    if len(inp_str) <= 600:
        return inp_str
    lines = inp_str.split("\n")
    # Nếu mỗi dòng đều ngắn hoặc nhận diện được quy luật sinh
    if len(lines) <= 6:
        enc_lines = []
        ok = True
        any_gen = False
        for ln in lines:
            if len(ln) <= 300:
                enc_lines.append(ln)
            else:
                g = _detect_line_gen(ln)
                if g is not None:
                    enc_lines.append(g)
                    any_gen = True
                else:
                    ok = False
                    break
        if ok and any_gen:
            spec = {"gen": "lines", "lines": enc_lines}
            # Xác minh giải mã khớp từng byte
            assert decode_input(spec) == inp_str
            return spec

    # Kiểm tra nhiều dòng dạng cặp số tuyến tính (vd MP040: dòng 0 là N, các dòng sau là "a*i+b (i%m)+c")
    if len(lines) >= 50:
        head = lines[0]
        body = lines[1:]
        m_cnt = len(body)
        # Thử tách mỗi dòng thành cột số nguyên
        cols_ok = True
        first_cols = body[0].split(" ")
        ncols = len(first_cols)
        if 1 <= ncols <= 4 and all(re.match(r"^(0|[1-9]\d*)$", c) for c in first_cols):
            cols = [[] for _ in range(ncols)]
            for b in body:
                ps = b.split(" ")
                if len(ps) != ncols or not all(re.match(r"^(0|[1-9]\d*)$", c) for c in ps):
                    cols_ok = False
                    break
                for ci in range(ncols):
                    cols[ci].append(int(ps[ci]))
            if cols_ok:
                col_specs = []
                for ci in range(ncols):
                    v = cols[ci]
                    d = v[1] - v[0] if m_cnt > 1 else 0
                    if all(v[i] - v[i - 1] == d for i in range(2, m_cnt)):
                        col_specs.append(_make_arith(m_cnt, v[0], d))
                    else:
                        found = False
                        for plen in range(2, min(41, m_cnt // 3 + 1)):
                            if all(v[i] == v[i % plen] for i in range(plen, m_cnt)):
                                col_specs.append(_make_cyc_num(m_cnt, v[:plen]))
                                found = True
                                break
                        if not found:
                            cols_ok = False
                            break
                if cols_ok:
                    spec = {"gen": "rows", "head": head, "n": m_cnt, "cols": col_specs}
                    assert decode_input(spec) == inp_str
                    return spec

    # Fallback lossless gzip + base64
    gz = gzip.compress(inp_str.encode("utf-8"), compresslevel=9, mtime=0)
    return {"gen": "gz", "b64": base64.b64encode(gz).decode("ascii")}


def _decode_col(cs):
    k = cs["k"]
    n = cs["n"]
    if k == "arith":
        s, d = int(cs["s"]), int(cs["d"])
        if d == 0 and isinstance(cs["s"], str):
            return [cs["s"]] * n
        return [str(s + i * d) for i in range(n)]
    if k == "cyc_num":
        p = cs["p"]
        pl = len(p)
        return [str(p[i % pl]) for i in range(n)]
    if k == "mod":
        b, d, m, o = int(cs["b"]), int(cs["d"]), int(cs["m"]), int(cs["o"])
        return [str(((b + i * d) % m) + o) for i in range(n)]
    raise ValueError(f"Unknown col spec: {k}")


def decode_input(val):
    """Giải mã đặc tả bộ sinh (hoặc trả thẳng chuỗi) thành chuỗi .inp chính xác."""
    if isinstance(val, str):
        return val
    gen = val.get("gen")
    if gen == "lines":
        out = []
        for item in val["lines"]:
            if isinstance(item, str):
                out.append(item)
            elif item["k"] == "rep":
                out.append(item["u"] * item["c"])
            else:
                out.append(" ".join(_decode_col(item)))
        return "\n".join(out)
    if gen == "rows":
        n = val["n"]
        cols = [_decode_col(cs) for cs in val["cols"]]
        out = [val["head"]]
        for i in range(n):
            out.append(" ".join(cols[ci][i] for ci in range(len(cols))))
        return "\n".join(out)
    if gen == "lcg":
        # Mulberry32 deterministic PRNG (matching JS exactly)
        n = val["n"]
        lo, hi = int(val["lo"]), int(val["hi"])
        span = hi - lo + 1
        a = val.get("seed", 1) & 0xFFFFFFFF
        nums = []
        for _ in range(n):
            a = (a + 0x6D2B79F5) & 0xFFFFFFFF
            t = ((a ^ (a >> 15)) * (a | 1)) & 0xFFFFFFFF
            t = (t ^ (t + (((t ^ (t >> 7)) * (t | 61)) & 0xFFFFFFFF))) & 0xFFFFFFFF
            r = ((t ^ (t >> 14)) & 0xFFFFFFFF)
            nums.append(str(lo + (r % span)))
        head = val.get("head", "")
        sep = val.get("sep", " ")
        return head + sep.join(nums)
    if gen == "gz":
        raw = base64.b64decode(val["b64"])
        return gzip.decompress(raw).decode("utf-8")
    raise ValueError(f"Unknown test gen: {gen}")
