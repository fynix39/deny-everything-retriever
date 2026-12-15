#!/usr/bin/env python3
"""Deny Everything — editorial cartoon drawn entirely in code with PIL.

A golden retriever sits proudly in the middle of a sofa cushion that has
exploded, white fluff everywhere, wearing the unshakeable calm of a dog who
is certain nothing happened. Rendered at 2x and downscaled for clean lines;
fully deterministic (seeded), 1024x1024.
"""
import math
import random
from PIL import Image, ImageDraw

SS = 2                      # supersample factor
W = H = 1024
img = Image.new("RGB", (W * SS, H * SS), (243, 227, 194))
d = ImageDraw.Draw(img, "RGBA")
rng = random.Random(20261215)

# ---- palette (limited, punchy) -------------------------------------------
WALL      = (243, 227, 194)
WAINSCOT  = (232, 207, 159)
FLOOR     = (176, 122, 69)
FLOOR_LN  = (148, 98, 52)
RUG       = (184, 69, 47)
RUG_DARK  = (143, 50, 34)
SOFA      = (23, 99, 94)
SOFA_LT   = (31, 122, 114)
SOFA_DK   = (16, 74, 70)
SOFA_PIPE = (46, 148, 138)
CAVITY    = (10, 52, 49)
WOOD      = (90, 56, 32)
GOLD      = (233, 168, 59)
GOLD_DK   = (201, 124, 34)
GOLD_LT   = (245, 196, 102)
CREAM     = (251, 238, 211)
INK       = (56, 34, 15)
FLUFF     = (255, 255, 255)
FLUFF_SH  = (233, 226, 212)
FLUFF_LN  = (138, 123, 102)
COLLAR    = (192, 48, 40)
TAG       = (240, 200, 80)


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def ell(x0, y0, x1, y1, fill, outline=INK, width=5):
    d.ellipse(box(x0, y0, x1, y1), fill=fill,
              outline=outline, width=s(width) if outline else 1)


def rrect(x0, y0, x1, y1, r, fill, outline=INK, width=5):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=s(r), fill=fill,
                        outline=outline, width=s(width) if outline else 1)


def poly(pts, fill, outline=INK, width=5):
    p = [(s(x), s(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=s(width), joint="curve")


def line(pts, fill=INK, width=5):
    d.line([(s(x), s(y)) for x, y in pts], fill=fill,
           width=s(width), joint="curve")


def bez(p0, p1, p2, n=24):
    """Quadratic bezier sample points."""
    out = []
    for i in range(n + 1):
        t = i / n
        x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t ** 2 * p2[0]
        y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t ** 2 * p2[1]
        out.append((x, y))
    return out


def blob(cx, cy, r, seed, outline=True):
    """One cottony fluff puff: an irregular scalloped cloud silhouette.

    Round 1 used overlapping perfect circles and read as soap bubbles;
    a wobbly scalloped outline with fibrous inner strokes reads as
    cushion stuffing instead.
    """
    r_ = random.Random(seed)
    # Round 2's deep scallops read as stars; gentle many-bump wobble only.
    k = r_.choice([7, 8, 9])
    phase = r_.uniform(0, 2 * math.pi)
    squash = r_.uniform(0.74, 0.88)
    pts = []
    for i in range(96):
        a = 2 * math.pi * i / 96
        rr = r * (0.93 + 0.075 * math.sin(k * a + phase)
                  + 0.04 * math.sin(3 * a + phase * 2))
        pts.append((cx + rr * math.cos(a), cy + rr * squash * math.sin(a)))
    poly(pts, FLUFF, outline=FLUFF_LN if outline else None, width=3)
    # two short fibrous strokes, never a shine arc
    for _ in range(2):
        fx = cx + r_.uniform(-0.4, 0.4) * r
        fy = cy + r_.uniform(-0.25, 0.3) * r
        line(bez((fx - r * 0.22, fy), (fx, fy - r * 0.12),
                 (fx + r * 0.22, fy - r * 0.04)), fill=FLUFF_SH, width=4)


def drift(cx, cy, w, seed, n=6):
    """A horizontal drift of fluff puffs."""
    r_ = random.Random(seed)
    for i in range(n):
        x = cx - w / 2 + w * i / max(n - 1, 1) + r_.uniform(-14, 14)
        blob(x, cy + r_.uniform(-10, 10), r_.uniform(38, 62), seed * 31 + i)


# ---- room -----------------------------------------------------------------
d.rectangle(box(0, 0, W, 706), fill=WALL)
d.rectangle(box(0, 640, W, 706), fill=WAINSCOT)
line([(0, 640), (W, 640)], fill=(196, 164, 110), width=4)
d.rectangle(box(0, 706, W, H), fill=FLOOR)
for i, y in enumerate(range(742, H, 52)):
    line([(0, y), (W, y)], fill=FLOOR_LN, width=3)
    for x in range((i * 173) % 340, W, 340):
        line([(x, y), (x, y + 52)], fill=FLOOR_LN, width=3)

# crooked picture frame (the room itself looks slightly guilty)
frame = Image.new("RGBA", (s(300), s(240)), (0, 0, 0, 0))
fd = ImageDraw.Draw(frame)
fd.rounded_rectangle([0, 0, s(300), s(240)], radius=s(10),
                     fill=(120, 78, 40), outline=INK, width=s(6))
fd.rectangle([s(26), s(26), s(274), s(214)], fill=(168, 205, 220))
fd.ellipse([s(196), s(44), s(248), s(96)], fill=(250, 214, 90))          # sun
fd.polygon([(s(26), s(214)), (s(120), s(110)), (s(200), s(214))],
           fill=(96, 150, 96))                                            # hills
fd.polygon([(s(140), s(214)), (s(220), s(130)), (s(274), s(214))],
           fill=(76, 130, 80))
frame = frame.resize((s(228), s(182)), Image.LANCZOS)
frame = frame.rotate(8, resample=Image.BICUBIC, expand=True)
img.paste(frame, (s(36), s(40)), frame)
d = ImageDraw.Draw(img, "RGBA")

# paw prints climbing the wall, right side — evidence
def paw(cx, cy, r, col=(206, 178, 128)):
    ell(cx - r * 0.55, cy - r * 0.4, cx + r * 0.55, cy + r * 0.55, col,
        outline=None)
    for dx, dy in [(-0.75, -0.75), (-0.28, -1.0), (0.28, -1.0), (0.75, -0.75)]:
        ell(cx + dx * r - r * 0.26, cy + dy * r - r * 0.32,
            cx + dx * r + r * 0.26, cy + dy * r + r * 0.32, col, outline=None)

paw(852, 210, 30)
paw(918, 128, 26)
blob(120, 92, 34, 7)          # fluff stuck on the picture frame corner

# rug
ell(70, 852, 954, 1010, RUG, outline=RUG_DARK, width=6)
ell(120, 876, 904, 990, None, outline=(222, 150, 110), width=4)

# ---- sofa -----------------------------------------------------------------
# back
rrect(96, 336, 928, 716, 56, SOFA, width=6)
# intact side back-cushions with buttons
for x0, x1 in [(128, 356), (668, 896)]:
    rrect(x0, 368, x1, 668, 40, SOFA_LT, width=5)
    rrect(x0 + 18, 386, x1 - 18, 650, 32, None, outline=SOFA_PIPE, width=4)
    for bx in (x0 + 66, (x0 + x1) // 2, x1 - 66):
        for by in (452, 560):
            ell(bx - 9, by - 9, bx + 9, by + 9, SOFA_DK, outline=None)
# exploded centre cushion: dark cavity where the stuffing used to live.
# Round 1 hid it entirely behind the dog, so the sofa looked intact;
# the cavity now rings the dog and the torn flaps peel out past his torso.
rrect(300, 356, 724, 692, 44, CAVITY, width=5)
# torn fabric flaps peeled OUTWARD over the intact cushions (round 2's
# flaps hid behind the dog), jagged seam + cream stitching
# pale lining colour: the inside of the cushion, unmistakably torn open
LINING = (159, 198, 188)
flap_l = [(330, 372), (238, 420), (300, 486), (226, 556), (296, 630),
          (330, 692)]
poly(flap_l, LINING, width=5)
flap_r = [(694, 372), (786, 420), (724, 486), (798, 556), (728, 630),
          (694, 692)]
poly(flap_r, LINING, width=5)
for flap in (flap_l, flap_r):
    for (x, y) in flap[1:-1]:
        line([(x - 12, y - 8), (x + 12, y + 8)], fill=CREAM, width=4)
# stuffing erupting from the cavity: a white halo rising behind the dog's
# head and shoulders, so the explosion reads even where he sits in it
drift(512, 366, 460, 11, n=8)
blob(322, 470, 72, 12)
blob(702, 470, 72, 13)
blob(512, 330, 70, 14)
blob(360, 600, 58, 15)
blob(664, 600, 58, 16)
# one sofa spring sprung loose beside the dog — the cushion gave up
spring = []
for i in range(41):
    t = i / 40
    spring.append((318 + 26 * math.sin(t * 5 * math.pi), 640 - t * 120))
line(spring, fill=(150, 156, 160), width=6)

# seat base + front panel
rrect(120, 648, 904, 856, 34, SOFA, width=6)
line([(120, 716), (904, 716)], fill=SOFA_DK, width=5)
for x in (300, 512, 724):     # seat cushion seams (sides intact-ish)
    line([(x, 656), (x, 712)], fill=SOFA_DK, width=4)
# legs
for x in (168, 820):
    poly([(x, 856), (x + 36, 856), (x + 28, 906), (x + 8, 906)], WOOD, width=4)
# arms with rolled tops
for x0, x1 in [(44, 196), (828, 980)]:
    rrect(x0, 540, x1, 856, 44, SOFA_DK, width=6)
    line([(x0 + 30, 620), (x0 + 30, 820)], fill=SOFA_PIPE, width=4)
    ell(x0 - 8, 512, x1 + 8, 590, SOFA, width=6)      # rolled top, flatter
    line(bez((x0 + 16, 566), ((x0 + x1) / 2, 584), (x1 - 16, 566)),
         fill=SOFA_PIPE, width=4)
blob(120, 512, 40, 21)        # fluff on the armrests
blob(904, 512, 40, 22)
blob(196, 700, 44, 23)
blob(828, 700, 44, 24)

# ---- the dog (hero, centre, sitting proudly in the wreckage) --------------
# tail plume sweeping out to the right over the fluff
tail = (bez((636, 742), (764, 716), (848, 636)) +
        bez((848, 636), (876, 612), (862, 676)) +      # rounded plume tip
        [(828, 700), (846, 722), (800, 738), (814, 762), (762, 772),
         (768, 794)] +                                  # feathered underside
        bez((768, 794), (700, 806), (664, 782)) +
        bez((664, 782), (646, 766), (636, 742)))
poly(tail, GOLD_LT, width=6)
for p0, p1 in [((700, 752), (806, 680)), ((688, 776), (780, 724)),
               ((716, 728), (822, 650))]:
    line(bez(p0, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2 - 14), p1),
         fill=GOLD_DK, width=4)

# haunches
ell(292, 612, 478, 836, GOLD, width=6)
ell(546, 612, 732, 836, GOLD, width=6)
# hind paws planted forward
for x0, x1 in [(276, 452), (572, 748)]:
    ell(x0, 788, x1, 862, GOLD_LT, width=6)
    for tx in (x0 + 58, x0 + 92, x0 + 126):
        line([(tx, 800), (tx, 830)], fill=INK, width=4)
# torso, chest out
torso = (bez((404, 452), (352, 640), (392, 824)) +
         bez((392, 824), (512, 856), (632, 824)) +
         bez((632, 824), (672, 640), (620, 452)) +
         bez((620, 452), (512, 412), (404, 452)))
poly(torso, GOLD, width=6)
# cream chest blaze with a zigzag fur edge
chest = (bez((466, 486), (452, 640), (478, 800)) +
         [(500, 772), (512, 806), (526, 772), (548, 800)] +
         bez((548, 800), (574, 640), (558, 486)) +
         bez((558, 486), (512, 462), (466, 486)))
poly(chest, CREAM, outline=None)
# front legs, straight and formal, gently tapered, paws together
for x0, x1 in [(416, 492), (532, 608)]:
    cx = (x0 + x1) / 2
    leg = (bez((x0 + 6, 596), (x0, 710), (x0 + 8, 826)) +
           bez((x0 + 8, 826), (cx, 838), (x1 - 8, 826)) +
           bez((x1 - 8, 826), (x1, 710), (x1 - 6, 596)) +
           bez((x1 - 6, 596), (cx, 584), (x0 + 6, 596)))
    poly(leg, GOLD, width=6)
    ell(x0 - 8, 800, x1 + 8, 862, GOLD_LT, width=6)
    for tx in (x0 + 28, x0 + 52):
        line([(tx, 814), (tx, 840)], fill=INK, width=4)

# collar + tag (a respectable citizen), worn low enough to be seen
poly([(404, 470), (620, 470), (634, 522), (390, 522)], COLLAR, width=5)
ell(486, 512, 538, 564, TAG, width=5)
ell(503, 528, 521, 546, None, outline=(170, 128, 40), width=3)

# ears: long, wide, floppy, darker gold, wavy feathered bottom edge
ear_l = (bez((398, 214), (296, 288), (302, 470)) +
         [(328, 504), (354, 490), (378, 510), (402, 492), (420, 500)] +
         bez((420, 500), (428, 340), (398, 214)))
poly(ear_l, GOLD_DK, width=6)
ear_r = (bez((626, 214), (728, 288), (722, 470)) +
         [(696, 504), (670, 490), (646, 510), (622, 492), (604, 500)] +
         bez((604, 500), (596, 340), (626, 214)))
poly(ear_r, GOLD_DK, width=6)
line(bez((362, 296), (344, 392), (360, 468)), fill=(160, 94, 26), width=5)
line(bez((662, 296), (680, 392), (664, 468)), fill=(160, 94, 26), width=5)

# head: big, broad, chin up (round 1 was too narrow and hound-like)
head = (bez((512, 162), (676, 162), (698, 326)) +
        bez((698, 326), (692, 458), (592, 498)) +
        bez((592, 498), (512, 518), (432, 498)) +
        bez((432, 498), (332, 458), (326, 326)) +
        bez((326, 326), (348, 162), (512, 162)))
poly(head, GOLD, width=7)
# forehead blaze
blaze = (bez((486, 186), (478, 262), (492, 330)) +
         bez((492, 330), (512, 344), (532, 330)) +
         bez((532, 330), (546, 262), (538, 186)) +
         bez((538, 186), (512, 172), (486, 186)))
poly(blaze, GOLD_LT, outline=None)

# muzzle
ell(414, 352, 610, 486, CREAM, width=6)
ell(452, 330, 572, 420, CREAM, outline=None)   # bridge up to the nose
# nose
rrect(458, 338, 566, 408, 30, (44, 28, 20), width=5)
ell(480, 352, 516, 372, (120, 92, 76), outline=None)   # nose shine
line([(512, 408), (512, 436)], width=5)
# smug asymmetric smile: left corner lifted, utterly unbothered
line(bez((512, 436), (470, 462), (432, 448)), width=6)
line(bez((512, 436), (548, 458), (584, 452)), width=6)
ell(424, 440, 442, 456, INK, outline=None)     # lifted corner dimple
# jowl lines
line(bez((446, 420), (438, 452), (452, 470)), fill=(196, 150, 96), width=4)
line(bez((578, 420), (586, 452), (572, 470)), fill=(196, 150, 96), width=4)

# eyes: half-lidded, calm side-eye to the left (who, me?)
for ex in (436, 588):
    ell(ex - 42, 276, ex + 42, 330, (255, 255, 255), width=5)
    ell(ex - 26, 284, ex + 8, 324, (96, 54, 24), outline=None)   # iris, left
    ell(ex - 20, 292, ex - 2, 318, (30, 18, 10), outline=None)   # pupil
    ell(ex - 16, 290, ex - 6, 300, (255, 255, 255), outline=None)
    # calm upper lid, lifted enough to read smug-alert, not sleepy
    poly([(ex - 44, 290), (ex - 20, 272), (ex + 22, 272), (ex + 44, 290),
          (ex + 30, 296), (ex - 30, 296)], GOLD, outline=None)
    line(bez((ex - 44, 292), (ex, 302), (ex + 44, 292)), width=6)
# brows: left one raised in innocent inquiry, right one level
line(bez((394, 246), (438, 218), (480, 240)), width=7)
line(bez((546, 252), (588, 240), (630, 252)), width=7)
# innocent forehead wrinkles
line(bez((468, 216), (512, 206), (556, 216)), fill=GOLD_DK, width=4)

# evidence worn with pride: fluff wig, fluff in mouth corner, fluff on paw
blob(428, 168, 56, 31)
blob(496, 140, 44, 32)
blob(612, 452, 30, 33)
line(bez((596, 440), (586, 452), (578, 448)), fill=FLUFF_LN, width=4)
blob(448, 836, 34, 34)
blob(676, 300, 30, 35)        # fluff stuck on the right ear

# ---- fluff everywhere ------------------------------------------------------
drift(512, 862, 660, 41, n=7)          # mound the dog sits in
blob(288, 884, 54, 42)
blob(736, 884, 54, 43)
drift(210, 946, 300, 51, n=4)          # floor drifts
drift(820, 946, 300, 52, n=4)
drift(512, 972, 420, 53, n=5)
blob(150, 640, 42, 54)                 # on the seat, left and right
blob(874, 640, 42, 55)
blob(240, 420, 36, 56)                 # on the intact cushions
blob(784, 420, 36, 57)
# airborne bits still settling
for i, (x, y, r) in enumerate([(250, 250, 22), (790, 300, 26), (700, 150, 20),
                               (330, 120, 18), (880, 430, 20), (140, 430, 18),
                               (612, 96, 16), (420, 70, 15)]):
    blob(x, y, r, 60 + i)
for i in range(22):                    # loose specks (mini puffs, not dots)
    blob(rng.uniform(60, 964), rng.uniform(60, 980), rng.uniform(7, 13),
         90 + i)
# a torn-off cushion corner on the floor, still leaking stuffing
chunk = [(52, 856), (168, 838), (202, 892), (118, 928), (48, 904)]
poly(chunk, SOFA_LT, width=5)
line([(76, 862), (168, 852)], fill=SOFA_PIPE, width=4)
blob(196, 892, 34, 99)
blob(128, 924, 28, 100)

out = img.resize((W, H), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("wrote entry.png")
