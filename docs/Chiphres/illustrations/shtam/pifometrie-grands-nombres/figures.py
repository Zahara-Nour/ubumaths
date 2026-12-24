"""Figures SVG de l'article « pifometrie-grands-nombres ».

Usage (depuis la racine du dépôt) :
    python3 docs/Chiphres/illustrations/shtam/pifometrie-grands-nombres/figures.py
Simule 10 000 lancers d'une pièce équilibrée (graine choisie pour retrouver les
5 013 Face de l'article) et écrit deux fichiers dans static/shtam/.
"""

import math
import random
from pathlib import Path

OUT = Path("static/shtam")
INK = "#3c4043"
GRID = "#e0e0e0"
RED = "#d93025"
BLUE = "#1a73e8"
BAND = "#e8f0fe"
FONT = 'font-family="Helvetica, Arial, sans-serif"'
N = 10_000
FACES = 5_013


def lancers():
    """Premiers lancers d'une graine qui donne exactement FACES Face sur N."""
    seed = 0
    while True:
        rng = random.Random(seed)
        tirages = [rng.random() < 0.5 for _ in range(N)]
        if sum(tirages) == FACES:
            return tirages
        seed += 1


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


X0, X1, Y0, Y1 = 100, 630, 360, 40
NMIN = 10
sx = lambda n: X0 + (X1 - X0) * math.log10(n / NMIN) / math.log10(N / NMIN)
POINTS = sorted({max(NMIN, round(NMIN * (N / NMIN) ** (k / 400))) for k in range(401)})


def axe_x(body):
    for n in (10, 100, 1000, 10000):
        body.append(line(sx(n), Y0, sx(n), Y0 + 5))
        body.append(text(sx(n), Y0 + 22, nombre(n), 13))
    body.append(line(X0, Y0, X1, Y0, INK, 2))
    body.append(line(X0, Y0, X0, Y1, INK, 2))
    body.append(text((X0 + X1) / 2, Y0 + 46, "Nombre de lancers", 15, weight="bold"))


def axe_y_titre(body, titre):
    m = (Y0 + Y1) / 2
    body.append(f'<text x="24" y="{m:.1f}" font-size="15" font-weight="bold" fill="{INK}" text-anchor="middle" transform="rotate(-90 24 {m:.1f})">{titre}</text>')


def cumuls(t):
    c, out = 0, []
    for x in t:
        c += x
        out.append(c)
    return out


def figure_frequence(c):
    lo, hi = 20, 80
    sy = lambda v: Y0 - (Y0 - Y1) * (v - lo) / (hi - lo)
    body = []
    for v in range(lo, hi + 1, 10):
        body.append(line(X0, sy(v), X1, sy(v), GRID, 1))
        body.append(text(X0 - 8, sy(v) + 5, f"{v} %", 13, anchor="end"))
    up = [(sx(n), sy(min(hi, 50 + 100 / math.sqrt(n)))) for n in POINTS]
    dn = [(sx(n), sy(max(lo, 50 - 100 / math.sqrt(n)))) for n in reversed(POINTS)]
    body.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in up + dn)}" fill="{BAND}"/>')
    body.append(line(X0, sy(50), X1, sy(50), INK, 1.5, "6 5"))
    pts = " ".join(f"{sx(n):.1f},{sy(100 * c[n - 1] / n):.1f}" for n in POINTS)
    body.append(f'<polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="2.5"/>')
    body.append(f'<circle cx="{sx(N):.1f}" cy="{sy(100 * c[-1] / N):.1f}" r="5" fill="{BLUE}"/>')
    body.append(text(sx(N) - 8, sy(100 * c[-1] / N) - 14, "50,13 %", 14, BLUE, anchor="end", weight="bold"))
    body.append(text(sx(30), sy(73), "fréquence entre 50 % − 1/√n et 50 % + 1/√n", 13, "#1967d2", anchor="start"))
    body.append(text(sx(30), sy(73) + 18, "dans 95 % des cas", 13, "#1967d2", anchor="start"))
    axe_x(body)
    axe_y_titre(body, "Fréquence de Face")
    return svg(
        660, 430,
        "La fréquence de Face se resserre vers 50 %",
        "Fréquence de Face au fil de 10 000 lancers simulés d'une pièce équilibrée, échelle logarithmique. "
        "Au début, elle s'écarte beaucoup de 50 % ; ensuite, elle reste dans l'intervalle de fluctuation, qui se resserre, "
        "et finit à 50,13 % (5 013 Face).",
        body,
    )


def figure_ecart(c):
    lo, hi = -250, 250
    sy = lambda v: Y0 - (Y0 - Y1) * (v - lo) / (hi - lo)
    body = []
    for v in range(lo, hi + 1, 50):
        body.append(line(X0, sy(v), X1, sy(v), GRID, 1))
        body.append(text(X0 - 8, sy(v) + 5, ("+" if v > 0 else "") + nombre(v), 13, anchor="end"))
    up = [(sx(n), sy(2 * math.sqrt(n))) for n in POINTS]
    dn = [(sx(n), sy(-2 * math.sqrt(n))) for n in reversed(POINTS)]
    body.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in up + dn)}" fill="{BAND}"/>')
    body.append(line(X0, sy(0), X1, sy(0), INK, 1.5, "6 5"))
    pts = " ".join(f"{sx(n):.1f},{sy(2 * c[n - 1] - n):.1f}" for n in POINTS)
    body.append(f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
    e = 2 * c[-1] - N
    body.append(f'<circle cx="{sx(N):.1f}" cy="{sy(e):.1f}" r="5" fill="{RED}"/>')
    body.append(text(sx(N) - 8, sy(e) - 12, f"+{e}", 14, RED, anchor="end", weight="bold"))
    body.append(text(sx(12), sy(200), "écart habituel : jusqu'à 2 × √n", 13, "#1967d2", anchor="start"))
    body.append(text(sx(12), sy(200) + 18, "il s'élargit au lieu de se resserrer", 13, "#1967d2", anchor="start"))
    axe_x(body)
    axe_y_titre(body, "Face moins Pile")
    return svg(
        660, 430,
        "L'écart entre Face et Pile grandit",
        "Nombre de Face moins nombre de Pile au fil des mêmes 10 000 lancers, échelle logarithmique. "
        "La zone habituelle, jusqu'à 2 fois la racine carrée du nombre de lancers, s'élargit ; l'écart finit à +26.",
        body,
    )


c = cumuls(lancers())
OUT.joinpath("pile-face-frequence.svg").write_text(figure_frequence(c))
OUT.joinpath("pile-face-ecart.svg").write_text(figure_ecart(c))
print("ok", c[-1])
