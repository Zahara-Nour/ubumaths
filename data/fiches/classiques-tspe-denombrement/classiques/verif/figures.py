"""Figures de la fiche : blocs ```figure calculés, une fois par langue.

`attendus()` rend, pour chaque fichier qui en contient, la liste de ses blocs. `assert_all.py` compare.
Pour réécrire les figures des fichiers après une retouche : python -I figures.py --ecrire
"""

import itertools
import math
import re
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent
MOTIF = re.compile(r"^( *)```figure\n.*?\n\1```", re.S | re.M)

CHEMIN = "DHHDDHDDHD"
TROIS, QUATRE = (80, 200, 320), (50, 140, 215, 320)
CINQ, SIX = (63, 133, 208, 283, 356), (5, 57, 130, 180, 248, 299)
POINTS_CARRE = ((0.7, 3.3), (3.1, 3.4), (0.9, 0.9), (2.5, 1.4), (3.4, 0.6))


def f(x):
    t = f"{x:.3f}".rstrip("0").rstrip(".")
    return "0" if t == "-0" else t


def pt(p):
    return f"point({f(p[0])}, {f(p[1])}, visible=faux)"


def trait(p, q, style):
    return f"segment({pt(p)}, {pt(q)}, {style})"


def place(angles, cx=0, r=2):
    return [(cx + r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in angles]


def croisement(a, b, c, d):
    """Intersection des droites (ab) et (cd)."""
    den = (a[0] - b[0]) * (c[1] - d[1]) - (a[1] - b[1]) * (c[0] - d[0])
    u, v = a[0] * b[1] - a[1] * b[0], c[0] * d[1] - c[1] * d[0]
    return ((u * (c[0] - d[0]) - (a[0] - b[0]) * v) / den, (u * (c[1] - d[1]) - (a[1] - b[1]) * v) / den)


def croisements(points):
    """Quatre points du cercle, pris dans l'ordre : les diagonales joignent le 1er au 3e et le 2e au 4e."""
    return [croisement(a, c, b, d) for a, b, c, d in itertools.combinations(points, 4)]


def disque(angles, cx, nom):
    p = place(angles, cx)
    lignes = [f'cercle({pt((cx, 0))}, rayon=2, couleur="noir")']
    lignes += [trait(a, b, 'couleur="bleu"') for a, b in itertools.combinations(p, 2)]
    lignes += [f'{nom}{i} = point({f(x)}, {f(y)}, etiquette="aucune", couleur="noir")' for i, (x, y) in enumerate(p, 1)]
    return lignes


def bloc(fenetre, taille, description, lignes):
    return "\n".join(["```figure", f"fenetre: {fenetre}", f"taille: {taille}", f"description: {description}", "---", *lignes, "```"])


def grille(en):
    lignes = [trait((i, 0), (i, 4), 'couleur="gris"') for i in range(7)]
    lignes += [trait((0, j), (6, j), 'couleur="gris"') for j in range(5)]
    x = y = 0
    for pas in CHEMIN:
        suivant = (x + 1, y) if pas == "D" else (x, y + 1)
        lignes.append(trait((x, y), suivant, 'couleur="orange", epaisseur=3'))
        x, y = suivant
    lignes += [
        'O = point(0, 0, etiquette="bas-gauche", couleur="noir")',
        'A = point(4, 2, etiquette="bas-droite", couleur="bleu")',
        'B = point(6, 4, etiquette="haut-droite", couleur="noir")',
    ]
    d = (
        "A grid 6 squares wide and 4 squares high. The point O is at the bottom left, B at the top right, and A is 4 squares to the right of O and 2 squares above it. An orange path goes from O to B along the lines, without going through A."
        if en
        else "Un quadrillage de 6 carreaux de large et 4 de haut. Le point O est en bas à gauche, B en haut à droite, et A est à 4 carreaux à droite et 2 au-dessus de O. Un chemin orange va de O à B le long des lignes, sans passer par A."
    )
    return bloc("-0.8 ; 6.8 ; -0.8 ; 4.8", "moyenne", d, lignes)


def deux(en):
    lignes = disque(TROIS, 0, "A") + disque(QUATRE, 5, "B")
    lignes += ['texte(0, -2.5, "n = 3", couleur="noir")', 'texte(5, -2.5, "n = 4", couleur="noir")']
    d = (
        "Two circles side by side. On the first, 3 points and the 3 chords that join them. On the second, 4 points and the 6 chords that join them."
        if en
        else "Deux cercles côte à côte. Sur le premier, 3 points et les 3 cordes qui les relient. Sur le second, 4 points et les 6 cordes qui les relient."
    )
    return bloc("-2.4 ; 7.4 ; -3 ; 2.4", "grande", d, lignes)


def seul(angles, en):
    n = len(angles)
    x = croisements(place(angles))
    lignes = disque(angles, 0, "A")
    lignes += [f'C{i} = point({f(a)}, {f(b)}, etiquette="aucune", couleur="orange")' for i, (a, b) in enumerate(x, 1)]
    cordes = n * (n - 1) // 2
    d = (
        f"A circle with {n} points on it and the {cordes} chords that join them. The {len(x)} crossings inside the disc are marked in orange."
        if en
        else f"Un cercle, {n} points sur ce cercle et les {cordes} cordes qui les relient. Les {len(x)} croisements à l'intérieur du disque sont marqués en orange."
    )
    return bloc("-2.2 ; 2.2 ; -2.2 ; 2.2", "moyenne" if n == 5 else "grande", d, lignes)


def carre(en):
    lignes = [trait(a, b, 'couleur="noir", epaisseur=2') for a, b in (((0, 0), (4, 0)), ((4, 0), (4, 4)), ((4, 4), (0, 4)), ((0, 4), (0, 0)))]
    lignes += [trait((2, 0), (2, 4), 'couleur="noir", trait="tirets"'), trait((0, 2), (4, 2), 'couleur="noir", trait="tirets"')]
    lignes.append(trait(POINTS_CARRE[3], POINTS_CARRE[4], 'couleur="orange", epaisseur=2'))
    lignes += [f'P{i} = point({f(x)}, {f(y)}, etiquette="aucune", couleur="bleu")' for i, (x, y) in enumerate(POINTS_CARRE, 1)]
    d = (
        "A square divided into 4 equal squares by dashed lines, with 5 points. Two of the points, joined by an orange segment, are in the same small square, at the bottom right."
        if en
        else "Un carré partagé en 4 carrés égaux par des tirets, avec 5 points. Deux des points, reliés par un segment orange, sont dans le même petit carré, en bas à droite."
    )
    return bloc("-0.4 ; 4.4 ; -0.4 ; 4.4", "petite", d, lignes)


def attendus():
    r = {}
    for en in (False, True):
        enonce, corrige = ("en", "sol-en") if en else ("md", "sol")
        for v in ("guided", "autonomous"):
            r[f"{enonce}/C05-{v}"] = [grille(en)]
            r[f"{enonce}/C07-{v}"] = [deux(en)]
            r[f"{corrige}/C07-{v}"] = [seul(CINQ, en), seul(SIX, en)]
        r[f"{corrige}/C08-guided"] = [carre(en)]
    return r


if __name__ == "__main__" and "--ecrire" in sys.argv:
    for nom, blocs in attendus().items():
        chemin = DIR / f"{nom}.md"
        suite = iter(blocs)
        texte = MOTIF.sub(
            lambda m: "\n".join(m[1] + ligne for ligne in next(suite).split("\n")), chemin.read_text()
        )
        assert next(suite, None) is None, nom
        chemin.write_text(texte)
