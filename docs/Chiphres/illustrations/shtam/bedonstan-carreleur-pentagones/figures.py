"""Figures SVG de l'article « bedonstan-carreleur-pentagones ».

Usage (depuis la racine du dépôt) :
    python3 docs/Chiphres/illustrations/shtam/bedonstan-carreleur-pentagones/figures.py
Écrit trois fichiers dans static/shtam/.
"""

import math
from pathlib import Path

OUT = Path("static/shtam")
INK = "#3c4043"
RED = "#d93025"
FONT = 'font-family="Helvetica, Arial, sans-serif"'


def pts(poly):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in poly)


def polygon(poly, fill, stroke=INK, width=1.5, extra=""):
    return f'<polygon points="{pts(poly)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"{extra}/>'


def svg(w, h, title, desc, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n'
        f"<title>{title}</title>\n<desc>{desc}</desc>\n"
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="18" fill="#ffffff"/>\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


def panel(cid, x, y, w, h, shapes):
    """Un cadre arrondi, les formes découpées à l'intérieur."""
    return [
        f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12"/></clipPath></defs>',
        f'<g clip-path="url(#{cid})">',
        *shapes,
        "</g>",
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{INK}" stroke-width="2"/>',
    ]


def label(x, y, text, size=17, weight="normal", color=INK):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="middle">{text}</text>'


def dot(x, y):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{RED}"/>'


# ---------- Figure 1 : les trois pavages réguliers ----------

def triangles(ox, oy, a):
    h = a * math.sqrt(3) / 2
    out = []
    P = lambda i, j: (ox + i * a + j * a / 2, oy + j * h)
    for j in range(-6, 7):
        for i in range(-8, 8):
            out.append(polygon([P(i, j), P(i + 1, j), P(i, j + 1)], "#e8f0fe"))
            out.append(polygon([P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], "#d2e3fc"))
    return out, (ox, oy)


def squares(ox, oy, a):
    out = []
    for j in range(-5, 6):
        for i in range(-5, 6):
            x, y = ox + i * a, oy + j * a
            fill = "#fef7e0" if (i + j) % 2 else "#fde293"
            out.append(polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill))
    return out, (ox, oy)


def hexagons(ox, oy, r):
    out = []
    w = math.sqrt(3) * r
    for j in range(-5, 6):
        for i in range(-6, 6):
            cx, cy = ox + w * (i + j / 2), oy + 1.5 * r * j
            hexa = [(cx + r * math.cos(math.radians(90 + 60 * k)), cy + r * math.sin(math.radians(90 + 60 * k))) for k in range(6)]
            out.append(polygon(hexa, "#fce8b2" if (i - j) % 3 else "#f9cb6b"))
    # un sommet où se rencontrent trois hexagones
    return out, (ox, oy - r)


def figure_reguliers():
    body = []
    specs = [
        (triangles, 46, "Triangles", "6 × 60° = 360°"),
        (squares, 46, "Carrés", "4 × 90° = 360°"),
        (hexagons, 30, "Hexagones", "3 × 120° = 360°"),
    ]
    for k, (fn, size, name, calc) in enumerate(specs):
        x = 20 + k * 210
        cx, cy = x + 100, 120
        shapes, (vx, vy) = fn(cx, cy, size)
        body += panel(f"p{k}", x, 20, 200, 200, shapes + [dot(vx, vy)])
        body.append(label(x + 100, 252, name, 18, "bold"))
        body.append(label(x + 100, 276, calc))
    return svg(
        660, 300,
        "Les trois pavages réguliers",
        "Trois pavages du plan par un seul polygone régulier : triangles équilatéraux, carrés, hexagones. "
        "Autour de chaque sommet, marqué en rouge, les angles font 360 degrés : 6 fois 60, 4 fois 90, 3 fois 120.",
        body,
    )


# ---------- Figure 2 : trois ou quatre pentagones autour d'un point ----------

def pentagon_at(o, phi, a):
    """Pentagone régulier de côté a, de sommet o, ses deux côtés partant de o dans les directions phi et phi+108°."""
    p = [o]
    x, y = o
    for k in range(4):
        t = math.radians(phi + 72 * k)
        x, y = x + a * math.cos(t), y - a * math.sin(t)
        p.append((x, y))
    return p


def figure_pentagones():
    a = 78
    theta0 = 108  # le trou de 36° est centré vers le haut
    fills = ["#e6f4ea", "#ceead6", "#a8dab5"]
    body = []
    for k, title in enumerate(["3 pentagones : il reste un trou", "4 pentagones : ils se chevauchent"]):
        x = 20 + k * 320
        o = (x + 150, 175)
        shapes = [polygon(pentagon_at(o, theta0 + 108 * i, a), fills[i], width=2) for i in range(3)]
        if k == 0:
            t1, t2 = math.radians(theta0 + 324), math.radians(theta0 + 360)
            far = 2.2 * a
            wedge = [o, (o[0] + far * math.cos(t1), o[1] - far * math.sin(t1)), (o[0] + far * math.cos(t2), o[1] - far * math.sin(t2))]
            shapes.insert(0, polygon(wedge, "#fad2cf", stroke="none", width=0))
            shapes.append(label(o[0], o[1] - 105, "36°", 20, "bold", RED))
        else:
            shapes.append(polygon(pentagon_at(o, theta0 + 324, a), RED, stroke=RED, width=2, extra=' fill-opacity="0.35"'))
        shapes.append(dot(*o))
        body += panel(f"q{k}", x, 20, 300, 260, shapes)
        body.append(label(x + 150, 310, title, 18))
    return svg(
        660, 330,
        "Des pentagones réguliers autour d'un point",
        "À gauche, trois pentagones réguliers autour d'un point : 3 fois 108 font 324 degrés, il reste un trou de 36 degrés. "
        "À droite, un quatrième pentagone, en rouge, chevauche le premier : 4 fois 108 font 432 degrés, plus que 360.",
        body,
    )


# ---------- Figure 3 : un pentagone non régulier qui pave le plan ----------

def figure_caire():
    s = (-2 + math.sqrt(28)) / 6  # tous les côtés égaux
    u = 34
    ox, oy = 330, 190
    colors = ["#e8f0fe", "#fef7e0", "#e6f4ea", "#fce8e6"]
    local = [(s, 0), (1, -1), (2, -s), (2, s), (1, 1)]
    shapes = []
    for j in range(-6, 7):
        for i in range(-10, 11):
            cx, cy = 2 * i, 2 * j
            horizontal = (i + j) % 2 == 0
            for rot in ((0, 180) if horizontal else (90, 270)):
                t = math.radians(rot)
                c, sn = math.cos(t), math.sin(t)
                poly = [(ox + u * (cx + c * x - sn * y), oy + u * (cy + sn * x + c * y)) for x, y in local]
                shapes.append(polygon(poly, colors[rot // 90], width=2))
    body = panel("c", 20, 20, 620, 340, shapes)
    return svg(
        660, 380,
        "Un pentagone non régulier qui pave le plan",
        "Pavage du Caire : des pentagones tous identiques, aux côtés égaux mais aux angles différents (deux angles droits, deux angles d'environ 114 degrés et un d'environ 131 degrés), "
        "recouvrent le plan sans trou ni chevauchement.",
        body,
    )


OUT.joinpath("pavages-reguliers.svg").write_text(figure_reguliers())
OUT.joinpath("pentagones-trou.svg").write_text(figure_pentagones())
OUT.joinpath("pavage-du-caire.svg").write_text(figure_caire())
print("ok")
