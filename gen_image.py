#!/usr/bin/env python3
"""Generator: 'Friday 4 December 2026 - The World in One Day'.

Dense newspaper grid: masthead + Kim lead strip + US jobs strip + 6x6 grid
of 36 date-labelled story panels (38 stories total). All pictograms are
simple geometric drawings made with PIL primitives - no external assets.
Deterministic: fixed layout, fixed palette, no randomness, no network.
Output: entry.png (PNG mode P, 1024x1024, target < 50 KB).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---
PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (30, 58, 95)
NAVY_D = (18, 38, 66)
RED = (185, 28, 28)
RED_D = (140, 20, 20)
TEAL = (13, 110, 110)
GOLD = (176, 141, 44)
WHITE = (255, 255, 255)
PANEL = (255, 255, 255)
PANEL2 = (240, 234, 220)
GREY = (90, 90, 90)
FRI_BG = (185, 28, 28)
THU_BG = (30, 58, 95)
WED_BG = (90, 90, 90)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_c(d, cx, y, s, f, fill):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)


def wrap_lines(d, s, f, max_w):
    words = s.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


# --- pictograms: each draws inside box (x0,y0,x1,y1) in one accent color ---
def pic_train(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 4, y0 + 8, x1 - 4, y1 - 10], fill=c)
    d.rectangle([x0 + 8, y0 + 12, x0 + 22, y0 + 22], fill=RED_D)
    d.rectangle([x0 + 26, y0 + 12, x0 + 40, y0 + 22], fill=RED_D)
    d.rectangle([x0 + 2, y0 + 2, x0 + 12, y0 + 8], fill=GOLD)
    d.line([x0, y1 - 4, x1, y1 - 4], fill=INK, width=3)
    d.ellipse([x0 + 10, y1 - 9, x0 + 18, y1 - 1], fill=INK)
    d.ellipse([x0 + 30, y1 - 9, x0 + 38, y1 - 1], fill=INK)


def pic_chart(d, b, c):
    x0, y0, x1, y1 = b
    d.line([x0 + 2, y1 - 6, x1 - 2, y1 - 6], fill=INK, width=2)
    bars = [12, 20, 16, 28, 24, 34]
    bw = (x1 - x0 - 8) // 6
    for i, h in enumerate(bars):
        bx = x0 + 4 + i * bw
        d.rectangle([bx, y1 - 6 - h, bx + bw - 3, y1 - 6], fill=c)


def pic_dove(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 16, cy - 8, cx + 14, cy + 10], fill=c)
    d.ellipse([cx + 8, cy - 16, cx + 20, cy - 4], fill=c)
    d.polygon([(cx - 16, cy - 2), (cx - 34, cy - 14), (cx - 30, cy + 2)], fill=c)
    d.polygon([(cx - 2, cy - 8), (cx - 18, cy - 26), (cx + 6, cy - 12)], fill=c)
    d.ellipse([cx + 14, cy - 13, cx + 17, cy - 10], fill=INK)


def pic_blast(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    pts = []
    import math
    for i in range(12):
        a = math.pi * 2 * i / 12
        r = 20 if i % 2 == 0 else 9
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=c)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=GOLD)


def pic_thermo(d, b, c):
    x0, y0, x1, y1 = b
    cx = (x0 + x1) // 2
    d.rectangle([cx - 5, y0 + 2, cx + 5, y1 - 12], fill=c)
    d.ellipse([cx - 11, y1 - 20, cx + 11, y1 - 2], fill=c)
    d.ellipse([cx - 6, y1 - 15, cx + 6, y1 - 7], fill=WHITE)
    d.line([cx + 10, y0 + 6, cx + 16, y0 + 6], fill=INK, width=2)
    d.line([cx + 10, y0 + 14, cx + 16, y0 + 14], fill=INK, width=2)
    d.line([cx + 10, y0 + 22, cx + 16, y0 + 22], fill=INK, width=2)


def pic_chip(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], fill=c)
    d.rectangle([x0 + 15, y0 + 15, x1 - 15, y1 - 15], fill=WHITE)
    d.rectangle([x0 + 20, y0 + 20, x1 - 20, y1 - 20], fill=c)
    for i in range(3):
        px = x0 + 14 + i * 10
        d.line([px, y0 + 2, px, y0 + 8], fill=INK, width=2)
        d.line([px, y1 - 8, px, y1 - 2], fill=INK, width=2)
        py = y0 + 14 + i * 10
        d.line([x0 + 2, py, x0 + 8, py], fill=INK, width=2)
        d.line([x1 - 8, py, x1 - 2, py], fill=INK, width=2)


def pic_coin(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=c)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], outline=WHITE, width=2)
    d.text((cx - 4, cy - 10), "B", font=font(F_SANS, 18), fill=WHITE)


def pic_star(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    import math
    pts = []
    for i in range(10):
        a = math.pi * 2 * i / 10 - math.pi / 2
        r = 20 if i % 2 == 0 else 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=c)


def pic_medal(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 4
    d.polygon([(cx - 8, y0 + 2), (cx + 8, y0 + 2), (cx + 3, cy - 6), (cx - 3, cy - 6)], fill=RED)
    d.ellipse([cx - 14, cy - 10, cx + 14, cy + 16], fill=c)
    d.ellipse([cx - 8, cy - 4, cx + 8, cy + 10], outline=WHITE, width=2)


def pic_gavel(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 6, y0 + 6, x1 - 6, y0 + 16], fill=c)
    d.line([x0 + 22, y0 + 16, x1 - 14, y1 - 8], fill=INK, width=4)
    d.line([x0 + 8, y1 - 6, x1 - 8, y1 - 6], fill=INK, width=3)


def pic_flag(d, b, c):
    x0, y0, x1, y1 = b
    d.line([x0 + 8, y0 + 2, x0 + 8, y1 - 2], fill=INK, width=3)
    d.polygon([(x0 + 8, y0 + 4), (x1 - 4, y0 + 10), (x0 + 8, y0 + 18)], fill=c)
    d.rectangle([x0 + 4, y1 - 4, x0 + 12, y1 - 2], fill=INK)


def pic_wheat(d, b, c):
    x0, y0, x1, y1 = b
    cx = (x0 + x1) // 2
    d.line([cx, y0 + 4, cx, y1 - 2], fill=INK, width=2)
    for i in range(3):
        y = y0 + 6 + i * 9
        d.ellipse([cx - 12, y, cx - 2, y + 7], fill=c)
        d.ellipse([cx + 2, y, cx + 12, y + 7], fill=c)
    d.ellipse([cx - 4, y0 + 2, cx + 4, y0 + 10], fill=c)


def pic_tent(d, b, c):
    x0, y0, x1, y1 = b
    d.polygon([(x0 + 4, y1 - 4), ((x0 + x1) // 2, y0 + 4), (x1 - 4, y1 - 4)], fill=c)
    d.polygon([((x0 + x1) // 2 - 7, y1 - 4), ((x0 + x1) // 2, y0 + 16), ((x0 + x1) // 2 + 7, y1 - 4)], fill=INK)


def pic_building(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 6, y0 + 10, x1 - 6, y1 - 4], fill=c)
    d.polygon([(x0 + 2, y0 + 10), ((x0 + x1) // 2, y0), (x1 - 2, y0 + 10)], fill=c)
    for r in range(2):
        for col in range(3):
            d.rectangle([x0 + 12 + col * 10, y0 + 18 + r * 10, x0 + 18 + col * 10, y0 + 24 + r * 10], fill=WHITE)


def pic_knight(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.polygon([(cx - 12, y1 - 4), (cx - 10, cy - 2), (cx - 2, cy - 14), (cx + 6, cy - 18), (cx + 12, cy - 10), (cx + 10, y1 - 4)], fill=c)
    d.rectangle([cx - 16, y1 - 8, cx + 16, y1 - 2], fill=INK)
    d.ellipse([cx + 4, cy - 14, cx + 7, cy - 11], fill=WHITE)


def pic_quake(d, b, c):
    x0, y0, x1, y1 = b
    cy = (y0 + y1) // 2
    pts = [(x0 + 2, cy), (x0 + 10, cy - 12), (x0 + 16, cy + 10), (x0 + 24, cy - 16), (x0 + 30, cy + 8), (x0 + 38, cy - 6), (x1 - 2, cy)]
    d.line(pts, fill=c, width=3, joint="curve")
    d.line([x0 + 4, y1 - 4, x1 - 4, y1 - 4], fill=INK, width=2)


def pic_drop(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 3
    d.polygon([(cx, y0 + 2), (cx + 14, cy), (cx + 14, cy + 6), (cx - 14, cy + 6), (cx - 14, cy)], fill=c)
    d.ellipse([cx - 14, cy - 2, cx + 14, cy + 16], fill=c)


def pic_book(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 6, y0 + 8, x1 - 6, y1 - 8], fill=c)
    d.rectangle([x0 + 10, y0 + 12, x1 - 10, y1 - 12], fill=WHITE)
    d.line([x0 + 14, y0 + 18, x1 - 14, y0 + 18], fill=c, width=2)
    d.line([x0 + 14, y0 + 24, x1 - 14, y0 + 24], fill=c, width=2)
    d.line([x0 + 14, y0 + 30, x1 - 20, y0 + 30], fill=c, width=2)


def pic_skyline(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 4, y0 + 16, x0 + 16, y1 - 4], fill=c)
    d.rectangle([x0 + 18, y0 + 6, x0 + 32, y1 - 4], fill=c)
    d.rectangle([x0 + 34, y0 + 20, x1 - 4, y1 - 4], fill=c)
    d.line([x0 + 2, y1 - 4, x1 - 2, y1 - 4], fill=INK, width=2)


def pic_handshake(d, b, c):
    x0, y0, x1, y1 = b
    cy = (y0 + y1) // 2
    d.polygon([(x0 + 4, cy - 8), (x0 + 20, cy + 2), (x0 + 4, cy + 10)], fill=c)
    d.polygon([(x1 - 4, cy - 8), (x1 - 20, cy + 2), (x1 - 4, cy + 10)], fill=c)
    d.ellipse([(x0 + x1) // 2 - 8, cy - 6, (x0 + x1) // 2 + 8, cy + 8], fill=c)


def pic_cube(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 8, y0 + 6, x1 - 8, y1 - 6], fill=c)
    d.line([x0 + 8, y0 + 16, x1 - 8, y0 + 16], fill=WHITE, width=2)
    d.line([x0 + 8, y0 + 26, x1 - 8, y0 + 26], fill=WHITE, width=2)
    d.line([x0 + 18, y0 + 6, x0 + 18, y1 - 6], fill=WHITE, width=2)
    d.line([x0 + 28, y0 + 6, x0 + 28, y1 - 6], fill=WHITE, width=2)


def pic_note(d, b, c):
    x0, y0, x1, y1 = b
    d.ellipse([x0 + 8, y1 - 14, x0 + 20, y1 - 4], fill=c)
    d.line([x0 + 19, y1 - 10, x0 + 19, y0 + 6], fill=c, width=3)
    d.line([x0 + 19, y0 + 6, x0 + 34, y0 + 12], fill=c, width=3)
    d.line([x0 + 34, y0 + 12, x0 + 34, y1 - 12], fill=c, width=3)
    d.ellipse([x0 + 24, y1 - 16, x0 + 36, y1 - 6], fill=c)


def pic_dollar(d, b, c):
    x0, y0, x1, y1 = b
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=c)
    d.text((cx - 5, cy - 11), "$", font=font(F_SANS, 20), fill=WHITE)


def pic_missile(d, b, c):
    x0, y0, x1, y1 = b
    d.polygon([(x0 + 6, y1 - 8), (x0 + 20, y0 + 4), (x0 + 34, y1 - 8)], fill=c)
    d.rectangle([x0 + 16, y0 + 12, x0 + 24, y1 - 10], fill=c)
    d.polygon([(x0 + 16, y1 - 10), (x0 + 8, y1 - 2), (x0 + 16, y1 - 4)], fill=c)
    d.polygon([(x0 + 24, y1 - 10), (x0 + 32, y1 - 2), (x0 + 24, y1 - 4)], fill=c)


def pic_shield(d, b, c):
    x0, y0, x1, y1 = b
    cx = (x0 + x1) // 2
    d.polygon([(cx - 16, y0 + 4), (cx + 16, y0 + 4), (cx + 16, y0 + 16), (cx, y1 - 2), (cx - 16, y0 + 16)], fill=c)
    d.text((cx - 5, y0 + 10), "!", font=font(F_SANS, 18), fill=WHITE)


def pic_scales(d, b, c):
    x0, y0, x1, y1 = b
    cx = (x0 + x1) // 2
    d.line([cx, y0 + 2, cx, y1 - 6], fill=INK, width=3)
    d.line([x0 + 6, y0 + 8, x1 - 6, y0 + 8], fill=INK, width=3)
    d.polygon([(x0 + 2, y0 + 22), (x0 + 14, y0 + 22), (x0 + 8, y0 + 8)], fill=c)
    d.polygon([(x1 - 14, y0 + 22), (x1 - 2, y0 + 22), (x1 - 8, y0 + 8)], fill=c)
    d.line([x0 + 8, y1 - 4, x1 - 8, y1 - 4], fill=INK, width=3)


def pic_robot(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 10, y0 + 10, x1 - 10, y1 - 8], fill=c)
    d.ellipse([x0 + 16, y0 + 16, x0 + 22, y0 + 22], fill=WHITE)
    d.ellipse([x1 - 22, y0 + 16, x1 - 16, y0 + 22], fill=WHITE)
    d.line([x0 + 16, y1 - 14, x1 - 16, y1 - 14], fill=WHITE, width=2)
    d.line([(x0 + x1) // 2, y0 + 2, (x0 + x1) // 2, y0 + 10], fill=INK, width=2)
    d.ellipse([(x0 + x1) // 2 - 3, y0 - 1, (x0 + x1) // 2 + 3, y0 + 5], fill=RED)


def pic_fist(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 10, y0 + 12, x1 - 10, y1 - 10], fill=c)
    for i in range(4):
        d.rectangle([x0 + 11 + i * 7, y0 + 4, x0 + 16 + i * 7, y0 + 13], fill=c)
    d.rectangle([x0 + 10, y1 - 16, x0 + 20, y1 - 8], fill=c)


def pic_scissors(d, b, c):
    x0, y0, x1, y1 = b
    d.line([x0 + 6, y0 + 6, x1 - 6, y1 - 6], fill=c, width=3)
    d.line([x0 + 6, y1 - 6, x1 - 6, y0 + 6], fill=c, width=3)
    d.ellipse([x0 + 2, y0 + 2, x0 + 12, y0 + 12], outline=c, width=2)
    d.ellipse([x0 + 2, y1 - 12, x0 + 12, y1 - 2], outline=c, width=2)


def pic_phone(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 12, y0 + 2, x1 - 12, y1 - 2], fill=c)
    d.rectangle([x0 + 15, y0 + 6, x1 - 15, y1 - 8], fill=WHITE)
    d.line([x0 + 18, y0 + 12, x1 - 18, y0 + 12], fill=c, width=2)
    d.line([x0 + 18, y0 + 18, x1 - 18, y0 + 18], fill=c, width=2)


def pic_torch(d, b, c):
    x0, y0, x1, y1 = b
    cx = (x0 + x1) // 2
    d.polygon([(cx - 8, y0 + 12), (cx, y0), (cx + 8, y0 + 12)], fill=GOLD)
    d.rectangle([cx - 10, y0 + 12, cx + 10, y0 + 18], fill=c)
    d.rectangle([cx - 3, y0 + 18, cx + 3, y1 - 2], fill=INK)


def pic_plane(d, b, c):
    x0, y0, x1, y1 = b
    cy = (y0 + y1) // 2
    d.polygon([(x0 + 2, cy), (x0 + 16, cy - 6), (x1 - 6, cy - 4), (x1 - 2, cy), (x1 - 6, cy + 4), (x0 + 16, cy + 6)], fill=c)
    d.polygon([(x0 + 18, cy - 4), (x0 + 26, cy - 14), (x0 + 30, cy - 4)], fill=c)
    d.polygon([(x0 + 18, cy + 4), (x0 + 26, cy + 14), (x0 + 30, cy + 4)], fill=c)


def pic_home(d, b, c):
    x0, y0, x1, y1 = b
    d.polygon([(x0 + 2, y0 + 18), ((x0 + x1) // 2, y0 + 4), (x1 - 2, y0 + 18)], fill=c)
    d.rectangle([x0 + 8, y0 + 18, x1 - 8, y1 - 4], fill=c)
    d.rectangle([(x0 + x1) // 2 - 5, y1 - 16, (x0 + x1) // 2 + 5, y1 - 4], fill=WHITE)


def pic_court(d, b, c):
    x0, y0, x1, y1 = b
    d.rectangle([x0 + 4, y0 + 8, x1 - 4, y0 + 14], fill=c)
    for i in range(3):
        d.line([x0 + 10 + i * 12, y0 + 14, x0 + 10 + i * 12, y1 - 8], fill=c, width=3)
    d.line([x0 + 4, y1 - 8, x1 - 4, y1 - 8], fill=INK, width=3)


PICS = {
    "train": pic_train, "chart": pic_chart, "dove": pic_dove, "blast": pic_blast,
    "thermo": pic_thermo, "chip": pic_chip, "coin": pic_coin, "star": pic_star,
    "medal": pic_medal, "gavel": pic_gavel, "flag": pic_flag, "wheat": pic_wheat,
    "tent": pic_tent, "building": pic_building, "knight": pic_knight,
    "quake": pic_quake, "drop": pic_drop, "book": pic_book, "skyline": pic_skyline,
    "handshake": pic_handshake, "cube": pic_cube, "note": pic_note,
    "dollar": pic_dollar, "missile": pic_missile, "shield": pic_shield,
    "scales": pic_scales, "robot": pic_robot, "fist": pic_fist,
    "scissors": pic_scissors, "phone": pic_phone, "torch": pic_torch,
    "plane": pic_plane, "home": pic_home, "court": pic_court,
}

# (lines, day, pictogram, accent)
PANELS = [
    (["KYIV MOURNS", "MALL VICTIMS", "TODAY"], "FRI", "dove", NAVY),
    (["PSOE PICKS", "CARETAKER", "LEADERSHIP"], "FRI", "flag", RED),
    (["KYIV MALL HIT", "4 KILLED"], "THU", "blast", RED),
    (["STRONGEST", "EL NIÑO ON", "RECORD"], "THU", "thermo", (200, 90, 20)),
    (["NVIDIA CEO", "GRILLED BY", "SENATE"], "THU", "chip", TEAL),
    (["BITCOIN", "CRASHES 14%"], "THU", "coin", (200, 140, 20)),
    (["TRUMP: NOBEL", "'POLITICAL'"], "THU", "star", GOLD),
    (["NOBEL PEACE", "CHAIR OUSTED"], "WED", "medal", NAVY),
    (["SANCHEZ", "GRAFT PROBE"], "THU", "gavel", NAVY),
    (["UAE QUITS", "SUDAN QUAD"], "THU", "flag", TEAL),
    (["UN SEEKS $2.8BN", "TO FIGHT HUNGER"], "THU", "wheat", GOLD),
    (["GAZA STORM", "FLOODS 20,000", "TENTS"], "THU", "tent", (60, 110, 180)),
    (["INDIA PASSES", "WOMEN'S", "RESERVATION"], "THU", "building", (200, 90, 20)),
    (["GUKESH DRAWS", "GAME 7"], "THU", "knight", INK),
    (["TURKEY QUAKE", "5.5 IN ÇORUM"], "THU", "quake", RED),
    (["NEPAL FLOOD", "TOLL 5,366"], "THU", "drop", (60, 110, 180)),
    (["ADB OKAYS $350M", "FOR BANGLADESH"], "THU", "book", TEAL),
    (["KATHMANDU", "VISION 2040"], "THU", "skyline", NAVY),
    (["SWEDEN SIGNALS", "DEEPER INDIA", "TIES"], "THU", "handshake", TEAL),
    (["FORT HOOD", "EXECUTION SET", "SATURDAY"], "THU", "scales", INK),
    (["ROBOT SOLVES", "RUBIK'S IN", "0.081 SEC"], "THU", "cube", (200, 90, 20)),
    (["BAD BUNNY", "TOPS SPOTIFY", "~20BN STREAMS"], "THU", "note", (160, 40, 140)),
    (["BILLIONAIRES", "TOP 3,000"], "THU", "dollar", GOLD),
    (["BERLIN PLEDGES", "MORE MISSILES"], "THU", "missile", NAVY),
    (["US SECURITY", "ALERT FOR", "KUWAIT"], "THU", "shield", RED),
    (["SYRIA COMMANDER", "EXTRADITED"], "THU", "plane", NAVY),
    (["CHINA CURBS", "HUMANOID", "ROBOTS"], "THU", "robot", TEAL),
    (["POLAND: HONOUR", "NATO DUTIES"], "THU", "shield", NAVY),
    (["HEZBOLLAH", "PROTEST SPARKS", "TENSION"], "THU", "fist", RED),
    (["US JOB CUTS", "HIT 4-YEAR HIGH"], "THU", "scissors", INK),
    (["FLIPKART NAMES", "NEW CEO"], "THU", "phone", TEAL),
    (["NARANG TO", "LEAD IOA"], "THU", "torch", GOLD),
    (["TRUMP BACKS", "SYRIA AID"], "THU", "flag", NAVY),
    (["PARAGUAY EX-FIRST", "LADY CHARGED"], "THU", "scales", NAVY),
    (["HASINA PLANS", "RETURN"], "THU", "home", TEAL),
    (["DUTERTE TRIAL", "DAY 3"], "THU", "court", NAVY),
]

DAY_BG = {"FRI": FRI_BG, "THU": THU_BG, "WED": WED_BG}


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([8, 8, 1016, 120], fill=NAVY_D)
    d.rectangle([8, 8, 1016, 120], outline=GOLD, width=2)
    text_c(d, 512, 18, "FRIDAY 4 DECEMBER 2026", font(F_SERIF, 46), WHITE)
    text_c(d, 512, 74, "THE WORLD IN ONE DAY  -  38 AUDITED, DATE-CHECKED STORIES",
           font(F_SANS, 19), (255, 214, 130))
    text_c(d, 512, 100, "EVERY STORY HAPPENED, WAS FIRST REPORTED, OR IS HAPPENING TODAY  -  FRI = TODAY, THU = YESTERDAY",
           font(F_SANS_R, 12), (200, 210, 225))

    # ---- lead strip: Kim home today ----
    d.rectangle([8, 128, 1016, 236], fill=RED_D)
    d.rectangle([8, 128, 1016, 236], outline=INK, width=2)
    pic_train(d, (24, 148, 124, 216), WHITE)
    d.text((140, 140), "KIM HOME TODAY", font=font(F_SERIF, 36), fill=WHITE)
    d.text((140, 184), "First North Korean state visit to China in 40 years - Kim returns to",
           font=font(F_SANS, 17), fill=(255, 225, 220))
    d.text((140, 206), "Pyongyang by armoured train after talks with Xi Jinping in Beijing.",
           font=font(F_SANS, 17), fill=(255, 225, 220))
    d.rectangle([880, 140, 1000, 166], fill=WHITE)
    d.text((908, 144), "FRI", font=font(F_SANS, 18), fill=RED_D)

    # ---- jobs strip ----
    d.rectangle([8, 244, 1016, 304], fill=TEAL)
    d.rectangle([8, 244, 1016, 304], outline=INK, width=2)
    pic_chart(d, (24, 256, 84, 296), WHITE)
    d.text((100, 256), "US JOBS REPORT OUT TODAY", font=font(F_SERIF, 26), fill=WHITE)
    d.text((100, 284), "90,000 new jobs expected  -  jobless rate 4.1%  -  last report before the Fed meets 9 Dec",
           font=font(F_SANS, 15), fill=(220, 245, 245))
    d.rectangle([880, 258, 1000, 284], fill=WHITE)
    d.text((908, 262), "FRI", font=font(F_SANS, 18), fill=TEAL)

    # ---- grid 6x6 ----
    gx, gy = 8, 312
    cw, ch, gapx, gapy = 164, 112, 4, 6
    f_label = font(F_SANS, 14)
    f_day = font(F_SANS, 11)
    for i, (lines, day, pic, accent) in enumerate(PANELS):
        r, c = divmod(i, 6)
        x0 = gx + c * (cw + gapx)
        y0 = gy + r * (ch + gapy)
        bg = PANEL if (r + c) % 2 == 0 else PANEL2
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=bg, outline=(120, 110, 90), width=1)
        d.rectangle([x0, y0, x0 + cw, y0 + 5], fill=accent)
        # day badge top-right
        bw = 30
        d.rectangle([x0 + cw - bw, y0 + 8, x0 + cw - 2, y0 + 24], fill=DAY_BG[day])
        d.text((x0 + cw - bw + 4, y0 + 9), day, font=f_day, fill=WHITE)
        # pictogram centred upper area
        PICS[pic](d, (x0 + (cw - 44) // 2, y0 + 10, x0 + (cw + 44) // 2, y0 + 50), accent)
        # label lines
        ly = y0 + 56
        for ln in lines:
            text_c(d, x0 + cw // 2, ly, ln, f_label, INK)
            ly += 17

    # footer strip
    d.text((512, 1010 - 6), "", font=font(F_SANS, 10), fill=GREY)

    # ---- quantize to indexed palette, save ----
    p = img.convert("P", palette=Image.ADAPTIVE, colors=128)
    p.save(OUT, optimize=True)
    return OUT


if __name__ == "__main__":
    path = build()
    print("wrote", path, os.path.getsize(path), "bytes")
