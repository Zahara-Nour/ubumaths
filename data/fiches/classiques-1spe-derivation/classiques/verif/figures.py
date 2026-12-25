"""Blocs ```figure et ```courbe des énoncés (textes FR et EN).

Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-derivation/classiques/verif/figures.py
Affiche les blocs ; `assert_all.py` vérifie que les énoncés contiennent exactement ces blocs.
"""


def bloc(texte, en, fr_vers_en):
    texte = texte.strip("\n")
    if en:
        for fr, ang in fr_vers_en.items():
            assert fr in texte, fr
            texte = texte.replace(fr, ang)
    return texte


def newton(en=False):
    return bloc(
        """
```courbe
x: 0 ; 2.5
y: -4 ; 8
grille: 1 ; 2
f(x) = x^3 - 2 sur ]0 ; 2.5]   bleu   nom=C_f
tangente: f ; 2
taille: moyenne
description: Courbe de la fonction f et sa tangente au point d'abscisse 2 ; la tangente coupe l'axe des abscisses un peu à droite de la courbe.
```
""",
        en,
        {
            "Courbe de la fonction f et sa tangente au point d'abscisse 2 ; la tangente coupe l'axe des abscisses un peu à droite de la courbe.": "Curve of the function f and its tangent at the point with x-coordinate 2; the tangent crosses the x-axis slightly to the right of the curve."
        },
    )


def miroir(en=False, beta=True):
    """Parabole y = x²/4, M d'abscisse 2.6 (autre que celle de l'exemple), tangente, F, T, rayon vertical."""
    texte = """
```figure
fenetre: -3.4 ; 4 ; -2.3 ; 3.9
axes: oui
graduations: non
taille: grande
description: Une parabole, son point M et la tangente en M, qui coupe l'axe des ordonnées en T. Le point F est sur l'axe des ordonnées. Un rayon vertical descend jusqu'en M. Les angles à comparer sont marqués.
---
pour i de 0 a 30:
    P[i] = point(-3.75 + i/4, (-3.75 + i/4)^2/4, visible=faux)
pour i de 0 a 29:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
F = point(0, 1, etiquette="gauche")
T = point(0, -1.69, etiquette="gauche")
M = point(2.6, 1.69, etiquette="bas-droite")
D = point(3.6, 2.99, visible=faux)
S = point(2.6, 3.8, visible=faux)
R = point(2.6, 3.2, visible=faux)
droite(T, M, couleur="orange", epaisseur=2)
segment(S, M, couleur="rouge", epaisseur=2)
segment(R, point(2.5, 3.4, visible=faux), couleur="rouge", epaisseur=2)
segment(R, point(2.7, 3.4, visible=faux), couleur="rouge", epaisseur=2)
segment(F, M, couleur="noir", trait="tirets")
angle(D, M, S, couleur="rouge")
angle(M, T, F, couleur="noir", marque="arcs2")
angle(F, M, T, couleur="noir")
texte(2.95, 2.82, "α")
texte(0.3, -0.8, "β")
texte(1.55, 1.03, "γ")
texte(2.05, 3.5, "rayon")
```
"""
    if not beta:
        texte = "\n".join(x for x in texte.split("\n") if "β" not in x and "arcs2" not in x)
    return bloc(
        texte,
        en,
        {
            "Une parabole, son point M et la tangente en M, qui coupe l'axe des ordonnées en T. Le point F est sur l'axe des ordonnées. Un rayon vertical descend jusqu'en M. Les angles à comparer sont marqués.": "A parabola, a point M on it and the tangent at M, which crosses the y-axis at T. The point F is on the y-axis. A vertical ray comes down to M. The angles to compare are marked.",
            '"rayon"': '"ray"',
        },
    )


def hyperbole(en=False):
    """y = 1/x et ses tangentes aux points d'abscisses 1/2 et 2, avec leurs triangles."""
    return bloc(
        """
```figure
fenetre: -0.5 ; 5 ; -0.5 ; 5
axes: oui
taille: moyenne
description: Une branche d'hyperbole et deux de ses tangentes. Chaque tangente forme avec les deux axes un triangle rectangle ; l'un est haut et étroit, l'autre est bas et large.
---
O = point(0, 0, etiquette="bas-gauche")
pour i de 0 a 40:
    P[i] = point(0.2 + 4.8*(i/40)^2, 1/(0.2 + 4.8*(i/40)^2), visible=faux)
pour i de 0 a 39:
    segment(P[i], P[i+1], couleur="bleu", epaisseur=2)
A1 = point(1, 0, visible=faux)
B1 = point(0, 4, visible=faux)
polygone(O, A1, B1, couleur="orange", remplissage="orange", opacite_fond=0.25)
A = point(4, 0, etiquette="bas")
B = point(0, 1, etiquette="gauche")
polygone(O, A, B, couleur="vert", remplissage="vert", opacite_fond=0.25)
M1 = point(0.5, 2, etiquette="aucune")
M = point(2, 0.5, etiquette="haut-droite")
```
""",
        en,
        {
            "Une branche d'hyperbole et deux de ses tangentes. Chaque tangente forme avec les deux axes un triangle rectangle ; l'un est haut et étroit, l'autre est bas et large.": "One branch of a hyperbola and two of its tangents. Each tangent forms a right-angled triangle with the two axes; one is tall and narrow, the other is low and wide."
        },
    )


def cubique(en=False):
    return bloc(
        """
```courbe
x: -2 ; 4
y: -5 ; 4
f(x) = x^3 - 3*x^2 + 1   bleu   nom=C_f
grille: 1 ; 1
taille: moyenne
description: Courbe de la fonction f : elle monte, descend, puis remonte.
```
""",
        en,
        {
            "Courbe de la fonction f : elle monte, descend, puis remonte.": "Curve of the function f: it goes up, down, then up again."
        },
    )


def cylindre(en=False):
    """Coupe par l'axe, hauteur 9 (pas la hauteur optimale)."""
    return bloc(
        """
```figure
fenetre: -8.8 ; 6.6 ; -6.4 ; 6.4
taille: moyenne
description: Coupe de la sphère et du cylindre par un plan contenant l'axe du cylindre : un cercle de centre O et un rectangle dont les quatre sommets sont sur le cercle. H est le centre d'une base, A un sommet du rectangle ; le triangle OHA est colorié.
---
O = point(0, 0, etiquette="bas")
H = point(0, 4.5, etiquette="haut")
A = point(3.968, 4.5, etiquette="haut-droite")
B = point(-3.968, 4.5, visible=faux)
C = point(-3.968, -4.5, visible=faux)
D = point(3.968, -4.5, visible=faux)
cercle(O, 6, couleur="noir")
polygone(O, H, A, couleur="orange", remplissage="orange", opacite_fond=0.3)
polygone(A, B, C, D, couleur="bleu", epaisseur=2)
angle(O, H, A, marque="carre", couleur="orange")
B1 = point(-7.2, 4.5, visible=faux)
C1 = point(-7.2, -4.5, visible=faux)
segment(B, B1, couleur="gris", trait="pointilles")
segment(C, C1, couleur="gris", trait="pointilles")
segment(B1, C1, couleur="noir")
segment(B1, point(-7.45, 3.9, visible=faux), couleur="noir")
segment(B1, point(-6.95, 3.9, visible=faux), couleur="noir")
segment(C1, point(-7.45, -3.9, visible=faux), couleur="noir")
segment(C1, point(-6.95, -3.9, visible=faux), couleur="noir")
texte(-7.9, 0, "x")
texte(1.9, 3.8, "r")
texte(2.6, 1.8, "6")
```
""",
        en,
        {
            "Coupe de la sphère et du cylindre par un plan contenant l'axe du cylindre : un cercle de centre O et un rectangle dont les quatre sommets sont sur le cercle. H est le centre d'une base, A un sommet du rectangle ; le triangle OHA est colorié.": "Cross-section of the sphere and the cylinder by a plane containing the axis of the cylinder: a circle with centre O and a rectangle whose four vertices are on the circle. H is the centre of one base, A is a vertex of the rectangle; the triangle OHA is shaded."
        },
    )


FIGURES = {
    "C01-guided": newton,
    "C01-autonomous": newton,
    "C02-guided": miroir,
    "C02-autonomous": lambda en=False: miroir(en, beta=False),
    "C03-guided": hyperbole,
    "C03-autonomous": hyperbole,
    "C05-guided": cubique,
    "C05-autonomous": cubique,
    "C04-guided": cylindre,
    "C04-autonomous": cylindre,
}

if __name__ == "__main__":
    for cle, fig in FIGURES.items():
        for en in (False, True):
            print(f"== {cle} {'EN' if en else 'FR'}\n{fig(en=en)}\n")
