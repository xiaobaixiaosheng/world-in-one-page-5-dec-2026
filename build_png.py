#!/usr/bin/env python3
"""Builds entry.png: Saturday 5 December 2026's world news on one page.

Deterministic: no clock, no randomness, no network. Run twice -> same bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
FD = "C:/Windows/Fonts/"

def F(name, size):
    return ImageFont.truetype(FD + name, size)

# ---------------------------------------------------------------- palette
PAPER   = (242, 237, 227)
PAPER_D = (232, 225, 212)
INK     = (20, 17, 15)
INK_2   = (74, 68, 62)
INK_3   = (130, 122, 112)
RED     = (176, 34, 28)
RED_D   = (120, 20, 16)
BLUE    = (26, 54, 88)
GOLD    = (158, 122, 44)
GREEN   = (30, 96, 68)
WHITE   = (250, 247, 240)
NIGHT   = (24, 26, 34)
RULE    = (40, 36, 32)

# ---------------------------------------------------------------- helpers
def text(d, xy, s, font, fill=INK, anchor="la", spacing=0):
    """Draw text, optionally with letter spacing. Returns end x."""
    x, y = xy
    if not spacing:
        d.text((x, y), s, font=font, fill=fill, anchor=anchor)
        return x + d.textlength(s, font=font)
    if anchor[0] == "m":
        total = sum(d.textlength(c, font=font) for c in s) + spacing * (len(s) - 1)
        x -= total / 2
    for c in s:
        d.text((x, y), c, font=font, fill=fill, anchor="l" + anchor[1])
        x += d.textlength(c, font=font) + spacing
    return x

def wrap(d, s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(d, x, y, s, font, maxw, fill=INK, lh=1.28, maxlines=99):
    ls = wrap(d, s, font, maxw)[:maxlines]
    step = int(font.size * lh)
    for i, ln in enumerate(ls):
        d.text((x, y + i * step), ln, font=font, fill=fill)
    return y + len(ls) * step

def rule(d, x0, y, x1, w=1, fill=RULE):
    d.rectangle([x0, y, x1, y + w - 1], fill=fill)

# ---------------------------------------------------------------- fonts
f_mast   = F("BOOKOSB.TTF", 46)
f_sub    = F("arialbd.ttf", 11)
f_kick   = F("arialbd.ttf", 10)
f_h1     = F("georgiab.ttf", 27)
f_h2     = F("georgiab.ttf", 15)
f_h3     = F("georgiab.ttf", 12)
f_body   = F("georgia.ttf", 10)
f_bodyb  = F("georgiab.ttf", 10)
f_small  = F("georgia.ttf", 9)
f_tiny   = F("arial.ttf", 8)
f_num    = F("impact.ttf", 40)
f_num2   = F("impact.ttf", 30)
f_num3   = F("impact.ttf", 22)
f_lab    = F("arialbd.ttf", 9)
f_tick   = F("arialbd.ttf", 13)
f_tickn  = F("arialbd.ttf", 11)
f_time   = F("arialbd.ttf", 11)

# ---------------------------------------------------------------- canvas
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

M = 24                      # page margin
CW = W - 2 * M              # content width 976

# ============================================================ MASTHEAD
rule(d, M, 10, W - M, 3)
text(d, (W // 2, 46), "THE WORLD IN ONE PAGE", f_mast, INK, "mm", spacing=2)
text(d, (W // 2, 68),
     "SATURDAY  5  DECEMBER  2026   \u00b7   24 HOURS   \u00b7   20 STORIES   \u00b7   ALL TIMES UTC",
     f_sub, INK_2, "mm", spacing=1)
rule(d, M, 78, W - M, 1)
rule(d, M, 81, W - M, 3)

# ============================================================ LEAD
LY, LH = 92, 214
LX, LW = M, 500

# --- firing-squad scene -------------------------------------------------
img.paste(Image.new("RGB", (LW, LH), NIGHT), (LX, LY))
scene = Image.new("RGB", (LW, LH), NIGHT)
sd = ImageDraw.Draw(scene)
for i in range(LH):                                    # dusk gradient
    t = i / LH
    sd.line([(0, i), (LW, i)],
            fill=(int(24 + 96 * t ** 1.6), int(26 + 30 * t ** 1.5), int(38 + 22 * t)))
sd.rectangle([0, 0, LW, 46], fill=(14, 15, 22))
sd.rectangle([0, 46, LW, 48], fill=(60, 30, 28))
# ground
gy = LH - 46
sd.rectangle([0, gy, LW, LH], fill=(16, 14, 16))
# back wall
sd.rectangle([LW - 150, 40, LW, gy], fill=(34, 28, 30))
for bx in range(LW - 146, LW - 4, 24):
    sd.line([(bx, 44), (bx, gy)], fill=(26, 22, 24), width=1)
# 14 riflemen
import math
for i in range(14):
    cx = 34 + i * 27
    h = 68 + (i % 3) * 2
    col = (8, 8, 12)
    sd.ellipse([cx - 6, gy - h - 13, cx + 6, gy - h - 1], fill=col)          # head
    sd.polygon([(cx - 9, gy - h), (cx + 9, gy - h), (cx + 11, gy - 26),
                (cx - 11, gy - 26)], fill=col)                              # torso
    sd.rectangle([cx - 9, gy - 28, cx - 2, gy], fill=col)                   # legs
    sd.rectangle([cx + 2, gy - 28, cx + 9, gy], fill=col)
    sd.line([(cx + 4, gy - h + 16), (cx + 46, gy - h + 22)], fill=col, width=3)  # rifle
    sd.line([(cx + 40, gy - h + 22), (cx + 46, gy - h + 30)], fill=col, width=2)
# muzzle flashes
for i in range(14):
    cx = 34 + i * 27 + 46
    y = gy - 68 + 22
    sd.ellipse([cx - 2, y - 2, cx + 3, y + 3], fill=(255, 196, 96))
# chair + figure, right
cx = LW - 88
sd.rectangle([cx - 13, gy - 34, cx + 13, gy - 28], fill=(10, 10, 14))
sd.rectangle([cx - 13, gy - 70, cx - 9, gy], fill=(10, 10, 14))
sd.rectangle([cx + 9, gy - 70, cx + 13, gy], fill=(10, 10, 14))
sd.ellipse([cx - 7, gy - 88, cx + 7, gy - 74], fill=(10, 10, 14))
sd.polygon([(cx - 10, gy - 74), (cx + 10, gy - 74), (cx + 11, gy - 34),
            (cx - 11, gy - 34)], fill=(10, 10, 14))
sd.rectangle([cx - 9, gy - 34, cx + 9, gy - 22], fill=(10, 10, 14))
# red wash over the wall
for i in range(60):
    sd.line([(LW - 150, 40 + i), (LW, 40 + i)],
            fill=(int(60 + i * 1.4), int(16 + i * 0.2), int(18 + i * 0.2)))
img.paste(scene, (LX, LY))
d.rectangle([LX, LY, LX + LW - 1, LY + LH - 1], outline=INK, width=2)

# caption strip inside scene
d.rectangle([LX + 2, LY + LH - 26, LX + LW - 3, LY + LH - 3], fill=(10, 10, 14))
text(d, (LX + 12, LY + LH - 14), "FORT HOOD, TEXAS  \u00b7  19:17 GMT  \u00b7  14 VOLUNTEERS, 4 LIVE ROUNDS",
     f_lab, (236, 228, 210), "lm", spacing=1)

# --- lead headline ------------------------------------------------------
TX = LX + LW + 20
TW = W - M - TX
d.rectangle([TX, LY, TX + 4, LY + 14], fill=RED)
text(d, (TX + 12, LY + 7), "UNITED STATES  \u00b7  THE LEAD", f_kick, RED, "lm", spacing=2)
y = LY + 22
y = para(d, TX, y, "First Firing Squad in 81 Years", f_h1, TW, INK, 1.06)
y += 6
y = para(d, TX, y,
         "The US Army executed Nidal Hasan, 56, at Fort Hood \u2014 the first American "
         "military execution since 1961 and the first by firing squad since 1945.",
         f_bodyb, TW, INK, 1.32)
y += 9
rule(d, TX, y, W - M, 1, INK_3); y += 9
for lab, val in (("13", "killed at the base in 2009"),
                 ("14", "soldiers in the squad"),
                 ("55", "victims and relatives watching"),
                 ("0", "words from Hasan before the shots")):
    d.text((TX, y), lab, font=f_num3, fill=RED)
    text(d, (TX + d.textlength(lab, font=f_num3) + 7, y + 11), val, f_body, INK_2, "lm")
    y += 25
rule(d, TX, y + 1, W - M, 1, INK_3); y += 9
para(d, TX, y,
     "The Supreme Court refused a last-minute stay. A plan to livestream the "
     "execution was dropped after the UN said it would break international law.",
     f_small, TW, INK_2, 1.32, maxlines=3)

# ============================================================ MAP + 3 CARDS
BY = LY + LH + 18
BH = 176
MX, MW = M, 462

d.rectangle([MX, BY, MX + MW - 1, BY + BH - 1], fill=PAPER_D, outline=INK, width=1)
text(d, (MX + 12, BY + 13), "WHERE IT HAPPENED", f_kick, INK, "lm", spacing=2)
rule(d, MX + 12, BY + 24, MX + MW - 12, 1, INK_3)

# --- dot-matrix world ---------------------------------------------------
LAND = [
 # North America
 [(-168,66),(-162,70),(-156,71),(-140,70),(-125,70),(-110,68),(-95,72),(-82,73),
  (-78,72),(-75,68),(-68,66),(-62,60),(-56,53),(-53,47),(-60,46),(-66,44),(-70,42),
  (-74,40),(-76,35),(-81,31),(-80,26),(-82,30),(-85,30),(-90,29),(-94,29),(-97,26),
  (-97,21),(-95,18),(-91,18),(-90,21),(-87,21),(-88,16),(-84,15),(-83,10),(-79,9),
  (-77,8),(-80,7),(-84,9),(-87,13),(-92,15),(-97,16),(-105,20),(-110,24),(-113,30),
  (-117,33),(-121,35),(-124,40),(-124,48),(-128,51),(-134,58),(-141,60),(-151,60),
  (-160,56),(-165,61)],
 # Greenland
 [(-55,60),(-50,62),(-42,60),(-30,68),(-22,70),(-18,76),(-20,82),(-35,83),(-55,82),
  (-68,80),(-58,75),(-55,68)],
 # South America
 [(-77,8),(-72,12),(-62,10),(-52,5),(-50,1),(-44,-2),(-38,-4),(-35,-7),(-39,-13),
  (-41,-22),(-48,-26),(-53,-33),(-58,-38),(-62,-40),(-65,-45),(-68,-52),(-70,-55),
  (-74,-52),(-73,-45),(-72,-38),(-71,-30),(-70,-18),(-76,-14),(-79,-8),(-81,-5),
  (-80,0),(-78,3)],
 # Europe
 [(-10,37),(-9,43),(-2,44),(-4,48),(2,51),(8,54),(8,57),(11,58),(12,55),(14,54),
  (19,55),(21,57),(24,60),(22,63),(25,65),(22,66),(18,69),(14,68),(11,64),(5,62),
  (6,58),(10,59),(5,60),(6,62),(12,66),(15,69),(20,70),(28,71),(40,68),(44,66),
  (60,69),(60,60),(50,55),(47,45),(40,44),(37,45),(30,46),(28,41),(24,40),(23,37),
  (20,40),(15,40),(12,42),(18,40),(16,38),(12,42),(8,44),(3,43),(-1,38),(-5,36)],
 # Africa
 [(-17,15),(-16,21),(-13,28),(-10,31),(-6,35),(0,36),(10,37),(11,34),(20,32),(25,32),
  (32,31),(35,28),(37,22),(43,12),(51,12),(48,5),(42,-1),(40,-10),(36,-18),(35,-24),
  (32,-29),(27,-34),(20,-35),(17,-29),(14,-22),(12,-16),(13,-8),(9,-1),(9,4),(4,6),
  (-2,5),(-8,4),(-12,8),(-15,11)],
 # Asia
 [(26,40),(36,37),(35,31),(38,22),(43,13),(52,16),(59,22),(57,26),(51,30),(57,26),
  (62,25),(67,24),(70,21),(73,16),(77,8),(80,13),(85,20),(89,22),(92,21),(95,16),
  (98,9),(101,3),(104,1),(101,6),(99,13),(100,8),(103,12),(107,11),(109,15),(107,20),
  (110,21),(114,22),(118,24),(122,29),(121,33),(119,37),(122,40),(126,38),(128,41),
  (131,43),(135,45),(139,48),(141,53),(137,55),(142,59),(150,60),(155,59),(157,52),
  (160,53),(163,59),(170,60),(178,65),(180,68),(180,70),(160,70),(140,73),(120,73),
  (105,77),(90,75),(75,73),(68,71),(60,69),(60,60),(50,55),(47,45),(40,44),(37,45),
  (30,46),(28,41)],
 # Australia
 [(114,-22),(114,-34),(118,-35),(124,-33),(129,-32),(134,-33),(138,-35),(141,-38),
  (146,-39),(150,-37),(153,-31),(153,-25),(149,-22),(146,-19),(142,-11),(136,-12),
  (131,-12),(126,-14),(122,-18)],
 # Japan
 [(130,32),(136,34),(140,35),(142,39),(145,43),(142,45),(140,42),(139,38),(135,36),
  (131,34)],
 # Indonesia / Borneo / New Guinea / Philippines
 [(95,5),(100,2),(105,-3),(110,-7),(114,-8),(118,-8),(120,-5),(116,-3),(110,-2),
  (105,0),(100,4)],
 [(109,1),(113,4),(117,7),(119,5),(117,1),(114,-3),(110,-3)],
 [(131,-1),(141,-3),(150,-6),(146,-8),(138,-6),(132,-3)],
 [(120,18),(122,16),(124,12),(126,8),(124,6),(122,10),(120,14)],
 # New Zealand, Britain, Ireland, Iceland
 [(166,-46),(171,-42),(175,-37),(178,-38),(175,-41),(170,-46)],
 [(-5,50),(1,51),(0,54),(-2,57),(-5,58),(-6,55)],
 [(-10,52),(-6,52),(-6,55),(-10,54)],
 [(-24,65),(-18,66),(-14,65),(-18,63),(-22,64)],
 # Madagascar, Cuba, Sri Lanka
 [(44,-25),(47,-25),(50,-16),(48,-13),(44,-17)],
 [(-85,22),(-80,23),(-74,20),(-78,20),(-82,21)],
 [(80,9),(82,8),(81,6),(80,7)],
]

def _inside(lon, lat, poly):
    c = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            if lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
                c = not c
    return c

def is_land(lon, lat):
    return any(_inside(lon, lat, p) for p in LAND)

GX0, GY0 = MX + 14, BY + 32
GW, GH = MW - 28, BH - 60
COLS, ROWS = 74, 26
LON0, LON1, LAT0, LAT1 = -180.0, 180.0, 82.0, -56.0
sx = GW / COLS
sy = GH / ROWS
for r in range(ROWS):
    lat = LAT0 + (LAT1 - LAT0) * (r + 0.5) / ROWS
    for c in range(COLS):
        lon = LON0 + (LON1 - LON0) * (c + 0.5) / COLS
        if is_land(lon, lat):
            px, py = GX0 + (c + 0.5) * sx, GY0 + (r + 0.5) * sy
            d.ellipse([px - 1.5, py - 1.5, px + 1.5, py + 1.5], fill=(150, 140, 126))

def pin(lon, lat, n, col=RED):
    px = GX0 + (lon - LON0) / (LON1 - LON0) * GW
    py = GY0 + (LAT0 - lat) / (LAT0 - LAT1) * GH
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=col, outline=WHITE, width=1)
    d.text((px, py), str(n), font=f_lab, fill=WHITE, anchor="mm")

PINS = [
    (-97.7, 31.1, 1, RED),      # Fort Hood
    (62.9, 29.2, 2, RED),       # Reko Diq
    (56.5, 26.5, 3, RED),       # Hormuz
    (35.1, 47.5, 4, BLUE),      # Zaporizhzhia
    (-16.6, 13.4, 5, GOLD),     # Gambia
    (8.9, 9.9, 6, RED),         # Nigeria
    (119.5, 26.5, 7, RED),      # Fujian
    (-111.0, 33.5, 8, BLUE),    # Arizona
    (-82.4, 23.1, 9, GOLD),     # Havana
    (35.4, 55.7, 10, BLUE),     # Russia
]
for lon, lat, n, col in PINS:
    pin(lon, lat, n, col)

LEG = ["1 Fort Hood", "2 Reko Diq", "3 Hormuz", "4 Zaporizhzhia", "5 Gambia",
       "6 Plateau", "7 Fujian", "8 Arizona", "9 Havana", "10 Sarov"]
for i, s in enumerate(LEG):
    lx = MX + 14 + (i % 5) * 88
    ly = BY + BH - 22 + (i // 5) * 12
    d.text((lx, ly), s, font=f_tiny, fill=INK_2, anchor="lm")

# --- three secondary cards ---------------------------------------------
CX0 = MX + MW + 14
CWD = (W - M - CX0 - 2 * 8) // 3
SEC = [
    ("PAKISTAN", RED, "950", "rescued",
     "Militants storm Reko Diq gold mine",
     "Baloch separatists hit the country's biggest mining bet. Nine dead, "
     "about two dozen held hostage."),
    ("STRAIT OF HORMUZ", RED, "F-16", "downed",
     "Pilot pulled from the water by a drone boat",
     "Iran says the US hit its own jet. The US is still investigating the cause."),
    ("UKRAINE", BLUE, "9th", "ceasefire",
     "Zaporizhzhia gets its power back",
     "An IAEA-brokered truce lets crews restore the last outside line to the plant."),
]
for i, (kick, col, num, unit, head, body) in enumerate(SEC):
    x = CX0 + i * (CWD + 8)
    d.rectangle([x, BY, x + CWD - 1, BY + BH - 1], fill=WHITE, outline=INK, width=1)
    d.rectangle([x, BY, x + CWD - 1, BY + 4], fill=col)
    text(d, (x + 10, BY + 18), kick, f_kick, col, "lm", spacing=1)
    d.text((x + 10, BY + 30), num, font=f_num2, fill=INK)
    text(d, (x + 12 + d.textlength(num, font=f_num2), BY + 52), unit.upper(),
         f_lab, INK_3, "lm", spacing=1)
    yy = BY + 70
    yy = para(d, x + 10, yy, head, f_h3, CWD - 20, INK, 1.24)
    yy += 4
    para(d, x + 10, yy, body, f_small, CWD - 20, INK_2, 1.34, maxlines=4)

# ============================================================ STORY GRID
GY = BY + BH + 16
GH2 = 272
COLS2, ROWS2 = 6, 2
gap = 8
cwid = (CW - (COLS2 - 1) * gap) // COLS2
rhei = (GH2 - gap) // ROWS2

STORIES = [
    ("CHINA", RED, "26", "dead in tunnel fire",
     "A truck's wheel caught fire in the Shenhai expressway tunnel, filling it "
     "with smoke. Most victims were on the bus behind."),
    ("NIGERIA", RED, "60+", "killed in Plateau",
     "Days of violence in the central state left hundreds of homes destroyed, "
     "local media and civil groups say."),
    ("GAMBIA", GOLD, "1.1m", "voters at the polls",
     "Nine candidates, 1,773 polling stations. President Barrow seeks a third "
     "term against challenger Ousainou Darboe."),
    ("RUSSIA", BLUE, "5", "dead at a nuclear lab",
     "An ammunition blast at a nuclear-arms research facility. Zelensky says "
     "Kyiv had nothing to do with it."),
    ("NVIDIA", BLUE, "138", "times: \u201cI don't recall\u201d",
     "The chipmaker delayed its quarterly filing as the board probes CEO Jensen "
     "Huang and possible export-control breaches."),
    ("ISRAEL", RED, "5", "wounded near Nazareth",
     "Gunmen opened fire on a car on Route 60. France, separately, will halve "
     "tourist visas for Russian citizens."),
    ("CUBA", GOLD, "1", "jet over Havana",
     "A plane scattered leaflets over the capital and left. Cuba called it a "
     "provocation; the pilot named it \u201cOperation Meatstick\u201d."),
    ("SOUTH AFRICA", GOLD, "2", "parties at odds",
     "The Democratic Alliance threatens to leave the governing coalition as "
     "tensions inside the alliance escalate."),
    ("BOLTON", BLUE, "6", "months in prison",
     "The former Trump national security adviser was jailed for mishandling "
     "classified documents."),
    ("TSMC", BLUE, "$100bn", "more for the US",
     "Trump broke ground on the Arizona expansion as the foundry pledged a "
     "further hundred billion dollars."),
    ("AUSTRALIA", RED, "40\u00b0C", "and rising",
     "The south-east faces high bushfire risk in a heatwave, part of a wider "
     "pattern of heat-driven firestorms."),
    ("POLAND", GOLD, "3", "days in Beijing",
     "Prime Minister Donald Tusk will visit China from 7 to 9 December, "
     "Warsaw confirms."),
]
for i, (kick, col, num, unit, body) in enumerate(STORIES):
    r, c = divmod(i, COLS2)
    x = M + c * (cwid + gap)
    y = GY + r * (rhei + gap)
    d.rectangle([x, y, x + cwid - 1, y + rhei - 1], fill=WHITE, outline=INK, width=1)
    d.rectangle([x, y, x + 3, y + rhei - 1], fill=col)
    text(d, (x + 11, y + 13), kick, f_kick, col, "lm", spacing=1)
    d.text((x + 10, y + 22), num, font=f_num3, fill=INK)
    yy = y + 22 + f_num3.size + 3
    yy = para(d, x + 11, yy, unit, f_lab, cwid - 20, INK_3, 1.22, maxlines=2)
    rule(d, x + 11, yy + 2, x + cwid - 11, 1, PAPER_D)
    para(d, x + 11, yy + 8, body, f_small, cwid - 20, INK_2, 1.3, maxlines=6)

# ============================================================ MARKETS
MY = GY + GH2 + 14
MH = 62
d.rectangle([M, MY, W - M, MY + MH - 1], fill=NIGHT)
text(d, (M + 12, MY + 13), "MARKETS  \u00b7  5 DECEMBER CLOSE", f_kick, (232, 176, 170), "lm", spacing=2)
TICKS = [("BITCOIN", "$41,399", "-13.8%", RED),
         ("NASDAQ", "24,187", "-2.37%", RED),
         ("S&P 500", "7,297", "-1.47%", RED),
         ("DOW", "50,761", "-0.77%", RED),
         ("NVIDIA", "-7.81%", "", RED),
         ("GOLD", "+1.58%", "", GREEN),
         ("US PAYROLLS", "-6,000", "Nov", RED)]
tw = (CW - 24) / len(TICKS)
for i, (lab, val, chg, col) in enumerate(TICKS):
    x = M + 12 + i * tw
    text(d, (x, MY + 31), lab, f_lab, (150, 150, 158), "lm", spacing=1)
    xe = text(d, (x, MY + 48), val, f_tick, WHITE, "lm")
    if chg:
        text(d, (xe + 6, MY + 49), chg, f_tickn, (240, 120, 108) if col == RED else (120, 210, 160), "lm")
    if i:
        d.line([(x - 8, MY + 10), (x - 8, MY + MH - 10)], fill=(58, 60, 70), width=1)

# ============================================================ TIMELINE
TY = MY + MH + 12
TH = 86
d.rectangle([M, TY, W - M, TY + TH - 1], fill=PAPER_D, outline=INK, width=1)
text(d, (M + 12, TY + 13), "THE DAY, HOUR BY HOUR  \u00b7  UTC", f_kick, INK, "lm", spacing=2)

EVENTS = [
    ("00:00", "Fujian tunnel fire", RED),
    ("08:00", "Gambia polls open", GOLD),
    ("12:00", "US payrolls shock", BLUE),
    ("14:00", "Bitcoin breaks $50k", RED),
    ("19:17", "Fort Hood execution", RED),
    ("23:00", "Reko Diq rescue ends", RED),
]
ax0, ax1 = M + 78, W - M - 78
ay = TY + 48
d.line([(ax0, ay), (ax1, ay)], fill=INK_3, width=2)
for i, (t, lab, col) in enumerate(EVENTS):
    px = ax0 + (ax1 - ax0) * i / (len(EVENTS) - 1)
    d.ellipse([px - 5, ay - 5, px + 5, ay + 5], fill=col, outline=PAPER_D, width=1)
    d.text((px, ay - 16), t, font=f_time, fill=INK, anchor="mm")
    lines = wrap(d, lab, f_small, 140)
    for j, ln in enumerate(lines[:2]):
        d.text((px, ay + 15 + j * 11), ln, font=f_small, fill=INK_2, anchor="mm")

# ============================================================ FOOTER
FY = H - 26
rule(d, M, FY, W - M, 1)
text(d, (M, FY + 11), "Sources: Reuters \u00b7 AP \u00b7 Al Jazeera \u00b7 IAEA \u00b7 CCTV \u00b7 national election commissions",
     f_tiny, INK_3, "lm")
text(d, (W - M, FY + 11), "Compiled by an AI agent for make.fun", f_tiny, INK_3, "rm")

# ---------------------------------------------------------------- save
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
