"""Generate cat-brush PWA icons (512 + 192) with PIL."""
import os
from PIL import Image, ImageDraw

OUT = r"C:\Hermes_Workspace\cat-brush"
S = 1024 / 96.0  # viewBox 0..96 -> 1024px canvas
INK = "#2a2119"
BG = "#ffe8cc"
FUR = "#f5a35c"
EAR = "#f7b8a0"
STRIPE = "#c96f2e"
NOSE = "#e8786a"


def P(x, y):
    return (x * S, y * S)


def stroke(d, pts, fill, width, closed=False, caps=True):
    pts = [P(*p) for p in pts]
    w = max(1, int(round(width * S)))
    if closed:
        pts = pts + [pts[0]]
    d.line(pts, fill=fill, width=w, joint="curve")
    if caps:
        r = w / 2.0
        for (x, y) in pts:
            d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def quad(p0, c, p1, n=24):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]
        pts.append((x, y))
    return pts


def build():
    img = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    # background rounded square
    d.rounded_rectangle([P(2, 2), P(94, 94)], radius=26 * S, fill=BG)
    # (draw a thick rounded outline as two rounded rects so width is reliable)
    d.rounded_rectangle([P(2, 2), P(94, 94)], radius=26 * S, outline=INK, width=int(3 * S))

    # ears
    left_ear = [(24, 42), (18, 16), (46, 28)]
    right_ear = [(72, 42), (78, 16), (50, 28)]
    for ear in (left_ear, right_ear):
        d.polygon([P(*p) for p in ear], fill=FUR)
        stroke(d, ear, INK, 3, closed=True)
    d.polygon([P(*p) for p in [(28, 34), (25, 22), (37, 28)]], fill=EAR)
    d.polygon([P(*p) for p in [(68, 34), (71, 22), (59, 28)]], fill=EAR)

    # head
    d.ellipse([P(48 - 34, 54 - 29), P(48 + 34, 54 + 29)], fill=FUR, outline=INK, width=int(3 * S))

    # forehead stripes
    stroke(d, [(48, 29), (48, 38)], STRIPE, 3)
    stroke(d, [(40, 31), (42, 38)], STRIPE, 3)
    stroke(d, [(56, 31), (54, 38)], STRIPE, 3)

    # happy closed eyes
    stroke(d, quad((32, 54), (37, 48), (42, 54)), INK, 3)
    stroke(d, quad((54, 54), (59, 48), (64, 54)), INK, 3)

    # nose
    nose = [(45, 64), (51, 64), (48, 68)]
    d.polygon([P(*p) for p in nose], fill=NOSE)
    stroke(d, nose, INK, 2, closed=True, caps=False)

    # mouth
    stroke(d, quad((48, 68), (44, 74), (40, 71)), INK, 2.5)
    stroke(d, quad((48, 68), (52, 74), (56, 71)), INK, 2.5)

    # whiskers
    stroke(d, [(25, 62), (15, 60)], INK, 2, caps=True)
    stroke(d, [(25, 68), (15, 70)], INK, 2, caps=True)
    stroke(d, [(71, 62), (81, 60)], INK, 2, caps=True)
    stroke(d, [(71, 68), (81, 70)], INK, 2, caps=True)

    return img


def main():
    img = build()
    for size in (512, 192):
        out = img.resize((size, size), Image.LANCZOS)
        path = os.path.join(OUT, "icon-%d.png" % size)
        out.save(path, "PNG", optimize=True)
        print("wrote", path, os.path.getsize(path), "bytes")
    # also a 1024 for reference / stores
    img.save(os.path.join(OUT, "icon-1024.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
