"""Figures SVG de l'article « pifometrie-faux-positifs ».

Usage (depuis la racine du dépôt) :
    python3 docs/Chiphres/illustrations/shtam/pifometrie-faux-positifs/figures.py
Écrit deux fichiers dans static/shtam/.
"""

import random
from pathlib import Path

OUT = Path("static/shtam")
INK = "#3c4043"
RED = "#d93025"
BLUE = "#1a73e8"
LIGHT = "#c6dafc"
GREY = "#9aa0a6"
FONT = 'font-family="Helvetica, Arial, sans-serif"'


def svg(w, h, title, desc, body):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>\n'
        f"<title>{title}</title>\n<desc>{desc}</desc>\n"
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="18" fill="#ffffff"/>\n'
        + "\n".join(body)
        + "\n</svg>\n"
    )


def text(x, y, s, size=15, color=INK, anchor="middle", weight="normal"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


# ---------- Figure 1 : les 1 098 suspects ----------

def figure_suspects():
    cols, step, r = 46, 12.4, 4.4
    n, coupables = 1098, 99
    rng = random.Random(7)
    rouges = set(rng.sample(range(n), coupables))
    x0, y0 = 45, 70
    body = [
        text(330, 36, "Les 1 098 suspects arrêtés", 18, weight="bold"),
    ]
    for i in range(n):
        x = x0 + (i % cols) * step
        y = y0 + (i // cols) * step
        color = RED if i in rouges else LIGHT
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/>')
    yl = y0 + (n // cols + 1) * step + 24
    body.append(f'<circle cx="150" cy="{yl - 5}" r="6" fill="{RED}"/>')
    body.append(text(162, yl, "99 vrais Conjurés", 15, RED, anchor="start", weight="bold"))
    body.append(f'<circle cx="370" cy="{yl - 5}" r="6" fill="{LIGHT}"/>')
    body.append(text(382, yl, "999 innocents", 15, BLUE, anchor="start", weight="bold"))
    return svg(
        660, yl + 26,
        "Les 1 098 suspects arrêtés",
        "Un point par suspect désigné par le test : 1 098 points, dont seulement 99 rouges, les vrais Conjurés, "
        "dispersés parmi 999 points bleu clair, les innocents accusés à tort. Moins d'un suspect sur dix est coupable.",
        body,
    )


# ---------- Figure 2 : l'arbre des effectifs ----------

def boite(x, y, w, h, lignes, fill="#ffffff", stroke=INK, color=INK, weight="normal"):
    out = [f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>']
    dy = 18
    y0 = y - (len(lignes) - 1) * dy / 2 + 5
    for k, l in enumerate(lignes):
        out.append(text(x, y0 + k * dy, l, 15, color, weight=weight if k == 0 else "normal"))
    return out


def branche(x1, y1, x2, y2, etiquette, side):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    out = [f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{GREY}" stroke-width="2"/>']
    dy = -8 if side == "haut" else 18
    out.append(text(mx, my + dy, etiquette, 13, "#5f6368"))
    return out


def figure_arbre():
    body = []
    body += boite(80, 210, 120, 56, ["100 000", "habitants"], weight="bold")
    body += branche(140, 200, 270, 110, "0,1 %", "haut")
    body += branche(140, 220, 270, 310, "99,9 %", "bas")
    body += boite(330, 110, 120, 56, ["100", "Conjurés"], weight="bold")
    body += boite(330, 310, 120, 56, ["99 900", "innocents"], weight="bold")
    body += branche(390, 100, 500, 55, "99 %", "haut")
    body += branche(390, 120, 500, 165, "1 %", "bas")
    body += branche(390, 300, 500, 255, "1 %", "haut")
    body += branche(390, 320, 500, 365, "99 %", "bas")
    body += boite(570, 55, 130, 50, ["99", "repérés"], fill="#fce8e6", stroke=RED, color=RED, weight="bold")
    body += boite(570, 165, 130, 50, ["1", "manqué"])
    body += boite(570, 255, 130, 50, ["999", "accusés à tort"], fill="#e8f0fe", stroke=BLUE, color=BLUE, weight="bold")
    body += boite(570, 365, 130, 50, ["98 901", "laissés en paix"])
    body.append(text(330, 420, "Suspects : 99 + 999 = 1 098, dont 99 coupables, soit environ 9 %.", 15, weight="bold"))
    return svg(
        660, 445,
        "L'arbre des effectifs du test",
        "Arbre : 100 000 habitants se partagent en 100 Conjurés (0,1 %) et 99 900 innocents (99,9 %). "
        "Parmi les Conjurés, le test en repère 99 et en manque 1. Parmi les innocents, il en accuse 999 à tort et en laisse 98 901 en paix. "
        "Les suspects sont 99 + 999 = 1 098, dont 99 coupables, soit environ 9 %.",
        body,
    )


OUT.joinpath("faux-positifs-suspects.svg").write_text(figure_suspects())
OUT.joinpath("faux-positifs-arbre.svg").write_text(figure_arbre())
print("ok")
