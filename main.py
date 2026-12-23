# Innocent cat, tipped mug, drawn with PIL.
"""A wordless storybook illustration of an innocent cat and a coffee spill."""
from PIL import Image, ImageDraw
import math
import os

SIZE = 2048
SCALE = 1
INK = "#392b2a"
ORANGE = "#e77b2c"
ORANGE_LIGHT = "#f49a46"
ORANGE_DARK = "#bd5529"
CREAM = "#fff1d8"
COFFEE = "#784329"
COFFEE_LIGHT = "#a95e35"
TEAL = "#388f8d"
TEAL_LIGHT = "#75c1b2"

image = Image.new("RGB", (SIZE, SIZE), "#f4d9ad")
draw = ImageDraw.Draw(image)


def point(p):
    return (int(p[0] * SCALE), int(p[1] * SCALE))


def points(seq):
    return [point(p) for p in seq]


def ellipse(box, fill, outline=INK, width=8):
    b = tuple(int(v * SCALE) for v in box)
    draw.ellipse(b, fill=fill, outline=outline if outline else None,
                 width=max(1, int(width * SCALE)))


def poly(seq, fill, outline=INK, width=8):
    ps = points(seq)
    draw.polygon(ps, fill=fill)
    if outline:
        draw.line(ps + [ps[0]], fill=outline, width=int(width * SCALE), joint="curve")


def line(seq, fill=INK, width=8):
    draw.line(points(seq), fill=fill, width=int(width * SCALE), joint="curve")


def bezier(p0, p1, p2, p3, steps=32):
    out = []
    for i in range(steps + 1):
        t = i / steps
        u = 1 - t
        x = u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0]
        y = u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]
        out.append((x, y))
    return out


def curve(a, b, c, e, fill=INK, width=8):
    line(bezier(a, b, c, e), fill, width)


# Warm kitchen wall, with the floor beginning at a clear horizontal line.
poly([(0, 0), (2048, 0), (2048, 1420), (0, 1420)], "#f5ddb5", None)
poly([(0, 0), (930, 0), (930, 1420), (0, 1420)], "#f8e8c9", None)
poly([(0, 1420), (2048, 1420), (2048, 2048), (0, 2048)], "#c98f61", None)
line([(0, 1420), (2048, 1420)], "#8c5841", 12)
line([(0, 1442), (2048, 1442)], "#e8bd87", 9)
for x in (140, 590, 1080, 1580):
    curve((x, 1850), (x+90, 1815), (x+155, 1845), (x+245, 1805), "#b87955", 7)

# Small upper-left window and a pair of broad sunlit panes.
poly([(175, 175), (770, 175), (770, 770), (175, 770)], "#fff0d2", INK, 14)
poly([(205, 205), (740, 205), (740, 740), (205, 740)], "#91c5bd", None)
poly([(205, 475), (740, 475), (740, 740), (205, 740)], "#c4d6b7", None)
line([(472, 205), (472, 740)], "#fff0d2", 18)
line([(205, 472), (740, 472)], "#fff0d2", 18)
poly([(140, 760), (805, 760), (805, 812), (140, 812)], "#dfbd8e", INK, 9)
poly([(190, 812), (755, 812), (735, 842), (210, 842)], "#cfa878", INK, 7)
poly([(740, 210), (840, 250), (1120, 900), (970, 955)], "#f8e5b6", None)

# Hanging plant in the top-right corner.
line([(1745, 130), (1745, 275), (1830, 305)], "#856044", 8)
curve((1660, 300), (1715, 260), (1795, 260), (1850, 300), "#6e543d", 7)
poly([(1658, 298), (1852, 298), (1820, 420), (1690, 420)], "#d78658", INK, 9)
ellipse((1655, 282, 1856, 322), "#e8a06b", INK, 7)
curve((1755, 300), (1745, 240), (1775, 205), (1765, 145), "#477b4f", 8)
for leaf in [
    [(1754, 250), (1680, 225), (1645, 170), (1715, 187)],
    [(1763, 230), (1810, 170), (1880, 155), (1845, 220)],
    [(1758, 195), (1715, 135), (1735, 110), (1780, 160)],
    [(1770, 260), (1840, 250), (1905, 205), (1855, 282)],
]:
    poly(leaf, "#61985a", INK, 6)

# Floor shadows anchor the cat and the mug.
ellipse((265, 1660, 1230, 1850), "#ad7454", None)
ellipse((1260, 1690, 1910, 1845), "#ad7454", None)

# Curled tail behind the body.
curve((600, 1550), (390, 1670), (330, 1510), (470, 1415), ORANGE_DARK, 105)
curve((600, 1550), (390, 1670), (330, 1510), (470, 1415), ORANGE, 82)
curve((430, 1555), (382, 1520), (405, 1460), (465, 1450), ORANGE_LIGHT, 13)

# Upright seated body, fully within the frame and reaching the floor.
ellipse((430, 1050, 1120, 1795), ORANGE, INK, 14)
ellipse((535, 1190, 1025, 1745), ORANGE_LIGHT, INK, 8)
ellipse((630, 1270, 900, 1715), "#f7c278", None)
ellipse((885, 1430, 1125, 1748), ORANGE, INK, 9)
for a, b, c, e in [
    ((510, 1190), (580, 1220), (595, 1260), (625, 1290)),
    ((465, 1320), (545, 1338), (565, 1380), (600, 1405)),
    ((480, 1465), (550, 1480), (565, 1520), (605, 1545)),
    ((1020, 1200), (960, 1235), (945, 1280), (925, 1310)),
    ((1070, 1345), (1000, 1370), (980, 1410), (955, 1440)),
    ((1065, 1490), (1005, 1510), (980, 1555), (950, 1580)),
]:
    curve(a, b, c, e, ORANGE_DARK, 21)

# Hind feet and relaxed front legs; near paw is lifted with a coffee stain.
ellipse((840, 1650, 1100, 1790), "#f7c278", INK, 9)
curve((950, 1700), (970, 1720), (970, 1745), (955, 1760), INK, 5)
poly([(535, 1120), (720, 1110), (725, 1680), (690, 1730), (565, 1720), (535, 1680)], ORANGE_LIGHT, INK, 10)
poly([(790, 1110), (975, 1120), (960, 1570), (925, 1605), (805, 1595)], ORANGE, INK, 10)
ellipse((540, 1635, 725, 1745), "#f8c879", INK, 8)
ellipse((805, 1535, 980, 1640), "#f7c278", INK, 8)
for x in (590, 650, 850, 915):
    curve((x, 1610 if x > 700 else 1690), (x+3, 1625), (x+3, 1640), (x, 1648), INK, 4)
ellipse((825, 1560, 960, 1630), COFFEE, None)
ellipse((845, 1568, 900, 1595), COFFEE_LIGHT, None)
curve((925, 1608), (945, 1625), (938, 1640), (928, 1648), COFFEE, 8)

# Oversized head centered left of the canvas midpoint, with tall ears.
poly([(410, 720), (430, 475), (600, 600), (710, 565), (870, 450),
      (1010, 630), (1090, 735), (1060, 995), (945, 1110),
      (560, 1110), (430, 1000), (390, 850)], ORANGE, INK, 14)
poly([(445, 720), (450, 510), (600, 645), (585, 790)], ORANGE_LIGHT, INK, 8)
poly([(835, 650), (875, 495), (980, 680), (970, 800)], ORANGE_LIGHT, INK, 8)
poly([(475, 690), (465, 550), (555, 645)], "#d97759", None)
poly([(870, 660), (875, 535), (945, 670)], "#d97759", None)

# Tabby brow and forehead markings.
curve((650, 610), (640, 670), (655, 700), (680, 720), ORANGE_DARK, 19)
curve((710, 595), (705, 650), (720, 680), (735, 700), ORANGE_DARK, 18)
curve((770, 595), (780, 650), (765, 680), (750, 700), ORANGE_DARK, 17)
curve((485, 790), (525, 760), (560, 760), (590, 782), ORANGE_DARK, 15)
curve((860, 785), (895, 755), (930, 765), (958, 795), ORANGE_DARK, 15)

# Huge innocent eyes, pupils shifted up-left toward the window.
ellipse((490, 790, 650, 955), "#fff7e7", INK, 7)
ellipse((790, 785, 950, 950), "#fff7e7", INK, 7)
ellipse((510, 800, 592, 910), "#5b9278", INK, 4)
ellipse((810, 795, 892, 905), "#5b9278", INK, 4)
ellipse((514, 796, 568, 890), "#302b2b", None)
ellipse((814, 791, 868, 885), "#302b2b", None)
ellipse((520, 806, 544, 832), "#ffffff", None)
ellipse((820, 801, 844, 827), "#ffffff", None)
ellipse((560, 856, 574, 870), "#ffffff", None)
ellipse((860, 851, 874, 865), "#ffffff", None)
curve((480, 795), (515, 760), (560, 765), (590, 792), INK, 8)
curve((785, 790), (820, 755), (865, 760), (895, 788), INK, 8)

# Soft muzzle, tiny nose, calm mouth and whiskers.
ellipse((570, 925, 730, 1040), "#ffe8c5", None)
ellipse((700, 925, 860, 1040), "#ffe8c5", None)
poly([(680, 945), (720, 945), (700, 970)], "#a94f4d", INK, 4)
curve((700, 970), (700, 990), (680, 998), (665, 1005), INK, 5)
curve((700, 970), (705, 990), (725, 998), (740, 1005), INK, 5)
curve((640, 1010), (660, 1028), (685, 1028), (698, 1018), INK, 4)
curve((702, 1018), (720, 1028), (745, 1028), (765, 1010), INK, 4)
for x, y in [(615, 980), (640, 990), (760, 990), (785, 980)]:
    ellipse((x-4, y-4, x+4, y+4), INK, None)
curve((585, 990), (530, 980), (490, 960), (450, 958), INK, 4)
curve((585, 1010), (530, 1015), (490, 1030), (455, 1045), INK, 4)
curve((815, 990), (865, 980), (900, 960), (945, 958), INK, 4)
curve((815, 1012), (870, 1018), (905, 1035), (945, 1050), INK, 4)

# Coffee puddle spreads left from the tipped mug toward the cat.
poly([(1050, 1695), (1080, 1648), (1140, 1630), (1200, 1650),
      (1270, 1628), (1340, 1652), (1405, 1638), (1495, 1662),
      (1560, 1702), (1540, 1750), (1470, 1780), (1380, 1768),
      (1310, 1790), (1225, 1768), (1140, 1790), (1075, 1750)], COFFEE, INK, 8)
poly([(1105, 1690), (1150, 1660), (1210, 1672), (1260, 1655),
      (1320, 1680), (1385, 1660), (1460, 1690), (1495, 1715),
      (1440, 1735), (1370, 1720), (1310, 1745), (1230, 1725), (1150, 1745)], COFFEE_LIGHT, None)
curve((1100, 1735), (1140, 1750), (1180, 1745), (1210, 1735), "#d99156", 5)
ellipse((1290, 1720, 1315, 1732), "#e3a061", None)
ellipse((1400, 1690, 1425, 1702), "#e3a061", None)

# Sideways teal mug, with visible oval opening and dark coffee inside.
curve((1450, 1590), (1570, 1495), (1680, 1565), (1598, 1685), TEAL, 46)
curve((1450, 1590), (1570, 1495), (1680, 1565), (1598, 1685), INK, 9)
curve((1465, 1595), (1555, 1535), (1630, 1580), (1592, 1650), "#a1d7c9", 10)
poly([(1285, 1510), (1460, 1450), (1575, 1635), (1375, 1705)], TEAL, INK, 12)
poly([(1305, 1518), (1450, 1468), (1495, 1535), (1338, 1585)], "#246e72", INK, 7)
ellipse((1282, 1488, 1470, 1545), "#7bc4b6", INK, 8)
ellipse((1304, 1500, 1448, 1535), COFFEE, INK, 4)
curve((1325, 1510), (1360, 1500), (1400, 1505), (1430, 1515), "#b86e41", 5)
poly([(1320, 1560), (1355, 1550), (1430, 1660), (1385, 1680)], TEAL_LIGHT, None)
poly([(1340, 1610), (1368, 1600), (1395, 1645), (1365, 1655)], "#9bd4c6", None)

# Short trail of unmistakable pawprints between spill and stained paw.
def pawprint(cx, cy, scale=1.0, angle=0):
    a = math.radians(angle)
    def transform(x, y):
        x *= scale
        y *= scale
        return (cx + x*math.cos(a) - y*math.sin(a),
                cy + x*math.sin(a) + y*math.cos(a))
    for px, py, radius in [(-18, -14, 10), (0, -22, 11), (18, -13, 10), (0, 5, 18)]:
        tx, ty = transform(px, py)
        ellipse((tx-radius, ty-radius, tx+radius, ty+radius), COFFEE, None)


pawprint(1120, 1690, 1.0, 18)
pawprint(1040, 1595, 0.92, -12)
pawprint(970, 1690, 0.84, 18)
pawprint(895, 1605, 0.76, -12)
pawprint(830, 1665, 0.68, 14)

# Small droplets bridge mug and puddle; a few decorative flecks finish the scene.
ellipse((1250, 1590, 1275, 1625), COFFEE, None)
ellipse((1210, 1618, 1228, 1642), COFFEE, None)
ellipse((1320, 1600, 1338, 1622), COFFEE, None)
ellipse((1080, 1775, 1092, 1787), COFFEE_LIGHT, None)
ellipse((1510, 1740, 1522, 1752), COFFEE_LIGHT, None)

# Supersample edges, then write the required 1024 pixel image.
image = image.resize((1024, 1024), Image.Resampling.LANCZOS)
os.makedirs("/output", exist_ok=True)
image.save("/output/entry.png")
