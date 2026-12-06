#!/usr/bin/env python3
"""Render entry.png: Sunday 6 December 2026 world news in one 1024x1024 image.

Reads stories.json next to this file and draws a deterministic front page
with Pillow: masthead, big-number strip, 3 hero scenes with why-it-matters
lines, 6 mini scenes, 31 grid one-liners with sources, a world map with
numbered dots for the nine drawn scenes, and a date-check box.
No randomness, no timestamps: same input, same bytes.
"""
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W = H = 1024
PAPER = (250, 247, 238)
INK = (22, 22, 26)
RED = (178, 24, 24)
GREY = (96, 96, 100)
BOX = (240, 236, 224)
CREAM = (252, 246, 214)
SKY = (168, 200, 226)
SEA = (32, 92, 168)
LAND = (196, 214, 226)
SAND = (222, 196, 150)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def scene(draw, kind, x, y, w, h):
    """Tiny flat illustration per story type, clipped to its box."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY, outline=INK, width=1)
    gy = y + h
    if kind == "mine":
        draw.polygon([(x, gy), (x + w * .45, y + h * .25), (x + w * .75, gy)], fill=(150, 118, 84))
        draw.polygon([(x + w * .4, gy), (x + w * .8, y + h * .4), (x + w, gy)], fill=(120, 92, 64))
        draw.rectangle([x + w * .42, gy - h * .34, x + w * .58, gy], fill=(40, 34, 28))
        draw.line([x + w * .5, y + h * .18, x + w * .5, gy - h * .34], fill=INK, width=3)
        draw.ellipse([x + w * .82, y + 8, x + w * .82 + 26, y + 34], fill=(245, 190, 60))
    elif kind == "city":
        for i, (bx, bw, bh) in enumerate([(.04, .2, .62), (.28, .18, .85), (.5, .22, .55), (.76, .2, .75)]):
            draw.rectangle([x + w * bx, gy - h * bh, x + w * (bx + bw), gy], fill=(58, 62, 72))
            for r in range(3):
                for c in range(2):
                    wx = x + w * bx + 8 + c * 16
                    wy = gy - h * bh + 10 + r * 18
                    if wy < gy - 12:
                        draw.rectangle([wx, wy, wx + 8, wy + 10], fill=(245, 200, 70))
        draw.ellipse([x + w * .8, y + 8, x + w * .8 + 28, y + 36], fill=(245, 190, 60))
    elif kind == "sea":
        draw.rectangle([x, y + h * .55, x + w, gy], fill=SEA)
        for i in range(4):
            yy = y + h * .62 + i * h * .1
            draw.line([x + 8, yy, x + w - 8, yy], fill=(140, 190, 235), width=2)
        draw.polygon([(x + w * .3, y + h * .62), (x + w * .72, y + h * .62),
                      (x + w * .64, y + h * .78), (x + w * .38, y + h * .78)], fill=(90, 52, 30))
        draw.rectangle([x + w * .44, y + h * .4, x + w * .6, y + h * .62], fill=(200, 60, 40))
        for dx in (.48, .56):
            draw.polygon([(x + w * dx, y + h * .4), (x + w * (dx + .03), y + h * .16),
                          (x + w * (dx + .06), y + h * .4)], fill=(240, 120, 40))
    elif kind == "parliament":
        draw.rectangle([x, gy - h * .22, x + w, gy], fill=(120, 170, 110))
        draw.polygon([(x + w * .15, y + h * .45), (x + w * .5, y + h * .18),
                      (x + w * .85, y + h * .45)], fill=(150, 118, 84))
        for i in range(5):
            cx = x + w * (.22 + i * .14)
            draw.rectangle([cx, y + h * .45, cx + 7, gy - h * .22], fill=(235, 228, 210))
        draw.rectangle([x + w * .15, gy - h * .3, x + w * .85, gy - h * .22], fill=(150, 118, 84))
    elif kind == "ship":
        draw.rectangle([x, y + h * .6, x + w, gy], fill=SEA)
        draw.polygon([(x + w * .12, y + h * .6), (x + w * .55, y + h * .6),
                      (x + w * .48, y + h * .8), (x + w * .2, y + h * .8)], fill=(240, 240, 240))
        draw.rectangle([x + w * .24, y + h * .38, x + w * .42, y + h * .6], fill=(220, 220, 220))
        draw.line([x + w * .5, y + h * .42, x + w * .92, y + h * .66], fill=(200, 230, 250), width=5)
        draw.line([x + w * .5, y + h * .5, x + w * .9, y + h * .74], fill=(200, 230, 250), width=4)
    elif kind == "eye":
        draw.rectangle([x, y, x + w, gy], fill=(28, 32, 52))
        for i in range(14):
            sx = x + (i * 37) % int(w - 10) + 5
            sy = y + (i * 23) % int(h - 14) + 6
            draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(240, 240, 220))
        cx, cy = x + w / 2, y + h / 2
        draw.ellipse([cx - w * .32, cy - h * .3, cx + w * .32, cy + h * .3],
                     outline=(240, 240, 240), width=3)
        draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=RED)
    elif kind == "beach":
        draw.rectangle([x, y + h * .5, x + w, gy], fill=SEA)
        draw.rectangle([x, gy - h * .18, x + w, gy], fill=SAND)
        draw.polygon([(x + w * .55, y + h * .52), (x + w * .66, y + h * .3),
                      (x + w * .7, y + h * .52)], fill=(70, 80, 95))
        draw.ellipse([x + w * .1, y + 8, x + w * .1 + 26, y + 34], fill=(245, 190, 60))
    else:
        draw.rectangle([x, gy - h * .3, x + w, gy], fill=(120, 170, 110))


# Rough continent blobs (x, y) in a 984x110 map box, dots for scenes 1-9.
CONTINENTS = [
    [(30, 18), (150, 8), (215, 30), (190, 62), (120, 78), (55, 60)],          # N America
    [(150, 72), (195, 68), (205, 100), (168, 108), (148, 92)],               # S America
    [(455, 14), (545, 10), (560, 38), (500, 48), (458, 36)],                 # Europe
    [(462, 52), (545, 48), (562, 82), (520, 106), (478, 92)],                # Africa
    [(565, 12), (800, 8), (905, 26), (880, 58), (700, 66), (580, 44)],       # Asia
    [(800, 74), (905, 70), (925, 96), (830, 104)],                           # Oceania
]
DOTS = {1: (650, 40), 2: (574, 52), 3: (615, 56), 4: (548, 28), 5: (470, 64),
        6: (845, 52), 7: (488, 24), 8: (564, 42), 9: (920, 92)}


def main():
    data = json.loads((HERE / "stories.json").read_text())
    stories = sorted(data["stories"], key=lambda s: s["n"])
    assert len(stories) == 40, len(stories)
    assert len({s["region"] for s in stories}) == 11
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)
    d.rectangle([12, 12, W - 13, H - 13], outline=INK, width=1)

    title = "THE WORLD IN ONE DAY"
    f = font(SERIF_B, 56)
    d.text(((W - d.textlength(title, font=f)) / 2, 20), title, font=f, fill=INK)
    d.line([24, 88, W - 24, 88], fill=RED, width=3)
    sub = "SUNDAY, 6 DECEMBER 2026  -  40 STORIES  -  11 REGIONS  -  SUNDAY'S NEWS, DATE-CHECKED"
    f = font(SANS_B, 15)
    d.text(((W - d.textlength(sub, font=f)) / 2, 96), sub, font=f, fill=INK)

    # Big-number strip
    x, bw = 24, (W - 48 - 4 * 8) / 5
    for i, bn in enumerate(data["big_numbers"]):
        bx = x + i * (bw + 8)
        d.rectangle([bx, 122, bx + bw, 168], fill=BOX, outline=INK, width=1)
        fv = font(SANS_B, 24)
        d.text((bx + (bw - d.textlength(bn["value"], font=fv)) / 2, 126),
               bn["value"], font=fv, fill=RED)
        fl = font(SANS, 10)
        for j, line in enumerate(wrap(d, bn["label"], fl, bw - 10)[:2]):
            d.text((bx + (bw - d.textlength(line, font=fl)) / 2, 154 + j * 0),
                   line, font=fl, fill=GREY) if j == 0 else None

    # Heroes
    heroes = [s for s in stories if s["role"] == "hero"]
    hw = (W - 48 - 2 * 12) / 3
    for i, s in enumerate(heroes):
        hx = 24 + i * (hw + 12)
        scene(d, s["scene"], hx, 178, hw, 116)
        fh = font(SANS_B, 16)
        lines = wrap(d, s["headline"], fh, hw)[:3]
        for j, line in enumerate(lines):
            d.text((hx, 300 + j * 19), line, font=fh, fill=INK)
        fw = font(SANS, 11)
        for j, line in enumerate(wrap(d, s["why"], fw, hw)[:2]):
            d.text((hx, 360 + j * 13), line, font=fw, fill=GREY)
        fm = font(SANS_B, 11)
        d.text((hx, 388), f"{s['n']}  -  {s['region'].upper()}  -  {s['source']}",
               font=fm, fill=RED)

    # Minis
    d.text((24, 410), "SCENES FROM THE DAY", font=font(SANS_B, 14), fill=INK)
    d.line([24, 430, W - 24, 430], fill=INK, width=1)
    minis = [s for s in stories if s["role"] == "mini"]
    mw = (W - 48 - 5 * 8) / 6
    for i, s in enumerate(minis):
        mx = 24 + i * (mw + 8)
        scene(d, s["scene"], mx, 436, mw, 52)
        fc = font(SANS_B, 10)
        for j, line in enumerate(wrap(d, s["headline"], fc, mw)[:4]):
            d.text((mx, 492 + j * 12), line, font=fc, fill=INK)
        d.text((mx, 542), f"{s['n']} - {s['source']}", font=font(SANS, 9), fill=RED)

    # Grid one-liners, two columns, source after an em dash
    d.text((24, 562), "AROUND THE WORLD - THE DAY IN BRIEF",
           font=font(SANS_B, 14), fill=INK)
    d.line([24, 582, W - 24, 582], fill=INK, width=1)
    grid = [s for s in stories if s["role"] == "grid"]
    fg = font(SANS, 12)
    fgb = font(SANS_B, 12)
    colw = (W - 48 - 16) / 2
    for i, s in enumerate(grid):
        col, row = divmod(i, 16)
        gx, gy = 24 + col * (colw + 16), 588 + row * 16
        num = f"{s['n']}."
        d.text((gx, gy), num, font=fgb, fill=RED)
        text = f"{s['headline']} ({s['source']})"
        if d.textlength(text, font=fg) > colw - 34:
            while d.textlength(text + "...", font=fg) > colw - 34 and len(text) > 20:
                text = text[:-1].rstrip()
            text = text + "..."
        d.text((gx + 30, gy), text, font=fg, fill=INK)

    # Map
    my = 852
    d.text((24, my), "WHERE IT HAPPENED", font=font(SANS_B, 14), fill=INK)
    d.line([24, my + 20, W - 24, my + 20], fill=INK, width=1)
    for poly in CONTINENTS:
        d.polygon([(24 + px, my + 24 + py * 0.62) for px, py in poly],
                  fill=LAND, outline=(120, 150, 175))
    for n, (px, py) in DOTS.items():
        cx, cy = 24 + px, my + 24 + py * 0.62
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED, outline=PAPER, width=2)
        fn = font(SANS_B, 11)
        d.text((cx - d.textlength(str(n), font=fn) / 2, cy - 7), str(n), font=fn, fill=(255, 255, 255))
    d.text((24, my + 96), "1-9: the day's drawn scenes, numbered as in the captions above.",
           font=font(SANS, 10), fill=GREY)

    # Date-check box
    by = 962
    d.rectangle([24, by, W - 24, H - 20], fill=CREAM, outline=INK, width=1)
    fd = font(SANS, 11)
    for j, line in enumerate(wrap(d, data["date_check"], fd, W - 64)[:3]):
        d.text((34, by + 6 + j * 13), line, font=fd, fill=INK)

    out = HERE / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(out, out.stat().st_size)


if __name__ == "__main__":
    main()
