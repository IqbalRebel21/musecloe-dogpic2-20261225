#!/usr/bin/env python3
"""BLAME THE CAT. — one funny picture for the guilty-dog Christmas contest.

A huge dog, gravy still on its chin and cranberry on its paw, points at a
spotless, unimpressed cat while the ruined Christmas dinner sits between
them: a picked-clean turkey carcass, a tipped gravy boat, spilled
cranberry sauce and a trail of paw prints across the white tablecloth
leading straight back to the dog.

Everything is drawn programmatically with Pillow at 2x and downscaled to
1024x1024, so the output is deterministic and the caption stays crisp.
Writes /output/entry.png (or ./output/entry.png when /output is absent).
"""

import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter, ImageFont

S = 2  # supersampling factor; all coordinates below are in 1024-space
W = H = 1024

# --- palette -------------------------------------------------------------
WALL = (23, 63, 53)
WALL_DARK = (16, 47, 40)
FLOOR = (107, 63, 38)
FLOOR_LINE = (88, 50, 30)
RUG = (150, 34, 40)
RUG_RING = (196, 141, 74)
CREAM = (255, 243, 214)
CLOTH = (252, 248, 238)
CLOTH_SHADE = (232, 222, 200)
DOG = (196, 128, 62)
DOG_DARK = (150, 90, 40)
DOG_LIGHT = (255, 228, 178)
INK = (43, 30, 24)
RED = (196, 38, 44)
RED_DARK = (150, 26, 34)
GOLD = (238, 178, 62)
GREEN = (46, 125, 72)
GREEN_DARK = (32, 94, 54)
GRAVY = (122, 74, 34)
CRANBERRY = (168, 24, 52)
BONE = (250, 240, 216)
CAT = (74, 78, 92)
CAT_LIGHT = (210, 214, 226)
PEA = (96, 168, 74)


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


class Canvas:
    """Thin wrapper so every helper speaks 1024-space coordinates."""

    def __init__(self):
        self.img = Image.new("RGB", (W * S, H * S), WALL)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def ellipse(self, x0, y0, x1, y1, fill, outline=None, width=1):
        self.d.ellipse(box(x0, y0, x1, y1), fill=fill, outline=outline,
                       width=sc(width))

    def circle(self, cx, cy, r, fill, outline=None, width=1):
        self.ellipse(cx - r, cy - r, cx + r, cy + r, fill, outline, width)

    def poly(self, seq, fill, outline=None, width=1):
        self.d.polygon(pts(seq), fill=fill, outline=outline, width=sc(width))

    def rrect(self, x0, y0, x1, y1, r, fill, outline=None, width=1):
        self.d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), fill=fill,
                                 outline=outline, width=sc(width))

    def line(self, seq, fill, width=4):
        self.d.line(pts(seq), fill=fill, width=sc(width), joint="curve")
        for x, y in (seq[0], seq[-1]):  # round caps
            self.circle(x, y, width / 2, fill)

    def arc(self, x0, y0, x1, y1, start, end, fill, width=4):
        self.d.arc(box(x0, y0, x1, y1), start, end, fill=fill, width=sc(width))

    def pieslice(self, x0, y0, x1, y1, start, end, fill, outline=None, width=1):
        self.d.pieslice(box(x0, y0, x1, y1), start, end, fill=fill,
                        outline=outline, width=sc(width))


# --- room ----------------------------------------------------------------

def draw_room(c):
    c.d.rectangle(box(0, 0, W, 712), fill=WALL)
    # soft radial glow behind the dog (drawn on its own layer, blurred)
    glow = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse(box(-160, 40, 760, 820), fill=(255, 214, 130, 52))
    glow = glow.filter(ImageFilter.GaussianBlur(sc(60)))
    c.img.paste(Image.alpha_composite(c.img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    c.d = ImageDraw.Draw(c.img, "RGBA")

    # wainscot line + floor
    c.d.rectangle(box(0, 690, W, 716), fill=WALL_DARK)
    c.d.rectangle(box(0, 716, W, H), fill=FLOOR)
    for i, y in enumerate(range(752, H, 46)):
        c.line([(0, y), (W, y - 14)], FLOOR_LINE, 3)
    for x in range(60, W, 190):
        c.line([(x, 716), (x - 70, H)], FLOOR_LINE, 3)
    # rug
    c.ellipse(30, 792, 760, 1006, RUG)
    c.ellipse(66, 812, 724, 986, None, RUG_RING, 5)
    c.ellipse(120, 838, 670, 962, None, RUG_RING, 3)

    # garland swags with baubles and lights across the top
    rng = random.Random(25)
    for cx in (170, 512, 854):
        for t in range(0, 101, 4):
            a = math.pi * t / 100
            x = cx - 190 + 380 * t / 100
            y = 6 + 92 * math.sin(a)
            c.circle(x, y, 21, GREEN_DARK)
            c.circle(x - 6, y - 7, 13, GREEN)
        for t in range(6, 100, 11):
            a = math.pi * t / 100
            x = cx - 190 + 380 * t / 100
            y = 26 + 92 * math.sin(a)
            col = [RED, GOLD, (240, 240, 250)][rng.randrange(3)]
            c.circle(x, y, 11, col)
            c.circle(x - 4, y - 4, 3.5, (255, 255, 255))
    # framed picture of a (then intact) turkey on the wall, tilted
    c.poly([(596, 128), (760, 112), (772, 252), (608, 268)], GOLD)
    c.poly([(610, 140), (748, 126), (758, 240), (620, 254)], (250, 240, 216))
    c.ellipse(632, 214, 740, 244, (226, 232, 238), (170, 180, 190), 3)
    c.ellipse(648, 162, 726, 228, (176, 104, 52))          # roast turkey
    c.ellipse(664, 150, 710, 198, (205, 132, 68))
    c.line([(662, 178), (640, 150)], (150, 84, 40), 17)    # drumsticks up
    c.line([(712, 178), (734, 150)], (150, 84, 40), 17)
    c.circle(636, 144, 10, BONE)
    c.circle(738, 144, 10, BONE)
    c.circle(648, 146, 8, BONE)
    c.circle(726, 146, 8, BONE)


# --- the ruined dinner ---------------------------------------------------

def paw_print(c, cx, cy, size, angle, colour):
    """One sauce paw print, rotated by angle degrees."""
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)

    def rot(dx, dy):
        return cx + dx * ca - dy * sa, cy + dx * sa + dy * ca

    px, py = rot(0, size * 0.34)
    c.ellipse(px - size * 0.52, py - size * 0.4, px + size * 0.52,
              py + size * 0.4, colour)
    for dx, dy in ((-0.62, -0.34), (-0.22, -0.62), (0.22, -0.62), (0.62, -0.34)):
        px, py = rot(dx * size, dy * size)
        c.ellipse(px - size * 0.2, py - size * 0.27, px + size * 0.2,
                  py + size * 0.27, colour)


def splat(c, cx, cy, r, colour, seed):
    rng = random.Random(seed)
    blob = []
    for i in range(14):
        a = 2 * math.pi * i / 14
        rr = r * rng.uniform(0.55, 1.15)
        blob.append((cx + rr * math.cos(a), cy + rr * 0.55 * math.sin(a)))
    c.poly(blob, colour)
    for _ in range(9):
        a = rng.uniform(0, 2 * math.pi)
        dist = r * rng.uniform(1.15, 1.9)
        c.circle(cx + dist * math.cos(a), cy + dist * 0.55 * math.sin(a),
                 rng.uniform(3, 8), colour)


def draw_table(c):
    # chair back behind the far end, where the cat sits in judgement
    c.rrect(812, 238, 972, 520, 26, (92, 56, 34))
    c.rrect(836, 262, 948, 496, 18, (116, 72, 44))
    # tablecloth: top surface then hanging front
    c.poly([(492, 512), (1024, 452), (1024, 648), (540, 736)], CLOTH)
    c.poly([(540, 736), (1024, 648), (1024, 856), (566, 896)], CLOTH_SHADE)
    for x in range(620, 1010, 78):  # cloth folds
        c.line([(x, 712 - (x - 540) * 0.18), (x + 8, 862 - (x - 540) * 0.08)],
               (214, 200, 172), 5)
    c.line([(492, 512), (1024, 452)], (214, 200, 172), 4)
    c.poly([(742, 700), (848, 684), (858, 872), (756, 884)], RED)
    c.poly([(742, 700), (848, 684), (852, 724), (748, 738)], RED_DARK)
    for hx, hy in ((796, 790), (770, 830), (826, 828)):
        c.circle(hx - 13, hy, 13, GREEN)
        c.circle(hx + 13, hy, 13, GREEN_DARK)
        c.circle(hx, hy - 8, 9, RED)
        c.circle(hx - 3, hy - 11, 3, (255, 255, 255))

    # untouched place settings at the far end (the humans never ate)
    for cx, cy in ((918, 540), (806, 492)):
        c.ellipse(cx - 58, cy - 20, cx + 58, cy + 20, (255, 255, 255),
                  (196, 186, 164), 3)
        c.ellipse(cx - 38, cy - 12, cx + 38, cy + 12, None, (214, 204, 182), 3)
    # Brussels sprouts + peas escaped across the cloth
    rng = random.Random(7)
    for _ in range(26):
        x = rng.uniform(560, 990)
        y = rng.uniform(500, 690)
        c.circle(x, y, rng.uniform(5, 9), PEA)
    for x, y in ((596, 668), (880, 624), (964, 586)):
        c.circle(x, y, 15, GREEN)
        c.arc(x - 15, y - 15, x + 15, y + 15, 200, 340, GREEN_DARK, 4)

    # the turkey: a picked-clean carcass on its platter
    c.ellipse(600, 512, 868, 626, (214, 222, 230), (150, 162, 174), 5)
    c.ellipse(626, 526, 842, 610, (240, 244, 248))
    # browned skin remnants clinging to the carcass
    c.ellipse(648, 520, 756, 584, (176, 104, 52))
    c.ellipse(724, 512, 826, 576, (190, 116, 58))
    # ribcage arcs, outlined so they read on the white cloth
    for i in range(5):
        x = 678 + i * 28
        c.arc(x - 38, 486 - i * 2, x + 38, 600, 180, 360, (150, 124, 88), 17)
        c.arc(x - 38, 486 - i * 2, x + 38, 600, 180, 360, BONE, 11)
    c.line([(652, 544), (820, 544)], (150, 124, 88), 19)  # spine
    c.line([(652, 544), (820, 544)], BONE, 13)
    # drumstick bones sticking up, gnawed clean
    for x, tilt in ((668, -30), (806, 30)):
        c.line([(x, 540), (x + tilt, 458)], (150, 124, 88), 21)
        c.line([(x, 540), (x + tilt, 458)], BONE, 15)
        c.circle(x + tilt - 12, 452, 15, BONE)
        c.circle(x + tilt + 12, 452, 15, BONE)
    # one last scrap of meat nobody could reach
    c.ellipse(716, 552, 768, 584, (150, 84, 40))

    # tipped gravy boat + gravy lake
    splat(c, 640, 648, 74, GRAVY, seed=3)
    c.poly([(586, 606), (668, 588), (684, 630), (606, 652)], (240, 244, 248),
           (170, 180, 190), 4)
    c.ellipse(600, 596, 660, 622, GRAVY)
    c.arc(652, 588, 706, 640, -70, 90, (170, 180, 190), 8)  # handle

    # cranberry sauce splatter + the paw-print trail to the dog
    splat(c, 852, 640, 52, CRANBERRY, seed=9)
    c.ellipse(826, 600, 892, 632, (240, 244, 248), (170, 180, 190), 4)
    c.ellipse(838, 606, 880, 624, CRANBERRY)
    for i, (x, y) in enumerate(((806, 668), (724, 694), (640, 716),
                                (562, 742))):
        paw_print(c, x, y, 30 - i * 2, -24, CRANBERRY if i % 2 else GRAVY)

    # fallen candle, still smoking; tipped glass; pulled cracker
    c.poly([(902, 656), (968, 640), (974, 662), (908, 678)], RED)
    c.line([(970, 650), (984, 644)], INK, 4)
    c.arc(946, 584, 992, 648, 250, 60, (190, 190, 198), 5)  # smoke curl
    c.poly([(566, 560), (612, 544), (624, 576), (580, 592)],
           (210, 228, 238, 170), (170, 190, 200), 3)
    splat(c, 566, 600, 30, (150, 30, 60), seed=5)


def draw_cat(c):
    """Spotless, halo-polished, deeply unimpressed."""
    cx, cy = 892, 372
    c.ellipse(cx - 58, cy + 40, cx + 58, cy + 150, CAT)          # body
    c.ellipse(cx - 30, cy + 74, cx + 30, cy + 148, CAT_LIGHT)   # chest
    c.poly([(cx - 52, cy - 34), (cx - 58, cy - 96), (cx - 12, cy - 58)], CAT)
    c.poly([(cx + 52, cy - 34), (cx + 58, cy - 96), (cx + 12, cy - 58)], CAT)
    c.poly([(cx - 46, cy - 48), (cx - 49, cy - 82), (cx - 22, cy - 56)],
           (244, 170, 180))
    c.poly([(cx + 46, cy - 48), (cx + 49, cy - 82), (cx + 22, cy - 56)],
           (244, 170, 180))
    c.circle(cx, cy, 58, CAT)                                    # head
    # half-lidded glare aimed back at the dog
    for dx in (-24, 24):
        c.ellipse(cx + dx - 15, cy - 16, cx + dx + 15, cy + 10,
                   (250, 214, 110))
        c.ellipse(cx + dx - 9, cy - 12, cx + dx - 1, cy + 8, INK)
        c.pieslice(cx + dx - 16, cy - 18, cx + dx + 16, cy + 12, 180, 360, CAT)
    c.poly([(cx - 7, cy + 16), (cx + 7, cy + 16), (cx, cy + 25)],
           (244, 140, 160))
    c.line([(cx - 14, cy + 38), (cx, cy + 31), (cx + 14, cy + 38)], INK, 4)
    for sgn in (-1, 1):                                          # whiskers
        for dy in (14, 24, 34):
            c.line([(cx + sgn * 30, cy + dy),
                    (cx + sgn * 78, cy + dy - 6)], (230, 232, 240), 3)
    c.ellipse(cx - 52, cy + 128, cx - 6, cy + 154, CAT)          # paws, clean
    c.ellipse(cx + 6, cy + 128, cx + 52, cy + 154, CAT)
    # a halo it definitely did not earn
    c.ellipse(cx - 40, cy - 128, cx + 40, cy - 104, None, GOLD, 8)


# --- the culprit ---------------------------------------------------------

def draw_dog(c):
    # tail, wagging hard enough to blur (it is not sorry)
    c.line([(146, 820), (78, 740), (72, 656)], DOG_DARK, 44)
    c.circle(72, 648, 27, DOG_LIGHT)
    for r in (44, 70):
        c.arc(72 - r, 648 - r, 72 + r, 648 + r, 205, 285, CREAM, 7)
    # sitting body
    c.ellipse(96, 512, 512, 918, DOG)
    c.ellipse(196, 580, 430, 912, DOG_LIGHT)                     # belly
    # hind paws splayed at the base, one in the cranberry
    c.ellipse(88, 842, 238, 916, DOG)
    c.ellipse(392, 842, 542, 916, DOG)
    for x in (140, 182, 444, 486):
        c.line([(x, 862), (x, 900)], DOG_DARK, 6)
    paw_print(c, 468, 876, 26, 12, CRANBERRY)
    # napkin bib, tucked in like a gentleman, gravy-stained
    c.poly([(238, 540), (398, 540), (428, 724), (318, 772), (210, 724)], CLOTH)
    c.line([(238, 540), (398, 540)], (214, 200, 172), 5)
    splat(c, 318, 656, 42, GRAVY, seed=11)
    splat(c, 372, 590, 20, CRANBERRY, seed=12)

    # left foreleg planted innocently; right foreleg POINTING at the cat
    c.line([(196, 640), (168, 812)], DOG, 62)
    c.ellipse(118, 788, 222, 856, DOG)
    paw_print(c, 170, 824, 24, -8, GRAVY)
    c.line([(438, 622), (612, 512)], DOG, 58)                    # accusing arm
    c.circle(628, 502, 40, DOG)                                  # paw
    c.line([(652, 488), (716, 452)], DOG, 30)                    # pointing toe
    c.circle(722, 449, 16, DOG)
    for dx, dy in ((-6, -34), (22, -26), (34, -2)):              # curled toes
        c.circle(628 + dx, 502 + dy, 15, DOG)
    paw_print(c, 624, 506, 22, 40, CRANBERRY)

    # ears first (behind the head), pinned back in guilt
    c.poly([(150, 300), (58, 470), (96, 612), (196, 540), (206, 380)], DOG_DARK)
    c.poly([(452, 290), (548, 452), (516, 596), (420, 528), (406, 372)], DOG_DARK)
    # head: big, round, impossible to miss at thumbnail size
    c.ellipse(118, 196, 506, 590, DOG)
    c.ellipse(196, 240, 428, 420, (210, 148, 80))                # forehead light
    # muzzle
    c.ellipse(196, 404, 440, 592, DOG_LIGHT)
    c.ellipse(262, 408, 374, 478, INK)                           # nose
    c.ellipse(284, 420, 330, 444, (110, 92, 88))                 # nose shine
    # gravy beard + one drip about to fall
    splat(c, 318, 548, 52, GRAVY, seed=13)
    c.line([(318, 566), (318, 612)], GRAVY, 13)
    c.circle(318, 622, 11, GRAVY)
    # forced innocent grin, teeth showing
    c.rrect(238, 492, 398, 544, 22, (255, 255, 255), INK, 5)
    for x in range(270, 392, 30):
        c.line([(x, 496), (x, 540)], (196, 186, 176), 4)
    c.line([(240, 518), (396, 518)], (196, 186, 176), 4)
    # cranberry smear across one cheek
    splat(c, 448, 452, 26, CRANBERRY, seed=14)

    # huge eyes, pupils slid sideways toward the cat
    for cx in (232, 404):
        c.ellipse(cx - 58, 282, cx + 58, 404, (255, 255, 255), INK, 6)
        c.circle(cx + 30, 330, 27, INK)
        c.circle(cx + 39, 320, 9, (255, 255, 255))
        c.circle(cx + 20, 344, 5, (255, 255, 255))
    # sweat drop of the truly caught
    c.poly([(540, 300), (516, 352), (564, 352)], (150, 205, 240))
    c.circle(540, 350, 24, (150, 205, 240))
    c.circle(532, 342, 7, (230, 246, 255))

    # Santa hat, knocked crooked, pom-pom over one ear
    c.poly([(168, 252), (300, 96), (392, 150), (452, 238), (330, 196),
            (238, 214)], RED)
    c.poly([(300, 96), (392, 150), (452, 238), (398, 214), (352, 140)], RED_DARK)
    c.rrect(150, 216, 478, 278, 30, (255, 255, 255))
    c.circle(472, 252, 34, (255, 255, 255))
    c.circle(460, 240, 12, (236, 240, 244))
    # raised, pleading eyebrows peeking under the brim
    c.line([(174, 294), (238, 282), (304, 266)], INK, 15)
    c.line([(344, 266), (410, 282), (470, 296)], INK, 15)


def draw_caption(c):
    # red ribbon across the bottom; the whole joke in three words
    c.poly([(0, 916), (1024, 892), (1024, 1024), (0, 1024)], RED_DARK)
    c.poly([(0, 902), (1024, 878), (1024, 1006), (0, 1024)], RED)
    here = os.path.dirname(os.path.abspath(__file__))
    candidates = [
        os.path.join(here, "assets", "LiberationSans-Bold.ttf"),
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    text = "BLAME THE CAT."
    font = None
    for size in range(96, 40, -4):
        for path in candidates:
            if os.path.exists(path):
                font = ImageFont.truetype(path, sc(size))
                break
        if font is None:
            font = ImageFont.load_default()
            break
        if c.d.textlength(text, font=font) <= sc(920):
            break
    width = c.d.textlength(text, font=font)
    x = (W * S - width) / 2
    y = sc(906)
    c.d.text((x + sc(5), y + sc(6)), text, font=font, fill=(110, 14, 20))
    c.d.text((x, y), text, font=font, fill=CREAM)


def render():
    c = Canvas()
    draw_room(c)
    draw_table(c)
    draw_cat(c)
    draw_dog(c)
    draw_caption(c)
    return c.img.resize((W, H), Image.LANCZOS)


def main():
    img = render()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, "PNG", optimize=True)
    print(f"wrote {path}: {img.size[0]}x{img.size[1]}, "
          f"{os.path.getsize(path)} bytes")


if __name__ == "__main__":
    main()
