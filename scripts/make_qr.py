"""Tạo mã QR tác giả (chấm bo tròn xanh gradient, logo trường ở giữa) và nhúng base64.

Đầu ra:
  tht-a1/assets/qr-tac-gia.png      (ảnh QR)
  tht-a1/js/qr_data.js              (window.THT_QR_DATA_URL = "data:image/png;base64,...")
Chạy: python3 scripts/make_qr.py
"""
import base64, io, os
import qrcode
from qrcode.constants import ERROR_CORRECT_H
from PIL import Image, ImageDraw, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = "Tác giả: Lê Bảo Tú\nChức vụ: Giáo viên Tin học\nĐơn vị: Trường TH Huỳnh Ngọc Huệ"
C1, C2 = (0x1d, 0x4a, 0xa8), (0x2f, 0x6a, 0xd9)
SIZE = 720          # px ảnh cuối
SS = 3              # siêu lấy mẫu
QUIET = 3           # vùng yên tĩnh (mô-đun) bên trong khung


def build_matrix():
    qr = qrcode.QRCode(error_correction=ERROR_CORRECT_H, border=0, box_size=1)
    qr.add_data(TEXT.encode("utf-8"))
    qr.make(fit=True)
    return qr.get_matrix(), qr.version


def gradient(w, h):
    g = Image.new("RGB", (w, h))
    px = g.load()
    for y in range(h):
        for x in range(w):
            t = (x + y) / float(w + h - 2)
            # đậm ở hai góc đối, sáng ở giữa (giống mẫu): t -> |2t-1|
            t = 1 - abs(2 * t - 1)
            px[x, y] = tuple(int(C1[i] + (C2[i] - C1[i]) * t) for i in range(3))
    return g


def logo_circle(px):
    """Logo cắt tròn sạch: bỏ viền ngoài (vùng trắng/trong suốt lẹm) bằng mặt nạ tròn nhỏ hơn."""
    im = Image.open(os.path.join(ROOT, "logo-truong-huynh-ngoc-hue-tron-sach.png")).convert("RGBA")
    w, h = im.size
    inset = int(w * 0.025)
    im = im.crop((inset, inset, w - inset, h - inset))
    w, h = im.size
    big = 4
    mask = Image.new("L", (w * big, h * big), 0)
    ImageDraw.Draw(mask).ellipse((int(w * big * 0.012),) * 2 + (int(w * big * 0.988),) * 2, fill=255)
    mask = mask.resize((w, h), Image.LANCZOS)
    alpha = ImageChops.multiply(im.getchannel("A"), mask)
    im.putalpha(alpha)
    return im.resize((px, px), Image.LANCZOS)


def main():
    m, ver = build_matrix()
    n = len(m)
    total = n + 2 * QUIET
    S = SIZE * SS
    cell = S / total
    off = QUIET * cell

    def is_finder(r, c):
        return (r < 7 and c < 7) or (r < 7 and c >= n - 7) or (r >= n - 7 and c < 7)

    # vùng chừa cho logo ở giữa (mô-đun), tối đa ~ 22% cạnh để mức H vẫn sửa được
    clr = int(round(n * 0.22))
    if (n - clr) % 2:
        clr += 1
    c0, c1 = (n - clr) // 2, (n + clr) // 2

    def in_logo(r, c):
        return c0 <= r < c1 and c0 <= c < c1

    def dark(r, c):
        return 0 <= r < n and 0 <= c < n and m[r][c] and not in_logo(r, c)

    mask = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(mask)
    rad = cell * 0.5
    for r in range(n):
        for c in range(n):
            if is_finder(r, c) or not dark(r, c):
                continue
            x0, y0 = off + c * cell, off + r * cell
            up, dn, lf, rt = dark(r - 1, c), dark(r + 1, c), dark(r, c - 1), dark(r, c + 1)
            xa, ya, xb, yb = int(x0), int(y0), int(x0 + cell) - 1, int(y0 + cell) - 1
            if not (up or dn or lf or rt):
                d.ellipse((xa, ya, xb, yb), fill=255)
            else:
                d.rounded_rectangle((xa, ya, xb, yb), radius=rad * 0.9,
                                    corners=(not (up or lf), not (up or rt), not (dn or rt), not (dn or lf)), fill=255)
    # mắt QR bo góc: viền ngoài 7x7, lõi 3x3
    for (fr, fc) in ((0, 0), (0, n - 7), (n - 7, 0)):
        x0, y0 = off + fc * cell, off + fr * cell
        d.rounded_rectangle((x0, y0, x0 + 7 * cell, y0 + 7 * cell), radius=cell * 0.7, fill=255)
        d.rounded_rectangle((x0 + cell, y0 + cell, x0 + 6 * cell, y0 + 6 * cell), radius=cell * 0.4, fill=0)
        d.rounded_rectangle((x0 + 2 * cell, y0 + 2 * cell, x0 + 5 * cell, y0 + 5 * cell), radius=cell * 0.35, fill=255)

    img = Image.new("RGB", (S, S), "white")
    img.paste(gradient(S, S), (0, 0), mask)

    # logo ở giữa trên nền trắng bo góc
    lx0, ly0 = off + c0 * cell, off + c0 * cell
    side = clr * cell
    ImageDraw.Draw(img).rounded_rectangle((lx0, ly0, lx0 + side, ly0 + side), radius=side * 0.2, fill="white")
    lg = int(side * 0.86)
    logo = logo_circle(lg)
    img.paste(logo, (int(lx0 + (side - lg) / 2), int(ly0 + (side - lg) / 2)), logo)

    # khung bo góc viền xanh mảnh
    fw = max(2, int(S * 0.012))
    ImageDraw.Draw(img).rounded_rectangle((fw // 2, fw // 2, S - 1 - fw // 2, S - 1 - fw // 2),
                                          radius=S * 0.07, outline=C2, width=fw)
    # bo góc ngoài (nền trong suốt ngoài khung)
    outer = Image.new("L", (S, S), 0)
    ImageDraw.Draw(outer).rounded_rectangle((0, 0, S - 1, S - 1), radius=S * 0.07, fill=255)
    out = img.convert("RGBA")
    out.putalpha(outer)
    out = out.resize((SIZE, SIZE), Image.LANCZOS)
    out = out.quantize(colors=192, method=Image.FASTOCTREE)  # PNG 8-bit cho nhẹ (alpha giữ nguyên)

    os.makedirs(os.path.join(ROOT, "tht-a1", "assets"), exist_ok=True)
    png = os.path.join(ROOT, "tht-a1", "assets", "qr-tac-gia.png")
    out.save(png, optimize=True)
    buf = io.BytesIO()
    out.save(buf, "PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    with open(os.path.join(ROOT, "tht-a1", "js", "qr_data.js"), "w", encoding="utf-8") as f:
        f.write("// Mã QR tác giả (tạo bởi scripts/make_qr.py) - nhúng base64 để chạy offline\n")
        f.write('window.THT_QR_DATA_URL = "data:image/png;base64,%s";\n' % b64)
    print("QR version", ver, "modules", n, "png bytes", len(buf.getvalue()))


if __name__ == "__main__":
    main()
