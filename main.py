#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Programmatically drawn with PIL at 2x supersampling, downscaled to
1024x1024. A flour-dusted little robot in an apron proudly holds a
crooked, lopsided loaf in a warm kitchen.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter

random.seed(42)
S = 2                      # supersample factor
W = H = 1024 * S


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        draw.line([(x0, y), (x1, y)], fill=lerp(top, bottom, t))


def ellipse(draw, cx, cy, rx, ry, **kw):
    draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], **kw)


def rrect(draw, box, r, **kw):
    draw.rounded_rectangle(box, radius=r, **kw)


img = Image.new("RGB", (W, H), (250, 232, 205))
d = ImageDraw.Draw(img, "RGBA")

# ---------- kitchen background ----------
vgrad(d, (0, 0, W, int(H * 0.78)), (252, 238, 214), (243, 205, 160))
# wall tiles (subtle)
for gx in range(0, W, 128 * S // 2):
    d.line([(gx, 0), (gx, int(H * 0.78))], fill=(238, 205, 165, 90), width=2 * S)
for gy in range(0, int(H * 0.78), 128 * S // 2):
    d.line([(0, gy), (W, gy)], fill=(238, 205, 165, 90), width=2 * S)

# window with warm light (left)
wx0, wy0, wx1, wy1 = 90 * S, 90 * S, 400 * S, 470 * S
rrect(d, (wx0 - 14 * S, wy0 - 14 * S, wx1 + 14 * S, wy1 + 14 * S), 26 * S,
      fill=(168, 116, 76))
vgrad(d, (wx0, wy0, wx1, wy1), (255, 244, 200), (255, 205, 140))
ellipse(d, 300 * S, 200 * S, 62 * S, 62 * S, fill=(255, 226, 150, 220))
d.line([(245 * S, wy0), (245 * S, wy1)], fill=(168, 116, 76), width=12 * S)
d.line([(wx0, 280 * S), (wx1, 280 * S)], fill=(168, 116, 76), width=12 * S)
# light shaft
shaft = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shaft)
sd.polygon([(wx0, wy1), (wx1, wy1), (820 * S, 800 * S), (300 * S, 800 * S)],
           fill=(255, 230, 170, 46))
img = Image.alpha_composite(img.convert("RGBA"),
                            shaft.filter(ImageFilter.GaussianBlur(30 * S)))
d = ImageDraw.Draw(img, "RGBA")

# shelf with jars (right)
sy = 300 * S
rrect(d, (640 * S, sy, 960 * S, sy + 18 * S), 8 * S, fill=(150, 100, 64))
for jx, jw, jh, jc in [(665, 62, 95, (250, 246, 238)), (745, 52, 78, (240, 214, 170)),
                       (815, 66, 105, (250, 246, 238)), (900, 48, 70, (226, 180, 130))]:
    rrect(d, (jx * S, sy - jh * S, (jx + jw) * S, sy), 12 * S, fill=jc + (255,))
    rrect(d, ((jx + 4) * S, (sy // S - jh - 14) * S, (jx + jw - 4) * S,
              (sy // S - jh) * S), 6 * S, fill=(150, 100, 64, 255))
    ellipse(d, (jx + jw // 2) * S, (sy // S - jh // 2) * S, 16 * S, 12 * S,
            fill=(214, 164, 104, 160))

# hanging utensils
for ux in (700, 790, 880):
    d.line([(ux * S, 90 * S), (ux * S, 150 * S)], fill=(120, 84, 54), width=5 * S)
ellipse(d, 700 * S, 185 * S, 30 * S, 42 * S, fill=(196, 200, 206, 255))
ellipse(d, 700 * S, 185 * S, 20 * S, 32 * S, fill=(222, 226, 232, 255))
rrect(d, (772 * S, 150 * S, 808 * S, 235 * S), 14 * S, fill=(206, 160, 104, 255))
for i in range(4):
    d.line([((780 + i * 7) * S, 160 * S), ((780 + i * 7) * S, 225 * S)],
           fill=(168, 116, 76, 200), width=3 * S)
ellipse(d, 880 * S, 190 * S, 34 * S, 34 * S, fill=(196, 200, 206, 255))
ellipse(d, 880 * S, 190 * S, 24 * S, 24 * S, fill=(240, 242, 246, 255))

# counter
vgrad(d, (0, int(H * 0.78), W, H), (196, 140, 92), (160, 106, 66))
d.rectangle([0, int(H * 0.78), W, int(H * 0.78) + 10 * S], fill=(222, 172, 120))
for i in range(7):
    yy = int(H * 0.78) + (34 + i * 30) * S
    d.line([(0, yy), (W, yy)], fill=(150, 98, 60, 110), width=3 * S)

# flour sack + rolling pin on counter (left), bowl (right)
rrect(d, (96 * S, 700 * S, 236 * S, 822 * S), 26 * S, fill=(244, 236, 220, 255))
ellipse(d, 166 * S, 712 * S, 62 * S, 20 * S, fill=(255, 252, 246, 255))
ellipse(d, 166 * S, 768 * S, 40 * S, 30 * S, fill=(222, 196, 152, 255))
ellipse(d, 166 * S, 760 * S, 30 * S, 20 * S, fill=(240, 220, 184, 255))
d.line([(120 * S, 812 * S), (212 * S, 812 * S)], fill=(210, 188, 152), width=5 * S)
rrect(d, (250 * S, 782 * S, 420 * S, 806 * S), 12 * S, fill=(226, 182, 128, 255))
rrect(d, (226 * S, 788 * S, 256 * S, 800 * S), 6 * S, fill=(168, 116, 76, 255))
rrect(d, (414 * S, 788 * S, 444 * S, 800 * S), 6 * S, fill=(168, 116, 76, 255))
d.pieslice([760 * S, 716 * S, 940 * S, 836 * S], 0, 180, fill=(176, 92, 70, 255))
ellipse(d, 850 * S, 776 * S, 90 * S, 16 * S, fill=(196, 112, 88, 255))
ellipse(d, 850 * S, 770 * S, 72 * S, 12 * S, fill=(250, 240, 222, 255))

# ---------- robot ----------
cx = 512 * S
# soft shadow
ellipse(d, cx, 884 * S, 240 * S, 34 * S, fill=(90, 54, 30, 90))

# legs / feet
for fx in (448, 576):
    rrect(d, ((fx - 34) * S, 806 * S, (fx + 34) * S, 872 * S), 18 * S,
          fill=(120, 128, 140, 255))
    ellipse(d, fx * S, 874 * S, 52 * S, 18 * S, fill=(96, 104, 118, 255))

# body: rounded flour-sack torso, cream metal
body = (352 * S, 470 * S, 672 * S, 828 * S)
rrect(d, body, 120 * S, fill=(246, 240, 228, 255))
# body shading right side
shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shd = ImageDraw.Draw(shade)
shd.rounded_rectangle(body, radius=120 * S, fill=(210, 196, 172, 120))
shade = shade.filter(ImageFilter.GaussianBlur(18 * S))
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).rounded_rectangle(body, radius=120 * S, fill=255)
img.paste(Image.alpha_composite(img, shade), (0, 0), mask)
d = ImageDraw.Draw(img, "RGBA")
rrect(d, body, 120 * S, outline=(196, 178, 150, 255), width=5 * S)

# apron
apron = [(428 * S, 560 * S), (596 * S, 560 * S), (636 * S, 800 * S),
         (388 * S, 800 * S)]
d.polygon(apron, fill=(196, 96, 78, 255))
d.line(apron + [apron[0]], fill=(168, 76, 60, 255), width=5 * S, joint="curve")
# apron straps + pocket + stitching
d.line([(452 * S, 560 * S), (476 * S, 486 * S)], fill=(196, 96, 78), width=16 * S)
d.line([(572 * S, 560 * S), (548 * S, 486 * S)], fill=(196, 96, 78), width=16 * S)
rrect(d, (462 * S, 690 * S, 562 * S, 772 * S), 14 * S,
      fill=(182, 84, 68, 255), outline=(240, 214, 196, 220), width=3 * S)
for i in range(9):
    xx = (404 + i * 27) * S
    d.line([(xx, 786 * S), (xx + 14 * S, 786 * S)], fill=(240, 214, 196, 200),
           width=3 * S)
# wheat motif on apron
for i in range(5):
    yy = (612 + i * 15) * S
    d.line([(512 * S, yy), (492 * S, yy - 14 * S)], fill=(250, 224, 170), width=5 * S)
    d.line([(512 * S, yy), (532 * S, yy - 14 * S)], fill=(250, 224, 170), width=5 * S)
d.line([(512 * S, 600 * S), (512 * S, 686 * S)], fill=(250, 224, 170), width=5 * S)

# head
head = (382 * S, 218 * S, 642 * S, 486 * S)
rrect(d, head, 110 * S, fill=(250, 246, 236, 255))
shade2 = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shade2).rounded_rectangle(head, radius=110 * S,
                                         fill=(212, 198, 174, 110))
shade2 = shade2.filter(ImageFilter.GaussianBlur(16 * S))
mask2 = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask2).rounded_rectangle(head, radius=110 * S, fill=255)
img.paste(Image.alpha_composite(img, shade2), (0, 0), mask2)
d = ImageDraw.Draw(img, "RGBA")
rrect(d, head, 110 * S, outline=(196, 178, 150, 255), width=5 * S)

# ears (dial knobs)
for ex in (372, 652):
    ellipse(d, ex * S, 356 * S, 26 * S, 40 * S, fill=(196, 96, 78, 255))
    ellipse(d, ex * S, 356 * S, 13 * S, 24 * S, fill=(226, 140, 118, 255))

# chef hat, slightly tilted, flour-dusted
hat = Image.new("RGBA", (420 * S, 300 * S), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for hx, hy, hr in [(120, 150, 78), (210, 108, 92), (300, 150, 78), (210, 168, 96)]:
    ellipse(hd, hx * S, hy * S, hr * S, int(hr * 0.82) * S, fill=(255, 253, 248, 255))
rrect(hd, (96 * S, 196 * S, 324 * S, 262 * S), 22 * S, fill=(252, 248, 240, 255))
hd.line([(96 * S, 262 * S), (324 * S, 262 * S)], fill=(214, 200, 178), width=5 * S)
for _ in range(70):
    px, py = random.uniform(50, 370) * S, random.uniform(40, 260) * S
    r = random.uniform(1.5, 4.5) * S
    ellipse(hd, px, py, r, r, fill=(238, 226, 204, 130))
hat = hat.rotate(7, resample=Image.BICUBIC, expand=True)
img.alpha_composite(hat, (cx - hat.width // 2 - 16 * S, 6 * S))
d = ImageDraw.Draw(img, "RGBA")

# face screen
face = (428 * S, 288 * S, 596 * S, 446 * S)
rrect(d, face, 64 * S, fill=(64, 58, 66, 255))
rrect(d, face, 64 * S, outline=(150, 138, 120, 255), width=4 * S)
# happy closed-arc eyes looking down at bread, rosy cheeks, smile
for ex in (478, 546):
    d.arc([(ex - 26) * S, 330 * S, (ex + 26) * S, 382 * S], 15, 165,
          fill=(255, 214, 150), width=9 * S)
for chx in (452, 572):
    ellipse(d, chx * S, 402 * S, 22 * S, 13 * S, fill=(244, 150, 130, 190))
d.arc([486 * S, 372 * S, 538 * S, 424 * S], 20, 160, fill=(255, 214, 150),
      width=8 * S)
# screen gloss
gloss = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(gloss).polygon(
    [(452 * S, 300 * S), (512 * S, 300 * S), (462 * S, 434 * S), (434 * S, 434 * S)],
    fill=(255, 255, 255, 34))
img.alpha_composite(gloss.filter(ImageFilter.GaussianBlur(6 * S)))
d = ImageDraw.Draw(img, "RGBA")

# neck ring
rrect(d, (472 * S, 472 * S, 552 * S, 500 * S), 12 * S, fill=(170, 178, 190, 255))

# ---------- crooked loaf on tray, held in front ----------
tray_y = 640 * S
# arms first (behind tray)
for sx, exx in [(372, 336), (652, 688)]:
    d.line([(sx * S, 560 * S), (exx * S, 646 * S)], fill=(150, 158, 170),
           width=44 * S)
    ellipse(d, exx * S, 652 * S, 30 * S, 26 * S, fill=(170, 178, 190, 255))
    for fi in range(3):
        ellipse(d, (exx - 18 + fi * 18) * S, 634 * S, 10 * S, 14 * S,
                fill=(188, 196, 208, 255))

loaf = Image.new("RGBA", (560 * S, 380 * S), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
# lopsided loaf: big left dome, sagging right end, tilted overall later
ld.pieslice([40 * S, 60 * S, 400 * S, 330 * S], 180, 360, fill=(216, 150, 84, 255))
ld.pieslice([300 * S, 130 * S, 530 * S, 330 * S], 180, 360, fill=(206, 138, 74, 255))
ld.rectangle([40 * S, 195 * S, 530 * S, 300 * S], fill=(206, 138, 74, 255))
ellipse(ld, 285 * S, 300 * S, 245 * S, 34 * S, fill=(188, 118, 62, 255))
# crust shading + flour dusting on top
for _ in range(55):
    px = random.uniform(60, 510) * S
    top = 195 - 120 * math.sin(math.pi * (px / S - 40) / 490) ** 0.8
    py = random.uniform(top, top + 70) * S
    r = random.uniform(2, 6) * S
    ellipse(ld, px, py, r, r * 0.6, fill=(250, 238, 214, 120))
# scoring slashes (uneven, one too deep)
for sx, sy2, ln, ang in [(130, 150, 84, -24), (238, 122, 96, -18),
                         (348, 140, 78, -30), (442, 182, 58, -14)]:
    dx, dy = ln * math.cos(math.radians(ang)), ln * math.sin(math.radians(ang))
    ld.line([(sx * S, sy2 * S), ((sx + dx) * S, (sy2 + dy) * S)],
            fill=(250, 230, 196, 255), width=15 * S)
    ld.line([(sx * S, sy2 * S), ((sx + dx) * S, (sy2 + dy) * S)],
            fill=(238, 206, 160, 255), width=6 * S)
# a burnt-ish patch + crumb
ellipse(ld, 470 * S, 262 * S, 34 * S, 20 * S, fill=(150, 88, 44, 160))
loaf = loaf.rotate(-9, resample=Image.BICUBIC, expand=True)  # crooked tilt
loaf = loaf.resize((int(loaf.width*0.64), int(loaf.height*0.64)), Image.LANCZOS)
img.alpha_composite(loaf, (cx - loaf.width // 2, tray_y - loaf.height + 66 * S))
d = ImageDraw.Draw(img, "RGBA")

# tray
ellipse(d, cx, tray_y + 26 * S, 212 * S, 34 * S, fill=(150, 158, 170, 255))
ellipse(d, cx, tray_y + 16 * S, 212 * S, 34 * S, fill=(196, 202, 212, 255))
ellipse(d, cx, tray_y + 12 * S, 182 * S, 27 * S, fill=(222, 227, 234, 255))

# steam curls
for sx in (452, 512, 572):
    pts = []
    for t in range(41):
        yy = 520 - t * 2.0
        xx = sx + 16 * math.sin(t / 6.5)
        pts.append((xx * S, yy * S))
    d.line(pts, fill=(255, 255, 255, 150), width=7 * S, joint="curve")

# flour dust: on body, apron, counter, floating motes
for _ in range(170):
    px, py = random.uniform(360, 664) * S, random.uniform(480, 820) * S
    r = random.uniform(1.5, 5) * S
    ellipse(d, px, py, r, r * 0.7, fill=(255, 252, 244, random.randint(40, 130)))
for _ in range(55):
    px, py = random.uniform(0, 1024) * S, random.uniform(780, 1024) * S
    r = random.uniform(2, 7) * S
    ellipse(d, px, py, r, r * 0.5, fill=(255, 250, 238, random.randint(30, 110)))
for _ in range(55):
    px, py = random.uniform(0, 1024) * S, random.uniform(0, 760) * S
    r = random.uniform(1.2, 3.4) * S
    ellipse(d, px, py, r, r, fill=(255, 246, 224, random.randint(50, 150)))

# warm vignette
vig = Image.new("L", (W, H), 0)
ImageDraw.Draw(vig).ellipse([-W * 0.25, -H * 0.25, W * 1.25, H * 1.25], fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(160 * S))
dark = Image.new("RGBA", (W, H), (84, 44, 22, 110))
img.paste(Image.alpha_composite(img, dark), (0, 0),
          Image.eval(vig, lambda v: 255 - v))

out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
out.save("robot.png", optimize=True)
print("saved robot.png", out.size)
