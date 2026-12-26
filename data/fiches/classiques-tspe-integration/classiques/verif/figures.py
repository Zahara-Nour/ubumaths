"""Figures des énoncés (textes FR et EN) : coordonnées CALCULÉES.

Usage : python figures.py [--ecrire]
Sans option, affiche les blocs. Avec --ecrire, remplace dans md/ et en/ les blocs ```figure et ```courbe
existants. `assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""

import re
import sys
from math import sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent


def n(x):
    return f"{round(x, 3) + 0:g}"


def pt(x, y):
    return f"point({n(x)}, {n(y)}, visible=faux)"


def bloc(genre, entete, description, corps=""):
    return f"```{genre}\n{entete}\ndescription: {description}{corps}\n```"


def parabole(en=False):
    """C01 : y = x², corde de A(-1 ; 1) à B(2 ; 4), segment de parabole coloré."""
    d = (
        "The parabola with equation y = x² and the line (AB), where A(-1 ; 1) and B(2 ; 4) are on the parabola. The region between the chord [AB] and the parabola is shaded. C is the point of the parabola with x-coordinate 1/2."
        if en
        else "La parabole d'équation y = x² et la droite (AB), où A(-1 ; 1) et B(2 ; 4) sont sur la parabole. Le domaine compris entre la corde [AB] et la parabole est coloré. C est le point de la parabole d'abscisse 1/2."
    )
    c = 0.5
    return bloc(
        "courbe",
        "x: -3 ; 3\ny: -1 ; 6\ngrille: 1 ; 1\nf(x) = x^2   bleu\ng(x) = x+2   orange\n"
        f"aire: f ; g ; -1 ; 2\npoints: A(-1 ; 1), B(2 ; 4), C({n(c)} ; {n(c * c)})\ntaille: moyenne",
        d,
    )


def boule(en=False):
    """C02 : coupe de la boule (R = 2 unités), section à la hauteur z = 1.2, triangle rectangle 1.2 ; 1.6 ; 2."""
    R, z = 2, 1.2
    r = sqrt(R * R - z * z)
    lignes = [
        f"O = {pt(0, 0).replace(', visible=faux', '')}".replace(")", ', etiquette="bas-gauche")'),
        f"K = {pt(0, z)}",
        f"M = {pt(r, z)}",
        f"N = {pt(-r, z)}",
        'cercle(O, rayon=2, couleur="bleu", epaisseur=2)',
        f'segment({pt(0, -2.5)}, {pt(0, 2.5)}, couleur="gris", trait="tirets")',
        f'segment({pt(-R, 0)}, {pt(R, 0)}, couleur="gris", trait="tirets")',
        'segment(N, M, couleur="orange", epaisseur=3)',
        'segment(O, K, couleur="noir", epaisseur=2)',
        'segment(O, M, couleur="noir", epaisseur=2)',
        'angle(O, K, M, marque="carre", couleur="noir", arcRadiusPx=10)',
        f'texte({n(-0.2)}, {n(z / 2)}, "z")',
        f'texte({n(r / 2 + 0.2)}, {n(z / 2 - 0.12)}, "R")',
        f'texte({n(-r - 0.25)}, {n(z + 0.35)}, "{"cross-section" if en else "section"}", couleur="orange", ancre="droite")',
    ]
    d = (
        "The ball cut by a vertical plane through its centre O: a circle of radius R. At height z, the cross-section is seen from the side, as a horizontal chord. A right-angled triangle has as sides the height z, half of this chord, and a radius R as hypotenuse."
        if en
        else "La boule coupée par un plan vertical passant par son centre O : un cercle de rayon R. À la hauteur z, la section est vue de profil, comme une corde horizontale. Un triangle rectangle a pour côtés la hauteur z, la moitié de cette corde et, pour hypoténuse, un rayon R."
    )
    return bloc("figure", "fenetre: -3.6 ; 3.6 ; -2.6 ; 2.6\ntaille: moyenne", d, "\n---\n" + "\n".join(lignes))


def trompette(en=False):
    """C03 : profil y = 1/x et y = -1/x sur [1 ; 20]."""
    d = (
        "Profile of the horn: the curves y = 1/x and y = -1/x for x from 1 to 8, symmetrical about the x-axis. The region between them, shaded, gets thinner and thinner to the right."
        if en
        else "Profil de la trompette : les courbes y = 1/x et y = -1/x pour x de 1 à 8, symétriques par rapport à l'axe des abscisses. Le domaine entre les deux, coloré, s'amincit de plus en plus vers la droite."
    )
    return bloc(
        "courbe",
        "x: -1 ; 8\ny: -2 ; 2\ngrille: 1 ; 1\nf(x) = 1/x sur [1 ; 20]   bleu\ng(x) = -1/x sur [1 ; 20]   bleu\n"
        "aire: f ; g ; 1 ; 8\ntaille: moyenne",
        d,
    )


HX, HY = 1.4, 4  # C05 : unités de la figure pour 1 en abscisse et 1 en ordonnée


def rectangles(en=False):
    """C05 : y = 1/x et, sur [k ; k + 1], les rectangles de hauteurs 1/k et 1/(k + 1), k de 1 à 4."""
    q = lambda x, y: pt(HX * x, HY * y)  # noqa: E731
    lignes = []
    for k in range(1, 5):
        haut, bas = 1 / k, 1 / (k + 1)
        for h, coul, op in ((haut, "bleu", 0.12), (bas, "orange", 0.35)):
            coins = ", ".join(q(*c) for c in ((k, 0), (k + 1, 0), (k + 1, h), (k, h)))
            lignes.append(f'polygone({coins}, couleur="{coul}", remplissage="{coul}", opacite_fond={op})')
    xs = [0.85 + i * (5.4 - 0.85) / 40 for i in range(41)]
    for a, b in zip(xs, xs[1:]):
        lignes.append(f'segment({q(a, 1 / a)}, {q(b, 1 / b)}, couleur="noir", epaisseur=2)')
    lignes.append(f'vecteur({q(0, 0)}, {q(5.7, 0)}, couleur="gris")')
    lignes.append(f'vecteur({q(0, 0)}, {q(0, 1.25)}, couleur="gris")')
    lignes.append(f'segment({q(0, 1)}, {q(1, 1)}, couleur="gris", trait="tirets")')
    lignes += [f'texte({n(HX * k)}, -0.35, "{k}")' for k in range(1, 6)]
    lignes.append(f'texte(-0.3, {HY}, "1")')
    lignes.append('texte(-0.25, -0.35, "0")')
    d = (
        "The curve y = 1/x, decreasing. On each of the intervals from 1 to 2, 2 to 3, 3 to 4 and 4 to 5, a blue rectangle goes above the curve and an orange rectangle stays below it."
        if en
        else "La courbe y = 1/x, décroissante. Sur chacun des intervalles de 1 à 2, de 2 à 3, de 3 à 4 et de 4 à 5, un rectangle bleu dépasse la courbe et un rectangle orange reste en dessous."
    )
    return bloc("figure", "fenetre: -0.6 ; 8.2 ; -0.7 ; 5.2\ntaille: moyenne", d, "\n---\n" + "\n".join(lignes))


FIGURES = {"C01": parabole, "C02": boule, "C03": trompette, "C05": rectangles}


def attendus():
    """{fichier: [blocs]}."""
    return {
        f"{d}/{cle}-{v}": [fig(d == "en")]
        for d in ("md", "en")
        for cle, fig in FIGURES.items()
        for v in ("guided", "autonomous")
    }


MOTIF = re.compile(r"^( *)```(?:figure|courbe)\n.*?^ *```$", re.S | re.M)


def ecrire():
    for nom, blocs in attendus().items():
        f = DIR / f"{nom}.md"
        suite = iter(blocs)

        def remplace(m):
            return "\n".join(m[1] + ligne for ligne in next(suite).split("\n"))

        texte, k = MOTIF.subn(remplace, f.read_text())
        assert k == len(blocs), f"{nom} : {k} blocs, {len(blocs)} attendus"
        f.write_text(texte)


if __name__ == "__main__":
    if "--ecrire" in sys.argv:
        ecrire()
    else:
        for nom, blocs in attendus().items():
            print(f"== {nom}", *blocs, sep="\n")
