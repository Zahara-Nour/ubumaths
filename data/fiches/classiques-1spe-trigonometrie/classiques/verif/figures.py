"""Blocs ```figure des énoncés et des corrigés (textes FR et EN) : coordonnées CALCULÉES.

Usage : python figures.py [--ecrire]
Sans option, affiche les blocs. Avec --ecrire, remplace dans md/, en/, sol/, sol-en/ les blocs
```figure existants, dans l'ordre. `assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""

import re
import sys
from math import cos, pi, radians, sin, sqrt
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent


def p(x, y):
    return f"{round(x, 3) + 0:g}, {round(y, 3) + 0:g}"


def bloc(fenetre, taille, description, lignes):
    corps = "\n".join(lignes)
    return (
        f"```figure\nfenetre: {fenetre}\ntaille: {taille}\n"
        f"description: {description}\n---\n{corps}\n```"
    )


def fleche(nom, x, y, c="orange"):
    """Pointe de flèche vers le bas, en (x ; y)."""
    return [
        f"segment({nom}, point({p(x - 0.13, y + 0.3)}, visible=faux), couleur=\"{c}\")",
        f"segment({nom}, point({p(x + 0.13, y + 0.3)}, visible=faux), couleur=\"{c}\")",
    ]


def terre(en=False):
    """Angle exagéré (35° au lieu de 7.2°) : l'énoncé le dit."""
    R, a = 4, radians(35)
    ax, ay = -R * sin(a), R * cos(a)
    haut = 6.6
    L = [
        f"arc(point(0, 0, visible=faux), rayon={R}, debut=25, fin=155, couleur=\"bleu\", epaisseur=2)",
        "O = point(0, 0, etiquette=\"bas\")",
        "S = point(0, 4, etiquette=\"bas-droite\")",
        f"A = point({p(ax, ay)}, etiquette=\"aucune\")",
        "texte(-2.42, 2.62, \"A\")",
        f"V = point({p(1.45 * ax, 1.45 * ay)}, visible=faux)",
        "segment(O, V, couleur=\"noir\", trait=\"tirets\")",
        "segment(O, S, couleur=\"noir\", trait=\"tirets\")",
    ]
    for i, x in enumerate([ax, ax / 2, 0, -ax / 2]):
        y = sqrt(R * R - x * x)
        L += [
            f"R{i} = point({p(x, haut)}, visible=faux)",
            f"segment(R{i}, point({p(x, y)}, visible=faux), couleur=\"orange\", epaisseur=2)",
            f"F{i} = point({p(x, 5.7)}, visible=faux)",
        ] + fleche(f"F{i}", x, 5.7)
    L += [
        "angle(R0, A, V, couleur=\"rouge\")",
        f"texte({p(ax - 0.42, ay + 1.35)}, \"α\", couleur=\"rouge\")",
        f"texte(2.75, 6.2, \"{'sunlight' if en else 'rayons'}\", couleur=\"orange\")",
        f"texte(-4.5, 5.2, \"{'vertical at A' if en else 'verticale en A'}\")",
    ]
    d = (
        "Cross-section of part of the Earth, with centre O. The rays of sunlight are parallel; one of them arrives at S along the line (OS). At A, the ray and the extended line (OA) form the angle α."
        if en
        else "Coupe d'une partie de la Terre, de centre O. Les rayons du Soleil sont parallèles ; l'un d'eux arrive en S en suivant la droite (OS). En A, le rayon et la droite (OA) prolongée forment l'angle α."
    )
    return bloc("-5.8 ; 4 ; -0.7 ; 6.8", "moyenne", d, L)


def montagne(en=False):
    R, H = 4, 1.2
    c = R / (R + H)
    s = sqrt(1 - c * c)
    tx, ty = R * s, R * c
    # prolongement de [MT] au-delà de T
    qx, qy = 1.35 * tx, (R + H) + 1.35 * (ty - R - H)
    b = 0.9
    L = [
        f"M1 = point({p(-b, sqrt(R * R - b * b))}, visible=faux)",
        f"M2 = point({p(b, sqrt(R * R - b * b))}, visible=faux)",
        f"M = point({p(0, R + H)}, etiquette=\"haut\")",
        "polygone(M1, M, M2, couleur=\"gris\", remplissage=\"gris\", opacite_fond=0.3)",
        "arc(point(0, 0, visible=faux), rayon=4, debut=25, fin=130, couleur=\"bleu\", epaisseur=2)",
        "O = point(0, 0, etiquette=\"bas\")",
        f"T = point({p(tx, ty)}, etiquette=\"haut-droite\")",
        f"Q = point({p(qx, qy)}, visible=faux)",
        f"N = point({p(3.6, R + H)}, visible=faux)",
        f"N1 = point({p(-1.5, R + H)}, visible=faux)",
        "segment(N1, N, couleur=\"noir\", trait=\"tirets\")",
        "segment(M, Q, couleur=\"orange\", epaisseur=2)",
        "segment(O, M, couleur=\"noir\")",
        "segment(O, T, couleur=\"noir\")",
        "angle(O, T, M, marque=\"carre\", couleur=\"noir\")",
        "angle(T, M, N, couleur=\"rouge\")",
        "texte(1.25, 4.72, \"β\", couleur=\"rouge\")",
        "texte(-0.25, 4.45, \"H\")",
        "texte(-0.3, 2.2, \"R\")",
        f"texte({p(tx / 2 + 0.3, ty / 2 - 0.15)}, \"R\")",
        f"texte(2.7, 5.5, \"{'horizontal' if en else 'horizontale'}\")",
    ]
    d = (
        "Cross-section of the Earth, not to scale: from the summit M of a mountain of height H, the line of sight touches the Earth at T. The triangle OTM is right-angled at T. The angle β is between the horizontal at M and the line of sight."
        if en
        else "Coupe de la Terre, sans respecter l'échelle : du sommet M d'une montagne de hauteur H, le regard touche la Terre en T. Le triangle OTM est rectangle en T. L'angle β est compris entre l'horizontale en M et le regard."
    )
    return bloc("-2.9 ; 4.3 ; -0.7 ; 6", "moyenne", d, L)


def poulies(en=False, construction=True):
    """Unité : 10 cm. Rayons 2.5 et 0.5, OO' = 4 : cos = 1/2."""
    G, r, d = 2.5, 0.5, 4
    c = (G - r) / d
    s = sqrt(1 - c * c)
    a = 60
    L = [
        "O = point(0, 0, etiquette=\"gauche\")",
        "O2 = point(4, 0, etiquette=\"aucune\")",
        f"T = point({p(G * c, G * s)}, etiquette=\"haut\")",
        f"T2 = point({p(d + r * c, r * s)}, etiquette=\"aucune\")",
        f"U = point({p(G * c, -G * s)}, visible=faux)",
        f"U2 = point({p(d + r * c, -r * s)}, visible=faux)",
        "cercle(O, 2.5, couleur=\"gris\", remplissage=\"gris\", opacite_fond=0.15)",
        "cercle(O2, 0.5, couleur=\"gris\", remplissage=\"gris\", opacite_fond=0.15)",
        "segment(T, T2, couleur=\"orange\", epaisseur=3)",
        "segment(U, U2, couleur=\"orange\", epaisseur=3)",
        f"arc(O, rayon=2.5, debut={a}, fin={360 - a}, couleur=\"orange\", epaisseur=3)",
        f"arc(O2, rayon=0.5, debut={-a}, fin={a}, couleur=\"orange\", epaisseur=3)",
        "segment(O, O2, couleur=\"noir\")",
        "segment(O, T, couleur=\"noir\")",
        "segment(O2, T2, couleur=\"noir\")",
        "angle(O, T, T2, marque=\"carre\", couleur=\"noir\", arcRadiusPx=12)",
        "texte(4.84, 0, \"O′\")",
        "texte(4.5, 0.7, \"T′\")",
    ]
    if construction:
        L += [
            f"H = point({p((G - r) * c, (G - r) * s)}, etiquette=\"gauche\")",
            "segment(H, O2, couleur=\"bleu\", trait=\"tirets\")",
            "angle(O, H, O2, marque=\"carre\", couleur=\"bleu\", arcRadiusPx=12)",
        ]
    if en:
        desc = "Two pulleys, a large one with centre O and a small one with centre O′, joined by a taut belt. The upper strand touches the large pulley at T and the small one at T′."
        if construction:
            desc += " H is on the radius [OT], and (O′H) is perpendicular to (OT)."
    else:
        desc = "Deux poulies, une grande de centre O et une petite de centre O′, reliées par une courroie tendue. Le brin du haut touche la grande poulie en T et la petite en T′."
        if construction:
            desc += " H est sur le rayon [OT], et (O′H) est perpendiculaire à (OT)."
    return bloc("-2.8 ; 5.2 ; -2.7 ; 2.8", "moyenne", desc, L)


def croisee(en=False, construction=True):
    """Unité : 10 cm. OO' = 6, somme des rayons 3 : cos = 1/2."""
    G, r, d = 2.5, 0.5, 6
    c = (G + r) / d
    s = sqrt(1 - c * c)
    a = 60
    L = [
        "O = point(0, 0, etiquette=\"gauche\")",
        "O2 = point(6, 0, etiquette=\"aucune\")",
        f"T = point({p(G * c, G * s)}, etiquette=\"aucune\")",
        "texte(0.75, 1.92, \"T\")",
        f"T2 = point({p(d - r * c, -r * s)}, etiquette=\"aucune\")",
        f"U = point({p(G * c, -G * s)}, visible=faux)",
        f"U2 = point({p(d - r * c, r * s)}, visible=faux)",
        "cercle(O, 2.5, couleur=\"gris\", remplissage=\"gris\", opacite_fond=0.15)",
        "cercle(O2, 0.5, couleur=\"gris\", remplissage=\"gris\", opacite_fond=0.15)",
        "segment(T, T2, couleur=\"orange\", epaisseur=3)",
        "segment(U, U2, couleur=\"orange\", epaisseur=3)",
        f"arc(O, rayon=2.5, debut={a}, fin={360 - a}, couleur=\"orange\", epaisseur=3)",
        f"arc(O2, rayon=0.5, debut={-180 + a}, fin={180 - a}, couleur=\"orange\", epaisseur=3)",
        "segment(O, O2, couleur=\"noir\")",
        "segment(O, T, couleur=\"noir\")",
        "segment(O2, T2, couleur=\"noir\")",
        "texte(6.84, 0, \"O′\")",
        "texte(5.55, -0.74, \"T′\")",
    ]
    if construction:
        L += [
            f"K = point({p((G + r) * c, (G + r) * s)}, etiquette=\"haut\")",
            "segment(T, K, couleur=\"bleu\", trait=\"tirets\")",
            "segment(K, O2, couleur=\"bleu\", trait=\"tirets\")",
        ]
    if en:
        desc = "The same pulleys, further apart, with a crossed belt: the strand from T, at the top of the large pulley, arrives at T′, at the bottom of the small one, after crossing (OO′)."
        if construction:
            desc += " The parallel to (TT′) through O′ meets the line (OT) at K, outside the pulley."
    else:
        desc = "Les mêmes poulies, plus éloignées, avec une courroie croisée : le brin qui part de T, en haut de la grande poulie, arrive en T′, en bas de la petite, après avoir traversé (OO′)."
        if construction:
            desc += " La parallèle à (TT′) passant par O′ coupe la droite (OT) en K, à l'extérieur de la poulie."
    return bloc("-2.8 ; 7.2 ; -2.7 ; 3.2", "grande", desc, L)


def quinze(en=False):
    L = [
        "A = point(0, 0, etiquette=\"bas\")",
        f"B = point({p(sqrt(3), 0)}, etiquette=\"bas\")",
        f"C = point({p(sqrt(3), 1)}, etiquette=\"haut\")",
        "D = point(-2, 0, etiquette=\"bas\")",
        "polygone(A, B, C, couleur=\"bleu\", remplissage=\"bleu\", opacite_fond=0.2, epaisseur=2)",
        "polygone(D, A, C, couleur=\"orange\", remplissage=\"orange\", opacite_fond=0.2, epaisseur=2)",
        "angle(A, B, C, marque=\"carre\", couleur=\"bleu\", arcRadiusPx=12)",
        "marque_segment(A, C, traits=2)",
        "marque_segment(A, D, traits=2)",
    ]
    d = (
        "A triangle ABC right-angled at B. The point D is on the line (AB), on the other side of A from B, and AD = AC. The segment [DC] completes the triangle ACD."
        if en
        else "Un triangle ABC rectangle en B. Le point D est sur la droite (AB), de l'autre côté de A par rapport à B, et AD = AC. Le segment [DC] complète le triangle ACD."
    )
    return bloc("-2.35 ; 2.1 ; -0.45 ; 1.4", "grande", d, L)


def pentagone(en=False, bissectrice=True):
    """Côté 1 agrandi 4 fois ; A en haut, sens trigonométrique."""
    R = 4 / (2 * sin(pi / 5))
    pts = [(R * cos(pi / 2 + 2 * k * pi / 5), R * sin(pi / 2 + 2 * k * pi / 5)) for k in range(5)]
    pos = ["haut", "gauche", "bas-gauche", "bas-droite", "droite"]
    L = [
        f"{n} = point({p(*q)}, etiquette=\"{e}\")" for n, q, e in zip("ABCDE", pts, pos)
    ]
    L += [
        "polygone(A, B, C, D, E, couleur=\"bleu\", epaisseur=2)",
        "segment(A, C, couleur=\"orange\", epaisseur=2)",
        "segment(A, D, couleur=\"orange\", epaisseur=2)",
    ]
    if bissectrice:
        x = (1 + sqrt(5)) / 2
        (xa, ya), (xd, yd) = pts[0], pts[3]
        t = 1 / x  # FA = 1, AD = x
        L += [
            f"F = point({p(xa + t * (xd - xa), ya + t * (yd - ya))}, etiquette=\"droite\")",
            "segment(C, F, couleur=\"rouge\", trait=\"tirets\", epaisseur=2)",
            "angle(D, C, F, couleur=\"rouge\", arcRadiusPx=22)",
            "angle(F, C, A, couleur=\"rouge\", arcRadiusPx=28)",
        ]
    if en:
        d = "A regular pentagon ABCDE and its two diagonals from A, [AC] and [AD]."
        if bissectrice:
            d += " The bisector of the angle at C of the triangle ACD, dashed, meets [AD] at F."
    else:
        d = "Un pentagone régulier ABCDE et ses deux diagonales issues de A, [AC] et [AD]."
        if bissectrice:
            d += " La bissectrice de l'angle en C du triangle ACD, en tirets, coupe [AD] en F."
    return bloc("-4 ; 4 ; -3.5 ; 4.1", "moyenne", d, L)


def construction_pentagone(en=False):
    """Figure du CORRIGÉ : la construction à la règle et au compas."""
    x = (sqrt(5) - 1) / 2
    pts = [(cos(2 * k * pi / 5), sin(2 * k * pi / 5)) for k in range(5)]
    # angle de P vu de K : 0° ; angle de J vu de K : atan2(1, 1/2)
    from math import atan2, degrees

    fin = round(degrees(atan2(1, 0.5)) + 8, 2)
    L = [
        "O = point(0, 0, etiquette=\"bas-gauche\")",
        "cercle(O, 1, couleur=\"noir\")",
        "segment(point(-1.15, 0, visible=faux), point(1.15, 0, visible=faux), couleur=\"noir\")",
        "segment(point(0, -1.15, visible=faux), point(0, 1.15, visible=faux), couleur=\"noir\")",
        "K = point(-0.5, 0, etiquette=\"bas\")",
        "J = point(0, 1, etiquette=\"haut-droite\")",
        "I = point(1, 0, etiquette=\"bas-droite\")",
        f"P = point({p(x, 0)}, etiquette=\"bas-droite\")",
        f"arc(K, rayon={sqrt(5) / 2:.4f}, debut=-8, fin={fin}, couleur=\"orange\", epaisseur=2)",
        f"segment(point({p(x / 2, -1.15)}, visible=faux), point({p(x / 2, 1.15)}, visible=faux), couleur=\"rouge\", trait=\"tirets\", epaisseur=2)",
    ]
    for k, q in enumerate(pts):
        L.append(f"S{k} = point({p(*q)}, visible=faux)")
    L += [
        "polygone(S0, S1, S2, S3, S4, couleur=\"bleu\", epaisseur=2)",
        f"M = point({p(*pts[1])}, etiquette=\"haut-droite\")",
        f"N = point({p(*pts[4])}, etiquette=\"bas-droite\")",
    ]
    d = (
        "The unit circle, the points K, J and P, the arc with centre K from J to P, the dashed perpendicular bisector of [OP], which meets the circle at M and N, and the regular pentagon obtained."
        if en
        else "Le cercle trigonométrique, les points K, J et P, l'arc de centre K qui va de J à P, la médiatrice de [OP] en tirets, qui coupe le cercle en M et N, et le pentagone régulier obtenu."
    )
    return bloc("-1.3 ; 1.4 ; -1.3 ; 1.4", "moyenne", d, L)


def blocs(dossier, nom):
    """Liste ordonnée des blocs attendus dans <dossier>/<nom>.md."""
    en = dossier in ("en", "sol-en")
    g = nom.endswith("guided")
    if dossier in ("sol", "sol-en"):
        return [construction_pentagone(en)] if nom.startswith("C02") else []
    return {
        "C01": [terre(en), montagne(en)],
        "C03": [poulies(en, g), croisee(en, g)],
        "C04": [quinze(en)],
        "C02": [pentagone(en, g)],
    }[nom[:3]]


MOTIF = re.compile(r"^( *)```figure\n.*?^ *```$", re.M | re.S)


def indente(b, marge):
    return "\n".join(marge + ligne if ligne else ligne for ligne in b.split("\n"))


if __name__ == "__main__":
    for dossier in ("md", "en", "sol", "sol-en"):
        for f in sorted((DIR / dossier).glob("*.md")):
            attendus = blocs(dossier, f.stem)
            texte = f.read_text()
            trouves = MOTIF.findall(texte)
            assert len(trouves) == len(attendus), (dossier, f.stem, len(trouves), len(attendus))
            if "--ecrire" in sys.argv:
                it = iter(attendus)
                f.write_text(MOTIF.sub(lambda m: indente(next(it), m.group(1)), texte))
            else:
                print(f"== {dossier}/{f.name}", *attendus, sep="\n")
