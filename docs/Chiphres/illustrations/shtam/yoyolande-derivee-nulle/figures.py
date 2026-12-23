"""Figures SVG de l'article « yoyolande-derivee-nulle » (péage du pont de Sinusborg).

Usage (depuis la racine du dépôt) :
    python3 docs/Chiphres/illustrations/shtam/yoyolande-derivee-nulle/figures.py
Écrit deux fichiers dans static/shtam/.
"""

from pathlib import Path

OUT = Path("static/shtam")
INK = "#3c4043"
GRID = "#e0e0e0"
RED = "#d93025"
BLUE = "#1a73e8"
GREEN = "#188038"
FONT = 'font-family="Helvetica, Arial, sans-serif"'


def R(p):
    return p * (1500 - 50 * p)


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


def line(x1, y1, x2, y2, color=INK, width=1.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'


def nombre(n):
    return f"{n:,}".replace(",", " ").replace("-", "−")


# ---------- Figure 1 : la courbe de la recette ----------

def figure_courbe():
    X0, X1, Y0, Y1 = 100, 630, 370, 50
    PMIN, PMAX, RMIN, RMAX = 8, 22, 8500, 11500
    sx = lambda p: X0 + (X1 - X0) * (p - PMIN) / (PMAX - PMIN)
    sy = lambda r: Y0 - (Y0 - Y1) * (r - RMIN) / (RMAX - RMIN)
    body = []
    for r in range(9000, RMAX + 1, 500):
        body.append(line(X0, sy(r), X1, sy(r), GRID, 1))
        body.append(text(X0 - 8, sy(r) + 5, nombre(r), 13, anchor="end"))
    for p in range(PMIN, PMAX + 1):
        body.append(line(sx(p), Y0, sx(p), Y0 + 5))
        body.append(text(sx(p), Y0 + 22, str(p), 13))
    body.append(line(X0, Y0, X1, Y0, INK, 2))
    body.append(line(X0, Y0, X0, Y1, INK, 2))
    body.append(text((X0 + X1) / 2, Y0 + 46, "Péage (gidouilles)", 15, weight="bold"))
    body.append(f'<text x="24" y="{(Y0 + Y1) / 2:.1f}" font-size="15" font-weight="bold" fill="{INK}" text-anchor="middle" transform="rotate(-90 24 {(Y0 + Y1) / 2:.1f})">Recette par jour (gidouilles)</text>')
    pts = " ".join(f"{sx(p / 20):.1f},{sy(R(p / 20)):.1f}" for p in range(PMIN * 20, PMAX * 20 + 1))
    body.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    # même recette à 10 et à 20
    body.append(line(sx(10), sy(10000), sx(20), sy(10000), INK, 1.5, "6 5"))
    body.append(text(sx(15), sy(10000) + 22, "même recette à 10 et à 20 : 10 000", 14))
    # tangentes : pente positive à 11, nulle à 15, négative à 19
    for p, color, d in ((11, GREEN, 1.2), (19, GREEN, 1.2), (15, RED, 2)):
        slope = 1500 - 100 * p
        body.append(line(sx(p - d), sy(R(p) - slope * d), sx(p + d), sy(R(p) + slope * d), color, 2.5))
    for p in range(PMIN, PMAX + 1):
        body.append(f'<circle cx="{sx(p):.1f}" cy="{sy(R(p)):.1f}" r="4" fill="{BLUE}"/>')
    body.append(f'<circle cx="{sx(15):.1f}" cy="{sy(R(15)):.1f}" r="7" fill="{RED}"/>')
    body.append(text(sx(15), sy(R(15)) - 18, "Sommet : 15 gidouilles, 11 250 par jour", 14, RED, weight="bold"))
    body.append(text(sx(15), sy(R(15)) + 28, "pente nulle", 13, RED))
    body.append(text(sx(11) + 14, sy(R(11)) + 22, "la pente monte", 13, GREEN, anchor="start"))
    body.append(text(sx(19) - 14, sy(R(19)) + 22, "la pente descend", 13, GREEN, anchor="end"))
    return svg(
        660, 440,
        "La recette du pont selon le péage",
        "Courbe de la recette par jour selon le péage, de 8 à 22 gidouilles : elle monte, atteint son sommet à 15 gidouilles "
        "(11 250 gidouilles par jour), puis redescend. Au sommet, la tangente est horizontale. À 10 et à 20 gidouilles, la recette est la même, 10 000.",
        body,
    )


# ---------- Figure 2 : ce que rapporte chaque hausse ----------

def figure_gains():
    X0, X1, Ymid = 90, 630, 210
    scale = 0.32  # pixels par gidouille
    weeks = list(range(10, 20))
    bw = (X1 - X0) / len(weeks)
    body = []
    for g in (-400, -200, 200, 400):
        body.append(line(X0, Ymid - g * scale, X1, Ymid - g * scale, GRID, 1))
        body.append(text(X0 - 8, Ymid - g * scale + 5, ("+" if g > 0 else "") + nombre(g), 13, anchor="end"))
    for k, p in enumerate(weeks):
        gain = R(p + 1) - R(p)
        x = X0 + k * bw + 8
        h = abs(gain) * scale
        y = Ymid - h if gain > 0 else Ymid
        color = GREEN if gain > 0 else RED
        body.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw - 16:.1f}" height="{h:.1f}" fill="{color}" opacity="0.85"/>')
        ty = y - 8 if gain > 0 else y + h + 18
        body.append(text(x + (bw - 16) / 2, ty, ("+" if gain > 0 else "") + nombre(gain), 14, color, weight="bold"))
        body.append(text(x + (bw - 16) / 2, 388, f"{p}→{p + 1}", 13))
    body.append(line(X0, Ymid, X1, Ymid, INK, 2))
    body.append(text((X0 + X1) / 2, 414, "Hausse du péage (gidouilles)", 15, weight="bold"))
    body.append(f'<text x="24" y="{Ymid:.1f}" font-size="15" font-weight="bold" fill="{INK}" text-anchor="middle" transform="rotate(-90 24 {Ymid:.1f})">Gain de recette par jour</text>')
    return svg(
        660, 430,
        "Ce que rapporte chaque hausse du péage",
        "Gain de recette par jour pour chaque hausse d'une gidouille : +450, +350, +250, +150, +50, puis −50, −150, −250, −350, −450. "
        "Les gains diminuent régulièrement et deviennent négatifs après 15 gidouilles.",
        body,
    )


OUT.joinpath("peage-recette.svg").write_text(figure_courbe())
OUT.joinpath("peage-gains.svg").write_text(figure_gains())
print("ok")
