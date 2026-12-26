"""Blocs ```figure des énoncés et des corrigés (textes FR et EN) : coordonnées CALCULÉES.

Usage : python figures.py [--ecrire]
Sans option, affiche les blocs. Avec --ecrire, remplace dans md/, en/, sol/, sol-en/ les blocs
```figure existants, dans l'ordre. `assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""

import re
import sys
from math import cos, radians, sin, sqrt, tan
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent

# Angles et distance des énoncés : jamais la valeur optimale (60°, 53.1°, 2 m ; ni 4 m, même angle qu'à 1 m).
GOUTTIERE_DEG = 40
COULOIR_DEG = 40
TABLEAU_X = 5


def p(x, y):
    return f"{round(x, 3) + 0:g}, {round(y, 3) + 0:g}"


def cache(x, y):
    return f"point({p(x, y)}, visible=faux)"


def bloc(fenetre, taille, description, lignes):
    corps = "\n".join(lignes)
    return (
        f"```figure\nfenetre: {fenetre}\ntaille: {taille}\n"
        f"description: {description}\n---\n{corps}\n```"
    )


def section(deg):
    """Section de la gouttière, 10 cm = 2 unités : haut gauche, fond gauche, fond droit, haut droit."""
    dx, dy = 2 * cos(radians(deg)), 2 * sin(radians(deg))
    return [(-1 - dx, dy), (-1, 0), (1, 0), (1 + dx, dy)]


def gouttiere(en=False):
    s = section(GOUTTIERE_DEG)
    a = radians(GOUTTIERE_DEG)
    L = [f"S{i} = {cache(*q)}" for i, q in enumerate(s)]
    L += [
        "polygone(S0, S1, S2, S3, couleur=\"bleu\", epaisseur=0, remplissage=\"bleu\", opacite_fond=0.15)",
        "segment(S0, S3, couleur=\"bleu\", trait=\"pointilles\", epaisseur=2)",
        "segment(S0, S1, couleur=\"noir\", epaisseur=3)",
        "segment(S1, S2, couleur=\"noir\", epaisseur=3)",
        "segment(S2, S3, couleur=\"noir\", epaisseur=3)",
        f"H1 = {cache(2.7, 0)}",
        f"H2 = {cache(-2.7, 0)}",
        "segment(S2, H1, couleur=\"gris\", trait=\"tirets\")",
        "segment(S1, H2, couleur=\"gris\", trait=\"tirets\")",
        "angle(H1, S2, S3, couleur=\"rouge\")",
        "angle(S0, S1, H2, couleur=\"rouge\")",
        f"texte({p(1 + 0.8 * cos(a / 2), 0.8 * sin(a / 2))}, \"θ\", couleur=\"rouge\")",
        f"texte({p(-1 - 0.8 * cos(a / 2), 0.8 * sin(a / 2))}, \"θ\", couleur=\"rouge\")",
        "texte(0, -0.25, \"10 cm\")",
        f"texte({p(1 + 0.42 * (s[3][0] - 1) - 0.42, 0.42 * s[3][1] + 0.3)}, \"10 cm\")",
        f"texte({p(-1 - 0.42 * (s[3][0] - 1) + 0.42, 0.42 * s[3][1] + 0.3)}, \"10 cm\")",
    ]
    d = (
        "Cross-section of the gutter: a horizontal base of 10 cm and two raised sides of 10 cm. Each side makes the angle θ with the horizontal, drawn dashed. The dotted line at the top is the opening."
        if en
        else "Section de la gouttière : un fond horizontal de 10 cm et deux côtés relevés de 10 cm. Chaque côté fait l'angle θ avec l'horizontale, tracée en tirets. Le trait en pointillés, en haut, est l'ouverture."
    )
    return bloc("-3.1 ; 3.1 ; -0.6 ; 1.7", "moyenne", d, L)


def hexagone(en=False):
    """Figure du CORRIGÉ : la section à 60° et l'autre moitié de l'hexagone."""
    s = section(60)
    r3 = 2 * sin(radians(60))
    bas = s + [(1, 2 * r3), (-1, 2 * r3)]
    L = [f"S{i} = {cache(*q)}" for i, q in enumerate(bas)]
    L += [
        f"M = {cache(0, r3)}",
        "polygone(S0, S1, S2, S3, couleur=\"bleu\", epaisseur=0, remplissage=\"bleu\", opacite_fond=0.15)",
        "segment(S0, S3, couleur=\"bleu\", trait=\"tirets\", epaisseur=2)",
        "segment(S0, S1, couleur=\"noir\", epaisseur=3)",
        "segment(S1, S2, couleur=\"noir\", epaisseur=3)",
        "segment(S2, S3, couleur=\"noir\", epaisseur=3)",
        "segment(M, S1, couleur=\"bleu\", trait=\"tirets\")",
        "segment(M, S2, couleur=\"bleu\", trait=\"tirets\")",
        "segment(S3, S4, couleur=\"gris\", trait=\"pointilles\", epaisseur=2)",
        "segment(S4, S5, couleur=\"gris\", trait=\"pointilles\", epaisseur=2)",
        "segment(S5, S0, couleur=\"gris\", trait=\"pointilles\", epaisseur=2)",
        "texte(0, -0.25, \"10 cm\")",
        f"texte({p(-1, r3 + 0.22)}, \"10 cm\")",
        f"texte({p(1, r3 + 0.22)}, \"10 cm\")",
    ]
    d = (
        "The cross-section for the best angle, split into three equilateral triangles with side 10 cm. The other half of the regular hexagon is dotted."
        if en
        else "La section pour le meilleur angle, partagée en trois triangles équilatéraux de côté 10 cm. L'autre moitié de l'hexagone régulier est en pointillés."
    )
    return bloc("-2.6 ; 2.6 ; -0.6 ; 3.8", "moyenne", d, L)


def points_couloir(deg=COULOIR_DEG):
    """C = (1.08 ; 2.56) ; A sur y = 0, B sur x = 0, et C sur [AB]."""
    t = tan(radians(deg))
    return (1.08 + 2.56 / t, 0), (0, 2.56 + 1.08 * t), (1.08, 2.56)


def couloir(en=False):
    A, B, C = points_couloir()
    a = radians(COULOIR_DEG)
    mur = "couleur=\"noir\", epaisseur=3"
    L = [
        f"W0 = {cache(0, 0)}",
        f"segment({cache(0, 4.7)}, W0, {mur})",
        f"segment(W0, {cache(6, 0)}, {mur})",
        f"C = point({p(*C)}, etiquette=\"haut-droite\")",
        f"segment({cache(1.08, 4.7)}, C, {mur})",
        f"segment(C, {cache(6, 2.56)}, {mur})",
        f"A = point({p(*A)}, etiquette=\"bas\")",
        f"B = point({p(*B)}, etiquette=\"gauche\")",
        "segment(A, B, couleur=\"orange\", epaisseur=3)",
        "angle(B, A, W0, couleur=\"rouge\", arcRadiusPx=26)",
        f"texte({p(A[0] - 1.05 * cos(a / 2), 1.05 * sin(a / 2))}, \"θ\", couleur=\"rouge\")",
        f"vecteur({cache(5.1, 0)}, {cache(5.1, 2.56)}, couleur=\"bleu\")",
        f"vecteur({cache(5.1, 2.56)}, {cache(5.1, 0)}, couleur=\"bleu\")",
        "texte(5.7, 1.28, \"2.56 m\", couleur=\"bleu\")",
        f"vecteur({cache(0, 4.4)}, {cache(1.08, 4.4)}, couleur=\"bleu\")",
        f"vecteur({cache(1.08, 4.4)}, {cache(0, 4.4)}, couleur=\"bleu\")",
        "texte(1.72, 4.4, \"1.08 m\", couleur=\"bleu\")",
    ]
    d = (
        "The corridor seen from above. The horizontal part is 2.56 m wide, the vertical part is 1.08 m wide. The segment [AB] has A on the outer wall of the first part and B on the outer wall of the second, and touches the inner corner C. The angle θ is at A, between [AB] and the wall."
        if en
        else "Le couloir vu de dessus. La partie horizontale est large de 2.56 m, la partie verticale de 1.08 m. Le segment [AB] a son extrémité A sur le mur extérieur de la première partie, B sur celui de la seconde, et touche le coin intérieur C. L'angle θ est en A, entre [AB] et le mur."
    )
    return bloc("-0.6 ; 6.3 ; -0.6 ; 4.8", "moyenne", d, L)


def tableau(en=False):
    x = TABLEAU_X
    # directions de [OA) et [OB), pour placer θ sur la bissectrice
    na, nb = sqrt(x * x + 1), sqrt(x * x + 16)
    vx, vy = -x / na - x / nb, 1 / na + 4 / nb
    n = sqrt(vx * vx + vy * vy)
    L = [
        f"segment({cache(0, -0.6)}, {cache(0, 4.7)}, couleur=\"noir\", epaisseur=2)",
        "H = point(0, 0, etiquette=\"bas-gauche\")",
        "A = point(0, 1, etiquette=\"gauche\")",
        "B = point(0, 4, etiquette=\"gauche\")",
        f"O = point({p(x, 0)}, etiquette=\"droite\")",
        "segment(A, B, couleur=\"bleu\", epaisseur=5)",
        "segment(H, O, couleur=\"noir\", trait=\"tirets\")",
        "segment(O, A, couleur=\"orange\", epaisseur=2)",
        "segment(O, B, couleur=\"orange\", epaisseur=2)",
        "angle(O, H, A, marque=\"carre\", couleur=\"noir\", arcRadiusPx=10)",
        "angle(B, O, A, couleur=\"rouge\", arcRadiusPx=34)",
        f"texte({p(x + 1.35 * vx / n, 1.35 * vy / n)}, \"θ\", couleur=\"rouge\")",
        "texte(-0.5, 2.5, \"3 m\", couleur=\"bleu\")",
        "texte(-0.5, 0.5, \"1 m\")",
        f"texte({p(x / 2, -0.32)}, \"x\")",
    ]
    d = (
        "Side view. On the vertical wall, from bottom to top: H at eye level, A 1 m higher, B 3 m above A. The painting is the segment [AB]. The eye O is at the distance x from the wall, level with H. The angle θ is the angle AOB."
        if en
        else "Vue de côté. Sur le mur vertical, de bas en haut : H au niveau des yeux, A 1 m plus haut, B 3 m au-dessus de A. Le tableau est le segment [AB]. L'œil O est à la distance x du mur, au niveau de H. L'angle θ est l'angle AOB."
    )
    return bloc("-1 ; 5.6 ; -0.8 ; 4.8", "moyenne", d, L)


def cercle_cache(en=False):
    """Figure du CORRIGÉ : le cercle de centre I passe par A et B et touche l'axe des abscisses en M."""
    L = [
        f"segment({cache(0, -0.4)}, {cache(0, 5.2)}, couleur=\"noir\", epaisseur=2)",
        f"segment({cache(-0.6, 0)}, {cache(5.2, 0)}, couleur=\"noir\", trait=\"tirets\")",
        "I = point(2, 2.5, etiquette=\"droite\")",
        "cercle(I, 2.5, couleur=\"vert\", epaisseur=2)",
        "H = point(0, 0, etiquette=\"bas-gauche\")",
        "A = point(0, 1, etiquette=\"gauche\")",
        "B = point(0, 4, etiquette=\"gauche\")",
        "M = point(2, 0, etiquette=\"bas\")",
        "segment(A, B, couleur=\"bleu\", epaisseur=5)",
        "segment(M, A, couleur=\"orange\", epaisseur=2)",
        "segment(M, B, couleur=\"orange\", epaisseur=2)",
    ]
    d = (
        "The circle with centre I and radius 2.5 passes through A and B, on the wall. It touches the line at eye level at the single point M, 2 m from the wall."
        if en
        else "Le cercle de centre I et de rayon 2.5 passe par A et B, sur le mur. Il touche la droite des yeux au seul point M, à 2 m du mur."
    )
    return bloc("-0.9 ; 5.3 ; -0.7 ; 5.3", "moyenne", d, L)


def blocs(dossier, nom):
    """Liste ordonnée des blocs attendus dans <dossier>/<nom>.md."""
    en = dossier in ("en", "sol-en")
    if dossier in ("sol", "sol-en"):
        return {"C01-guided": [hexagone(en)], "C03-guided": [cercle_cache(en)]}.get(nom, [])
    return {"C01": [gouttiere(en)], "C02": [couloir(en)], "C03": [tableau(en)]}.get(nom[:3], [])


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
