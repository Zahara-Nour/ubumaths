"""Figures SVG de l'article « yoyolande-lapins-fibonacci ».

Usage (depuis la racine du dépôt) :
    python3 docs/Chiphres/illustrations/shtam/yoyolande-lapins-fibonacci/figures.py
Écrit deux fichiers dans static/shtam/.
"""

from pathlib import Path

OUT = Path("static/shtam")
INK = "#3c4043"
GRID = "#e0e0e0"
RED = "#d93025"
BLUE = "#1a73e8"
BROWN = "#8d6e63"
BEIGE = "#f3e5d8"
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


def line(x1, y1, x2, y2, color=INK, width=1.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'


def nombre(n):
    return f"{n:,}".replace(",", " ")


# ---------- Figure 1 : le registre du Prince, mois par mois ----------

def figure_registre():
    adults, young = [0, 1], [1, 0]
    for _ in range(4):
        total_prev = adults[-1] + young[-1]
        young.append(adults[-1])
        adults.append(total_prev)
    body = [
        text(30, 40, "Mois", 15, anchor="start", weight="bold"),
        text(120, 40, "Couples (● adulte, ○ jeune)", 15, anchor="start", weight="bold"),
        text(630, 40, "Total", 15, anchor="end", weight="bold"),
    ]
    totals = [a + y for a, y in zip(adults, young)]
    for m in range(6):
        y = 80 + m * 50
        body.append(line(20, y + 24, 640, y + 24, GRID, 1))
        body.append(text(55, y + 6, str(m + 1), 17, weight="bold"))
        x = 130
        for _ in range(adults[m]):
            body.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{BROWN}"/>')
            x += 30
        for _ in range(young[m]):
            body.append(f'<circle cx="{x}" cy="{y}" r="11" fill="{BEIGE}" stroke="{BROWN}" stroke-width="2.5"/>')
            x += 30
        if m >= 2:
            calc = f"{totals[m - 1]} + {totals[m - 2]} = {totals[m]}"
        else:
            calc = str(totals[m])
        body.append(text(630, y + 6, calc, 17, anchor="end", weight="bold"))
    body.append(text(330, 400, "Chaque mois : les couples du mois d'avant, plus un jeune par adulte.", 14))
    body.append(text(330, 422, "Les adultes sont tous les couples d'il y a deux mois.", 14))
    return svg(
        660, 445,
        "Les lapins du Prince, mois par mois",
        "Registre des six premiers mois. Mois 1 : un jeune couple. Mois 2 : il est adulte, un couple. Mois 3 : un adulte et un jeune, 2 couples. "
        "Mois 4 : deux adultes et un jeune, 3. Mois 5 : trois adultes et deux jeunes, 5. Mois 6 : cinq adultes et trois jeunes, 8. "
        "Chaque total est la somme des deux précédents.",
        body,
    )


# ---------- Figure 2 : Fibonacci contre la suite logistique ----------

def figure_croissances():
    N, K = 24, 1000
    fib = [1, 1]
    while len(fib) < N:
        fib.append(fib[-1] + fib[-2])
    logi = [1.0]
    for _ in range(N - 1):
        u = logi[-1]
        logi.append(u + 0.618 * u * (1 - u / K))
    X0, X1, Y0, Y1 = 90, 600, 360, 50
    YMAX = 1400
    sx = lambda n: X0 + (X1 - X0) * (n - 1) / (N - 1)
    sy = lambda v: Y0 - (Y0 - Y1) * v / YMAX
    body = []
    for v in range(0, YMAX + 1, 200):
        body.append(line(X0, sy(v), X1, sy(v), GRID, 1))
        body.append(text(X0 - 8, sy(v) + 5, nombre(v), 13, anchor="end"))
    for n in (1, 6, 12, 18, 24):
        body.append(line(sx(n), Y0, sx(n), Y0 + 5))
        body.append(text(sx(n), Y0 + 22, str(n), 13))
    body.append(line(X0, Y0, X1, Y0, INK, 2))
    body.append(line(X0, Y0, X0, Y1, INK, 2))
    body.append(text((X0 + X1) / 2, Y0 + 46, "Mois", 15, weight="bold"))
    body.append(f'<text x="24" y="{(Y0 + Y1) / 2:.1f}" font-size="15" font-weight="bold" fill="{INK}" text-anchor="middle" transform="rotate(-90 24 {(Y0 + Y1) / 2:.1f})">Nombre de couples</text>')
    body.append(line(X0, sy(K), X1, sy(K), INK, 1.5, "6 5"))
    body.append(text(X0 + 8, sy(K) - 8, "ce que le territoire peut nourrir : 1 000 couples", 13, anchor="start"))
    # Fibonacci : tracé jusqu'à sortir du cadre
    pts = []
    for n, v in enumerate(fib, start=1):
        if v > YMAX:
            # point de sortie, par interpolation
            n0, v0 = n - 1, fib[n - 2]
            t = (YMAX - v0) / (v - v0)
            pts.append((sx(n0 + t), sy(YMAX)))
            break
        pts.append((sx(n), sy(v)))
    body.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{RED}" stroke-width="3"/>')
    for x, y in pts[:-1]:
        body.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{RED}"/>')
    ex, ey = pts[-1]
    body.append(text(ex - 10, ey + 18, "Fibonacci : 46 368 au 24ᵉ mois", 14, RED, anchor="end", weight="bold"))
    lp = " ".join(f"{sx(n):.1f},{sy(v):.1f}" for n, v in enumerate(logi, start=1))
    body.append(f'<polyline points="{lp}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    for n, v in enumerate(logi, start=1):
        body.append(f'<circle cx="{sx(n):.1f}" cy="{sy(v):.1f}" r="3.5" fill="{BLUE}"/>')
    body.append(text(sx(22), sy(logi[21]) - 14, "suite logistique", 14, BLUE, weight="bold"))
    return svg(
        660, 430,
        "Croissance sans limite ou croissance freinée",
        "Nombre de couples sur 24 mois. En rouge, la suite de Fibonacci explose et sort du graphique avant le 17ᵉ mois (46 368 couples au 24ᵉ). "
        "En bleu, la suite logistique de Verhulst démarre de la même façon, puis ralentit et se stabilise autour de 1 000 couples, "
        "ce que le territoire peut nourrir.",
        body,
    )


OUT.joinpath("lapins-registre.svg").write_text(figure_registre())
OUT.joinpath("lapins-croissances.svg").write_text(figure_croissances())
print("ok")
