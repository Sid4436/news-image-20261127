"""Draw entry.png: the world's news of Friday 27 November 2026 in one image.

Deterministic: fixed fonts, fixed coordinates, no randomness, no network.
Run: python3 render.py  (writes entry.png next to this file)
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FD = "/usr/share/fonts/truetype/noto/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SERIF_BLACK = "NotoSerif-Black.ttf"
SANS_BOLD = "NotoSans-Bold.ttf"
SANS_XB = "NotoSans-ExtraBold.ttf"
SANS_REG = "NotoSans-Regular.ttf"
SANS_SEMI = "NotoSans-SemiBold.ttf"
COND_BOLD = "NotoSans-CondensedBold.ttf"

PAPER = (246, 241, 230)
INK = (24, 27, 38)
MUTED = (78, 80, 92)
NAVY = (20, 34, 66)
RULE = (196, 186, 166)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, f, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, text, f, width, fill, leading):
    for line in wrap(text, f, width):
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def ctext(cx, y, text, f, fill):
    tw = d.textlength(text, font=f)
    d.text((cx - tw / 2, y), text, font=f, fill=fill)


# ---------- masthead ----------
d.rectangle([0, 0, W, 112], fill=NAVY)
ctext(W / 2, 6, "THE WORLD ON FRIDAY", font(SERIF_BLACK, 50), (255, 255, 255))
ctext(W / 2, 66, "27 NOVEMBER 2026", font(SANS_XB, 32), (255, 205, 80))
d.rectangle([0, 112, W, 117], fill=(255, 205, 80))

# ---------- grid ----------
GX, GY = 12, 128
COLW, ROWH, GAP = 326, 412, 11
PAD = 14


def panel(col, row, tag, color, headline, sub, icon):
    x0 = GX + col * (COLW + GAP)
    y0 = GY + row * (ROWH + GAP)
    x1, y1 = x0 + COLW, y0 + ROWH
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=(255, 252, 245), outline=RULE, width=2)
    # tag strip
    d.rounded_rectangle([x0, y0, x1, y0 + 34], radius=10, fill=color)
    d.rectangle([x0, y0 + 20, x1, y0 + 34], fill=color)
    d.text((x0 + PAD, y0 + 3), tag, font=font(SANS_XB, 21), fill=(255, 255, 255))
    # icon area
    icon(x0, y0 + 40, x1, y0 + 190)
    # headline + sub
    y = text_block(x0 + PAD, y0 + 196, headline, font(SANS_XB, 26), COLW - 2 * PAD, INK, 31)
    text_block(x0 + PAD, y + 6, sub, font(SANS_REG, 20), COLW - 2 * PAD, MUTED, 25)


# ---------- icons ----------
def icon_nz(x0, y0, x1, y1):
    """Hemicycle of 130 seats: coalition 65, left bloc 58, Opportunity 7."""
    cx, cy = (x0 + x1) / 2, y1 - 8
    rows = [(42, 22), (56, 26), (70, 30), (84, 34), (98, 18 + 0)]
    # five rows totalling 130 seats
    counts = [18, 22, 26, 30, 34]
    radii = [44, 60, 76, 92, 108]
    seats = []
    for n, r in zip(counts, radii):
        for i in range(n):
            a = math.pi - math.pi * (i + 0.5) / n
            seats.append((a, cx + r * math.cos(a), cy - r * math.sin(a)))
    seats.sort(key=lambda s: -s[0])  # left to right by angle
    left, opp = 58, 7
    for k, (_, sx, sy) in enumerate(seats):
        if k < left:
            c = (200, 40, 50)        # Labour, Greens, Te Pati Maori
        elif k < left + opp:
            c = (20, 160, 150)       # Opportunity
        else:
            c = (30, 80, 170)        # National, ACT, NZ First
        d.ellipse([sx - 5, sy - 5, sx + 5, sy + 5], fill=c)
    f = font(SANS_BOLD, 17)
    d.text((x0 + 12, y0 + 2), "LEFT 58", font=f, fill=(200, 40, 50))
    tw = d.textlength("RIGHT 65", font=f)
    d.text((x1 - 12 - tw, y0 + 2), "RIGHT 65", font=f, fill=(30, 80, 170))
    ctext(cx, y0 + 2, "OPP 7", f, (20, 140, 130))


def icon_china(x0, y0, x1, y1):
    """Candlestick chart falling, then one big green-up day (Chinese red = up)."""
    base = y1 - 10
    bars = [(60, 40), (50, 30), (44, 26), (36, 22), (30, 20), (26, 16)]
    x = x0 + 22
    for top, h in bars:
        d.rectangle([x, base - top - h + 40, x + 18, base - top + 40], fill=(90, 120, 90))
        x += 28
    # big up candle
    d.rectangle([x + 4, y0 + 34, x + 30, base - 20], fill=(210, 30, 30))
    d.line([x + 17, y0 + 22, x + 17, base - 10], fill=(210, 30, 30), width=3)
    # arrow and label
    d.polygon([(x1 - 70, y0 + 40), (x1 - 40, y0 + 6), (x1 - 10, y0 + 40)], fill=(210, 30, 30))
    d.rectangle([x1 - 50, y0 + 40, x1 - 30, y0 + 70], fill=(210, 30, 30))
    ctext(x1 - 40, y0 + 76, "+4%", font(SANS_XB, 30), (210, 30, 30))
    d.line([x0 + 14, base, x1 - 14, base], fill=MUTED, width=2)


def icon_pact(x0, y0, x1, y1):
    """Three simplified flags joined by a bar: Turkey, Pakistan, Saudi Arabia."""
    fw, fh = 84, 56
    gap = 12
    total = 3 * fw + 2 * gap
    sx = (x0 + x1 - total) / 2
    fy = y0 + 18
    # Turkey: red, white crescent + star
    tx = sx
    d.rectangle([tx, fy, tx + fw, fy + fh], fill=(220, 20, 40))
    d.ellipse([tx + 18, fy + 12, tx + 50, fy + 44], fill=(255, 255, 255))
    d.ellipse([tx + 25, fy + 15, tx + 51, fy + 41], fill=(220, 20, 40))
    star(tx + 58, fy + 28, 8, (255, 255, 255))
    # Pakistan: white hoist band, green field, crescent + star
    px = sx + fw + gap
    d.rectangle([px, fy, px + fw, fy + fh], fill=(1, 102, 51))
    d.rectangle([px, fy, px + 21, fy + fh], fill=(255, 255, 255))
    d.ellipse([px + 34, fy + 12, px + 66, fy + 44], fill=(255, 255, 255))
    d.ellipse([px + 41, fy + 9, px + 69, fy + 37], fill=(1, 102, 51))
    star(px + 62, fy + 18, 6, (255, 255, 255))
    # Saudi Arabia: green field, white sword-like bar (no script drawn)
    qx = sx + 2 * (fw + gap)
    d.rectangle([qx, fy, qx + fw, fy + fh], fill=(0, 108, 53))
    d.rectangle([qx + 16, fy + 26, qx + fw - 22, fy + 30], fill=(255, 255, 255))
    d.rectangle([qx + 20, fy + 14, qx + fw - 18, fy + 19], fill=(255, 255, 255))
    for f_x in (tx, px, qx):
        d.rectangle([f_x, fy, f_x + fw, fy + fh], outline=INK, width=2)
    # joining bar
    by = fy + fh + 22
    d.rounded_rectangle([sx + 20, by, sx + total - 20, by + 12], radius=6, fill=INK)
    for f_x in (tx, px, qx):
        d.rectangle([f_x + fw / 2 - 3, fy + fh, f_x + fw / 2 + 3, by], fill=INK)
    ctext((x0 + x1) / 2, by + 18, "attack on one = attack on all", font(SANS_SEMI, 17), MUTED)


def star(cx, cy, r, fill):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.42
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=fill)


def drone(cx, cy, s, fill):
    d.polygon([(cx, cy - s), (cx + s, cy + s * 0.7), (cx, cy + s * 0.25), (cx - s, cy + s * 0.7)], fill=fill)


def icon_drones(x0, y0, x1, y1):
    """Three big drone silhouettes over a 155-drone bar: 110 downed, 45 not."""
    for i, (dx, dy) in enumerate([(-90, 34), (0, 18), (90, 34)]):
        cx = (x0 + x1) / 2 + dx
        drone(cx, y0 + dy + 22, 26, INK)
    f = font(SANS_XB, 24)
    bx0, bx1, by = x0 + 14, x1 - 14, y0 + 92
    split = bx0 + (bx1 - bx0) * 110 / 155
    d.rectangle([bx0, by, split, by + 30], fill=(120, 126, 138))
    d.rectangle([split, by, bx1, by + 30], fill=(190, 40, 30))
    d.text((bx0 + 8, by + 1), "110 downed", font=f, fill=(255, 255, 255))
    d.text((split + 6, by + 1), "45", font=f, fill=(255, 255, 255))
    ctext((x0 + x1) / 2, by + 34, "155 launched · 45 got through", font(SANS_SEMI, 17), MUTED)


def icon_dwp(x0, y0, x1, y1):
    """Laptop showing a padlock and OFFLINE."""
    cx = (x0 + x1) / 2
    sw, sh = 170, 104
    sx0, sy0 = cx - sw / 2, y0 + 10
    d.rounded_rectangle([sx0, sy0, sx0 + sw, sy0 + sh], radius=8, fill=INK)
    d.rectangle([sx0 + 8, sy0 + 8, sx0 + sw - 8, sy0 + sh - 8], fill=(60, 20, 30))
    # padlock
    lx, ly = cx, sy0 + 46
    d.arc([lx - 14, ly - 26, lx + 14, ly + 2], start=180, end=360, fill=(255, 205, 80), width=5)
    d.rectangle([lx - 19, ly - 12, lx + 19, ly + 16], fill=(255, 205, 80))
    d.ellipse([lx - 4, ly - 4, lx + 4, ly + 4], fill=(60, 20, 30))
    ctext(cx, sy0 + sh - 30, "OFFLINE", font(SANS_XB, 16), (255, 120, 110))
    # base
    d.polygon([(sx0 - 22, sy0 + sh + 4), (sx0 + sw + 22, sy0 + sh + 4),
               (sx0 + sw + 34, sy0 + sh + 18), (sx0 - 34, sy0 + sh + 18)], fill=(90, 94, 108))


def icon_eu(x0, y0, x1, y1):
    """Ring of 12 stars beside a budget bar snapped in two."""
    cx, cy, r = x0 + 78, (y0 + y1) / 2 - 2, 52
    d.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14], fill=(0, 51, 153))
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        star(cx + r * math.cos(a), cy + r * math.sin(a), 9, (255, 204, 0))
    # broken bar
    bx, by = x0 + 172, cy - 18
    d.polygon([(bx, by), (bx + 56, by), (bx + 64, by + 18), (bx + 52, by + 36), (bx, by + 36)], fill=(200, 60, 50))
    d.polygon([(bx + 74, by - 6), (bx + 136, by - 6), (bx + 136, by + 30), (bx + 70, by + 30), (bx + 80, by + 12)], fill=(200, 60, 50))
    d.text((bx + 2, by + 44), "2028-34", font=font(SANS_BOLD, 18), fill=INK)
    d.text((bx + 2, by + 66), "budget", font=font(SANS_REG, 17), fill=MUTED)


panel(0, 0, "NEW ZEALAND", (30, 80, 170),
      "Final count: hung parliament",
      "Luxon's coalition wins 65 of 130 seats, one short; newcomer Opportunity (7 seats) holds the balance of power.",
      icon_nz)
panel(1, 0, "CHINA", (200, 30, 30),
      "China pledges state help for stocks",
      "Premier Li Qiang's cabinet pledges state funds to steady stocks; CSI 300 jumps over 4%, best day in two years.",
      icon_china)
panel(2, 0, "TURKEY · PAKISTAN · SAUDI", (0, 110, 70),
      "Erdogan seals Mecca defence pact",
      "Turkey completes ratification of the three-nation mutual defence deal as Islamabad hosts its first committee talks.",
      icon_pact)
panel(0, 1, "UKRAINE", (190, 40, 30),
      "Russia fires 155 drones at Ukraine",
      "Air defences down 110; strikes at 27 sites hit energy and rail. Estonia scrambles NATO jets on a drone alert.",
      icon_drones)
panel(1, 1, "UNITED KINGDOM", (110, 30, 60),
      "Cyber incident takes UK benefits offline",
      "DWP shuts Universal Credit and pension sites as GCHQ's NCSC investigates; payments still go out.",
      icon_dwp)
panel(2, 1, "EUROPEAN UNION", (0, 51, 153),
      "EU leaders fail to agree budget",
      "After 12+ hours, no deal on the 2028-34 budget; 24 of 27 back a EUR 45bn Ukraine loan. Next try: 17-18 Dec.",
      icon_eu)

# ---------- footer ----------
fy = GY + 2 * ROWH + GAP + 8
d.line([12, fy, W - 12, fy], fill=RULE, width=2)
ctext(W / 2, fy + 6, "Events reported on Friday 27 Nov 2026 by Reuters, AP, Xinhua, Ukraine's Air Force and GOV.UK",
      font(SANS_SEMI, 16), MUTED)

img.save(os.path.join(HERE, "entry.png"), optimize=True)
print("wrote entry.png", img.size)
