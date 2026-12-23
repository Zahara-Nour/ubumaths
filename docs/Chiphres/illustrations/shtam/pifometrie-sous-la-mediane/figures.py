"""Figure SVG de l'article « pifometrie-sous-la-mediane ».

Usage (depuis la racine du dépôt) :
    python3 docs/Chiphres/illustrations/shtam/pifometrie-sous-la-mediane/figures.py
Écrit static/shtam/mediane-avant-apres.svg.
"""

from pathlib import Path

OUT = Path("static/shtam")
INK = "#3c4043"
GRID = "#bdbdbd"
RED = "#d93025"
BLUE = "#1a73e8"
GREEN = "#188038"
FONT = 'font-family="Helvetica, Arial, sans-serif"'

AVANT = [4, 6, 8, 9, 11, 13, 15]
APRES = [n + 3 for n in AVANT]
SEUIL = 10


def text(x, y, s, size=15, color=INK, anchor="middle", weight="normal"):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'


def line(x1, y1, x2, y2, color=INK, width=1.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}"{d}/>'


def figure():
    X0, X1 = 110, 630
    sx = lambda v: X0 + (X1 - X0) * v / 20
    YA, YB = 135, 355
    body = [
        '<defs><marker id="f" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
        f'<path d="M0,0 L10,5 L0,10 z" fill="{GRID}"/></marker></defs>'
    ]
    # seuil fixe
    body.append(line(sx(SEUIL), YA - 85, sx(SEUIL), YA + 8, GREEN, 2.5, "7 5"))
    body.append(line(sx(SEUIL), YA + 32, sx(SEUIL), YB + 8, GREEN, 2.5, "7 5"))
    body.append(text(sx(SEUIL) + 8, YA - 72, "seuil fixe : 10", 14, GREEN, anchor="start", weight="bold"))
    for y, notes, nom in ((YA, AVANT, "Avant"), (YB, APRES, "Après")):
        med = sorted(notes)[len(notes) // 2]
        body.append(line(X0, y, X1, y, INK, 2))
        for v in range(0, 21, 2):
            body.append(line(sx(v), y - 5, sx(v), y + 5, INK, 1.5))
            body.append(text(sx(v), y + 24, str(v), 13))
        body.append(text(30, y + 5, nom, 17, anchor="start", weight="bold"))
        body.append(line(sx(med), y - 40, sx(med), y + 8, RED, 3))
        # l'étiquette se place du côté opposé au seuil, pour ne pas être barrée
        if med < SEUIL:
            body.append(text(sx(med) + 6, y - 46, f"médiane : {med}", 14, RED, anchor="end", weight="bold"))
        else:
            body.append(text(sx(med) - 6, y - 46, f"médiane : {med}", 14, RED, anchor="start", weight="bold"))
        for v in notes:
            color = BLUE if v < med else ("#ffffff" if v > med else RED)
            stroke = BLUE if v != med else RED
            body.append(f'<circle cx="{sx(v):.1f}" cy="{y - 16:.1f}" r="9" fill="{color}" stroke="{stroke}" stroke-width="2.5"/>')
        dessous = sum(v < med for v in notes)
        dessus = sum(v > SEUIL for v in notes)
        body.append(text(X1, y + 50, f"{dessous} sous la médiane · {dessus} au-dessus de 10", 14, anchor="end"))
    for a, b in zip(AVANT, APRES):
        body.append(f'<line x1="{sx(a):.1f}" y1="{YA + 64:.1f}" x2="{sx(b):.1f}" y2="{YB - 64:.1f}" stroke="{GRID}" stroke-width="1.5" marker-end="url(#f)"/>')
    body.append(text(30, (YA + YB) / 2 + 5, "chacun gagne", 13, "#757575", anchor="start"))
    body.append(text(30, (YA + YB) / 2 + 23, "3 points", 13, "#757575", anchor="start"))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 430" width="660" height="430" {FONT}>\n'
        "<title>La médiane monte avec les notes</title>\n"
        "<desc>Les notes de sept Galopins avant le plan d'urgence (4, 6, 8, 9, 11, 13, 15) et après (7, 9, 11, 12, 14, 16, 18), "
        "chacun ayant gagné 3 points. La médiane passe de 9 à 12 : trois Galopins restent en dessous. "
        "Au-dessus du seuil fixe de 10, ils passent de trois à cinq.</desc>\n"
        '<rect x="0" y="0" width="660" height="430" rx="18" fill="#ffffff"/>\n' + "\n".join(body) + "\n</svg>\n"
    )


OUT.joinpath("mediane-avant-apres.svg").write_text(figure())
print("ok")
