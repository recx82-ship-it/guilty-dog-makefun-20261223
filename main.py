"""Caught Red-Pawed: a guilty dog beside a ruined Christmas dinner.

Pillow-only 1024x1024 scene. The joke reads in one glance: a toppled
turkey, gravy paw-prints leading straight to the dog, one drumstick
still in its paw, and a face doing its very best innocent side-eye
under a crooked Santa hat. A speech bubble insists: "I was framed."
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
img = Image.new("RGB", (W, H), (66, 38, 44))
d = ImageDraw.Draw(img, "RGBA")
FD = "/usr/share/fonts/truetype/dejavu"


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(os.path.join(FD, name), size)
    except OSError:
        return ImageFont.load_default(size=size)


def text(x, y, s, size, fill, anchor="mm"):
    d.text((x, y), s, font=font(size), fill=fill, anchor=anchor)


def ell(box, fill, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def rr(box, rad, fill, outline=None, width=1):
    d.rounded_rectangle(box, rad, fill=fill, outline=outline, width=width)


# --- Room: warm wall, wainscot, floorboards --------------------------
d.rectangle([0, 0, W, 700], fill=(94, 52, 54))
for x in range(0, W, 86):
    d.line([x, 0, x, 700], fill=(84, 46, 49), width=3)
d.rectangle([0, 668, W, 700], fill=(120, 76, 52))
d.rectangle([0, 700, W, H], fill=(104, 66, 42))
for i in range(7):
    y = 712 + i * 46
    d.line([0, y, W, y], fill=(86, 52, 33), width=4)
for x in range(-200, W, 190):
    d.line([x, 700, x - 110, H], fill=(92, 58, 37), width=3)

# Window with snow, top left
rr([52, 58, 330, 372], 16, (24, 38, 78), (150, 104, 66), 12)
d.line([191, 58, 191, 372], fill=(150, 104, 66), width=10)
d.line([52, 215, 330, 215], fill=(150, 104, 66), width=10)
ell([250, 84, 312, 146], (246, 240, 205))
for sx, sy, r in [(92, 108, 6), (140, 160, 5), (96, 292, 6), (262, 300, 5),
                  (150, 330, 4), (288, 190, 4), (110, 240, 4)]:
    ell([sx - r, sy - r, sx + r, sy + r], (240, 246, 255))
d.polygon([(52, 372), (140, 318), (240, 356), (330, 326), (330, 372)],
          fill=(232, 240, 250))
# Wreath on the wall, top right
for a in range(0, 360, 18):
    cx = 878 + 92 * math.cos(math.radians(a))
    cy = 178 + 92 * math.sin(math.radians(a))
    ell([cx - 34, cy - 34, cx + 34, cy + 34], (34, 96, 52))
for a in range(9, 360, 36):
    cx = 878 + 92 * math.cos(math.radians(a))
    cy = 178 + 92 * math.sin(math.radians(a))
    ell([cx - 11, cy - 11, cx + 11, cy + 11], (206, 48, 52))
d.polygon([(878, 282), (838, 246), (918, 246)], fill=(206, 48, 52))
ell([862, 262, 894, 294], (176, 34, 42))

# String lights across the top
cols = [(255, 92, 84), (255, 196, 64), (92, 220, 140), (96, 170, 255),
        (255, 140, 220)]
pts = [(int(x), int(26 + 34 * math.sin(x / 150.0))) for x in range(0, 1025, 32)]
d.line(pts, fill=(40, 28, 30), width=4)
for i, (x, y) in enumerate(pts[1:-1]):
    c = cols[i % len(cols)]
    ell([x - 17, y - 6, x + 17, y + 28], c + (70,))
    ell([x - 10, y, x + 10, y + 22], c)

# --- The ruined dinner table -----------------------------------------
# Tablecloth askew, table legs
d.polygon([(70, 560), (640, 520), (700, 700), (40, 760)], fill=(238, 232, 218))
d.polygon([(70, 560), (640, 520), (660, 580), (60, 636)], fill=(250, 246, 236))
for x, y in [(110, 730), (620, 700)]:
    d.rectangle([x, y, x + 34, 960], fill=(96, 58, 36))
# Red runner dragged half off
d.polygon([(150, 548), (560, 522), (760, 690), (700, 730), (430, 600),
           (180, 612)], fill=(178, 40, 48))
# Toppled turkey on its side, one leg missing
ell([196, 420, 520, 612], (176, 102, 52), (128, 68, 34), 6)
ell([240, 452, 470, 560], (202, 128, 66))
for i in range(5):  # roast scoring
    d.arc([250 + i * 8, 440 + i * 10, 480 - i * 8, 600 - i * 10],
          200, 330, fill=(146, 80, 40), width=6)
ell([330, 470, 452, 566], (146, 80, 40))
ell([352, 488, 430, 548], (226, 178, 128))
for i in range(3):
    d.line([366 + i * 22, 496, 356 + i * 22, 540], fill=(196, 140, 92), width=7)
# Wing tucked against the bird's side
ell([404, 500, 540, 596], (160, 90, 46), (128, 68, 34), 5)
d.arc([424, 512, 524, 588], 300, 130, fill=(128, 68, 34), width=6)
# remaining drumstick pointing up-left, frill on the bone
d.line([252, 468, 168, 380], fill=(240, 232, 214), width=26)
ell([118, 330, 196, 408], (196, 116, 58), (140, 74, 36), 5)
for dx, dy in [(-16, -20), (0, -28), (16, -20)]:
    ell([150 + dx, 318 + dy, 182 + dx, 350 + dy], (250, 248, 240))
# Gravy boat spilled, puddle running to the table edge
d.polygon([(520, 560), (640, 540), (612, 612), (540, 622)], fill=(226, 232, 240),
          outline=(150, 162, 180))
ell([470, 596, 700, 664], (122, 74, 38))
ell([640, 640, 760, 700], (122, 74, 38))
d.polygon([(706, 676), (736, 676), (726, 770)], fill=(122, 74, 38))
# Scattered peas, carrots, a fallen cracker, broken plate
for px, py in [(120, 640), (170, 676), (300, 660), (420, 640), (560, 690),
               (240, 706), (90, 700), (660, 620), (380, 700)]:
    ell([px - 11, py - 11, px + 11, py + 11], (84, 172, 76))
for px, py, a in [(200, 620, 20), (480, 668, -30), (140, 730, 55)]:
    d.polygon([(px, py), (px + 64 * math.cos(math.radians(a)),
                          py + 64 * math.sin(math.radians(a))),
               (px + 14, py + 20)], fill=(238, 126, 44))
ell([86, 780, 300, 848], (232, 236, 242), (160, 170, 188), 5)
d.line([120, 800, 250, 838], fill=(160, 170, 188), width=5)
d.line([190, 788, 206, 842], fill=(160, 170, 188), width=5)
d.rectangle([330, 760, 470, 792], fill=(206, 48, 52))
d.polygon([(330, 760), (296, 742), (296, 810), (330, 792)], fill=(240, 196, 64))
d.polygon([(470, 760), (504, 742), (504, 810), (470, 792)], fill=(240, 196, 64))
# Two wine glasses: one standing, one down
d.line([592, 452, 592, 512], fill=(210, 224, 238), width=6)
d.polygon([(556, 400), (628, 400), (606, 456), (578, 456)], fill=(150, 30, 44))
d.line([566, 512, 618, 512], fill=(210, 224, 238), width=6)
d.polygon([(120, 560), (190, 540), (196, 574), (128, 590)], fill=(150, 30, 44))
ell([176, 548, 286, 592], (140, 28, 42))

# Gravy paw-prints: table -> floor -> straight to the dog
def paw(cx, cy, s, col=(122, 74, 38)):
    ell([cx - s, cy - s * 0.7, cx + s, cy + s * 0.7], col)
    for dx, dy in [(-s, -s), (-s * 0.35, -s * 1.25), (s * 0.35, -s * 1.25),
                   (s, -s)]:
        ell([cx + dx - s * 0.42, cy + dy - s * 0.42,
             cx + dx + s * 0.42, cy + dy + s * 0.42], col)


for cx, cy, s in [(560, 730, 20), (640, 790, 23), (716, 846, 26),
                  (470, 800, 21), (560, 866, 24)]:
    paw(cx, cy, s)

# --- The dog: big, centre-right, caught ------------------------------
# Tail tucked low, body sitting
d.line([896, 880, 972, 940], fill=(146, 96, 56), width=44)
ell([946, 918, 1000, 968], (240, 230, 214))
ell([636, 560, 960, 968], (172, 116, 68))            # body
ell([700, 640, 896, 968], (238, 222, 196))           # cream chest/belly
# Haunches and front legs; one front paw raised holding the drumstick
ell([620, 800, 770, 972], (158, 104, 60))
ell([836, 800, 972, 972], (158, 104, 60))
rr([716, 760, 786, 958], 34, (172, 116, 68))
ell([700, 930, 806, 982], (146, 96, 56))
for i in range(3):
    d.line([728 + i * 26, 946, 728 + i * 26, 972], fill=(110, 70, 40), width=5)
# Raised paw with the missing drumstick, gravy on the toes
d.line([880, 740, 962, 606], fill=(172, 116, 68), width=62)
ell([924, 556, 1006, 640], (146, 96, 56))
d.line([966, 580, 992, 500], fill=(240, 232, 214), width=22)
ell([938, 416, 1016, 508], (196, 116, 58), (140, 74, 36), 5)
paw(966, 600, 17)
# Head: long guilty muzzle, ears pinned back
ell([612, 300, 742, 560], (146, 96, 56))             # left ear, pinned
ell([856, 300, 986, 560], (146, 96, 56))             # right ear, pinned
ell([648, 268, 952, 620], (186, 130, 78))            # skull
ell([700, 440, 902, 640], (242, 228, 204))           # muzzle
ell([762, 452, 842, 522], (52, 36, 40))              # nose
ell([778, 462, 806, 486], (255, 255, 255, 160))      # nose shine
d.arc([716, 500, 888, 640], 25, 155, fill=(90, 58, 44), width=7)  # flat mouth
# Gravy smear across the muzzle and one cheek
ell([712, 552, 786, 596], (122, 74, 38, 190))
ell([842, 420, 910, 486], (122, 74, 38, 170))
# Eyes: huge, whites showing, pupils slid hard sideways (side-eye)
for ex in (718, 858):
    ell([ex - 52, 352, ex + 52, 448], (252, 250, 244), (90, 58, 44), 5)
    ell([ex - 44, 378, ex - 2, 428], (44, 30, 30))   # pupil far left
    ell([ex - 36, 384, ex - 22, 398], (255, 255, 255))
    d.arc([ex - 62, 316, ex + 62, 392], 200, 340, fill=(110, 70, 40), width=11)
# Raised guilty brows
d.line([664, 330, 736, 306], fill=(110, 70, 40), width=13)
d.line([822, 306, 894, 330], fill=(110, 70, 40), width=13)
# Crooked Santa hat sliding over one ear
d.polygon([(660, 300), (800, 128), (946, 286), (884, 330), (716, 344)],
          fill=(206, 48, 52))
rr([640, 282, 962, 348], 30, (250, 248, 240))
ell([764, 96, 838, 170], (250, 248, 240))
# Collar with tag
d.arc([676, 540, 928, 700], 15, 165, fill=(178, 40, 48), width=30)
ell([776, 636, 828, 688], (240, 196, 64), (180, 140, 40), 4)
text(802, 662, "BISCUIT", 17, (120, 86, 20))

# Speech bubble, top centre-left
rr([318, 66, 712, 196], 42, (252, 250, 244), (60, 44, 48), 6)
d.polygon([(620, 186), (700, 300), (556, 196)], fill=(252, 250, 244))
d.line([620, 190, 700, 300], fill=(60, 44, 48), width=6)
d.line([556, 196, 700, 300], fill=(60, 44, 48), width=6)
text(515, 112, "I was framed.", 48, (52, 36, 40))
text(515, 164, "(the cat did it)", 30, (150, 110, 110))

# Caption strip
d.rectangle([0, 972, W, H], fill=(40, 24, 30))
text(512, 998, "CHRISTMAS DINNER, 6:04 PM", 30, (255, 220, 150))

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
img.save(os.path.join(out_dir, "entry.png"))
print("wrote", os.path.join(out_dir, "entry.png"), img.size)
