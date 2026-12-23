"""Figures SVG de l'article « bedonstan-nombre-d-or ».

Usage (depuis la racine du dépôt) :
    python3 docs/Chiphres/illustrations/shtam/bedonstan-nombre-d-or/figures.py
Écrit deux fichiers dans static/shtam/.
"""

import math
from pathlib import Path

OUT = Path("static/shtam")
INK = "#3c4043"
RED = "#d93025"
GOLD = "#f9ab00"
PHI = (1 + math.sqrt(5)) / 2
FONT = 'font-family="Helvetica, Arial, sans-serif"'


def svg(w, h, title, desc, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n'
        f"<title>{title}</title>\n<desc>{desc}</desc>\n"
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="18" fill="#ffffff"/>\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


def rect(x, y, w, h, fill, width=2):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{INK}" stroke-width="{width}"/>'


def label(x, y, text, size=17, weight="normal", color=INK, anchor="middle"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{text}</text>'


# ---------- Figure 1 : le rectangle d'or, découpé en carrés ----------

def figure_rectangle():
    H = 320
    x, y, w, h = 60.0, 60.0, PHI * H, float(H)
    fills = ["#fef7e0", "#fce8b2", "#fde293", "#f9cb6b"]
    squares, arcs = [], []
    for k in range(9):
        step = k % 4
        if step == 0:  # carré à gauche
            s = h
            squares.append((x, y, s))
            arcs.append(((x, y + s), (x + s, y), s))
            x, w = x + s, w - s
        elif step == 1:  # carré en haut
            s = w
            squares.append((x, y, s))
            arcs.append(((x, y), (x + s, y + s), s))
            y, h = y + s, h - s
        elif step == 2:  # carré à droite
            s = h
            squares.append((x + w - s, y, s))
            arcs.append(((x + w, y), (x + w - s, y + s), s))
            w = w - s
        else:  # carré en bas
            s = w
            squares.append((x, y + h - s, s))
            arcs.append(((x + w, y + h), (x, y + h - s), s))
            h = h - s
    body = [rect(sx, sy, s, s, fills[i % 4]) for i, (sx, sy, s) in enumerate(squares)]
    path = " ".join(
        (f"M{a[0]:.1f},{a[1]:.1f} " if i == 0 else "") + f"A{r:.1f},{r:.1f} 0 0 1 {b[0]:.1f},{b[1]:.1f}"
        for i, (a, b, r) in enumerate(arcs)
    )
    body.append(f'<path d="{path}" fill="none" stroke="{RED}" stroke-width="3"/>')
    W = PHI * H
    body.append(f'<rect x="60" y="60" width="{W:.1f}" height="{H}" fill="none" stroke="{INK}" stroke-width="3"/>')
    body.append(f'<line x1="60" y1="38" x2="{60 + W:.1f}" y2="38" stroke="{INK}" stroke-width="1.5"/>')
    body.append(label(60 + W / 2, 30, "1,618", 18, "bold"))
    body.append(label(45, 60 + H / 2 + 6, "1", 18, "bold", anchor="end"))
    body.append(label(60 + H / 2, 60 + H + 30, "1", 18, "bold"))
    body.append(label(60 + H + (W - H) / 2, 60 + H + 30, "0,618", 18, "bold", RED))
    return svg(
        660, 420,
        "Le rectangle d'or",
        "Un rectangle de 1,618 sur 1. On en retire un carré de 1 sur 1 : il reste un rectangle de 1 sur 0,618, "
        "qui a exactement la même forme, car 1 divisé par 0,618 donne encore 1,618. On recommence sans fin ; "
        "les quarts de cercle tracés dans les carrés successifs dessinent une spirale.",
        body,
    )


# ---------- Figure 2 : quatre rectangles, un seul au nombre d'or ----------

def figure_comparaison():
    H = 85
    items = [("Feuille A4", 29.7 / 21, "1,41"), ("Carte bancaire", 85.6 / 54, "1,59"), ("Nombre d'or", PHI, "1,618"), ("Écran 16/9", 16 / 9, "1,78")]
    body = []
    gap = 20
    total = sum(r * H for _, r, _ in items) + gap * (len(items) - 1)
    x = (660 - total) / 2
    for name, r, txt in items:
        w = r * H
        fill = "#fde293" if name == "Nombre d'or" else "#e8f0fe"
        body.append(rect(x, 30, w, H, fill))
        body.append(label(x + w / 2, 30 + H + 30, name, 16, "bold"))
        body.append(label(x + w / 2, 30 + H + 52, txt, 16))
        x += w + gap
    return svg(
        660, 200,
        "Quatre rectangles, un seul au nombre d'or",
        "Quatre rectangles de même hauteur : une feuille A4 (rapport 1,41), une carte bancaire (1,59), "
        "un rectangle d'or (1,618) et un écran 16/9 (1,78). À l'œil, la carte bancaire et le rectangle d'or se ressemblent beaucoup.",
        body,
    )


OUT.joinpath("rectangle-d-or.svg").write_text(figure_rectangle())
OUT.joinpath("rectangles-compares.svg").write_text(figure_comparaison())
print("ok")
