"""Blocs ```figure des énoncés et des corrigés (textes FR et EN).

Usage : scripts/fiches/.venv/bin/python -I data/fiches/classiques-1spe-produit-scalaire/classiques/verif/figures.py
Affiche les blocs ; `assert_all.py` vérifie que les fichiers contiennent exactement ces blocs.
"""


def bloc(texte, en, descriptions):
    texte = texte.strip("\n")
    fr, ang = descriptions
    return texte.replace("@DESC", ang if en else fr)


def champ(en=False):
    """Unité : 10 m. B(6.6 ; 11.2), D(12.6 ; −3.2) : longueurs exactes de l'énoncé."""
    return bloc(
        """
```figure
fenetre: -1.5 ; 18 ; -5 ; 12.8
taille: moyenne
description: @DESC
---
A = point(0, 0, etiquette="gauche")
B = point(6.6, 11.2, etiquette="haut")
C = point(15, 0, etiquette="droite")
D = point(12.6, -3.2, etiquette="bas")
polygone(A, B, C, D, couleur="vert", remplissage="vert", opacite_fond=0.15, epaisseur=2)
segment(A, C, couleur="noir", trait="tirets")
texte(2.8, 6.1, "130 m", ancre="droite")
texte(11.3, 6.1, "140 m", ancre="gauche")
texte(14.4, -1.9, "40 m", ancre="gauche")
texte(5.8, -2.1, "130 m", ancre="haut")
texte(7, 0.5, "150 m", ancre="bas")
```
""",
        en,
        (
            "Un champ à quatre côtés ABCD et sa diagonale AC. AB mesure 130 m, BC 140 m, CD 40 m, DA 130 m et AC 150 m.",
            "A four-sided field ABCD and its diagonal AC. AB is 130 m, BC is 140 m, CD is 40 m, DA is 130 m and AC is 150 m.",
        ),
    )


def chaine(en=False):
    """Unité : 1 km. C et D placés par les vraies longueurs (vérifié dans assert_all.py)."""
    return bloc(
        """
```figure
fenetre: -1.5 ; 21 ; -2 ; 12
taille: grande
description: @DESC
---
A = point(0, 0, etiquette="bas-gauche")
B = point(10, 0, etiquette="bas")
C = point(6.447, 10.318, etiquette="haut")
D = point(19.411, 9.411, etiquette="droite")
polygone(A, B, C, couleur="bleu", epaisseur=2)
segment(B, D, couleur="orange", epaisseur=2)
segment(D, C, couleur="orange", epaisseur=2)
angle(B, A, C, couleur="bleu")
angle(C, B, A, couleur="bleu")
angle(D, B, C, couleur="orange")
angle(B, C, D, couleur="orange")
texte(2.7, 1.4, "58°")
texte(7.7, 1.5, "71°")
texte(10.6, 2.7, "64°")
texte(8.7, 8.6, "67°")
texte(5, -0.5, "10 km", ancre="haut")
```
""",
        en,
        (
            "Deux triangles ABC et BCD, de part et d'autre du côté commun BC. AB mesure 10 km. Dans le triangle ABC, l'angle en A mesure 58° et l'angle en B 71°. Dans le triangle BCD, l'angle en B mesure 64° et l'angle en C 67°.",
            "Two triangles ABC and BCD, on opposite sides of their common side BC. AB is 10 km. In triangle ABC, the angle at A is 58° and the angle at B is 71°. In triangle BCD, the angle at B is 64° and the angle at C is 67°.",
        ),
    )


def medianes(en=False, avec=True):
    texte = """
```figure
fenetre: -1.2 ; 8.8 ; -1 ; 6.4
taille: moyenne
description: @DESC
---
A = point(2, 5.4, etiquette="haut")
B = point(0, 0, etiquette="bas-gauche")
C = point(7.6, 1, etiquette="droite")
polygone(A, B, C, couleur="bleu", epaisseur=2)
I = point(3.8, 0.5, etiquette="aucune")
J = point(4.8, 3.2, etiquette="aucune")
K = point(1, 2.7, etiquette="aucune")
segment(A, I, couleur="orange", epaisseur=2)
segment(B, J, couleur="orange", epaisseur=2)
segment(C, K, couleur="orange", epaisseur=2)
texte(3.9, -0.1, "A'")
marque_segment(B, I)
marque_segment(I, C)
marque_segment(C, J, traits=2)
marque_segment(J, A, traits=2)
marque_segment(A, K, traits=3)
marque_segment(K, B, traits=3)
```
"""
    if not avec:
        texte = "\n".join(
            x for x in texte.split("\n") if not x.startswith(("I =", "J =", "K =", "segment", "marque", "texte"))
        )
    return bloc(
        texte,
        en,
        (
            "Un triangle ABC et ses trois médianes. A' est le milieu du côté BC.",
            "A triangle ABC and its three medians. A' is the midpoint of the side BC.",
        )
        if avec
        else ("Un triangle ABC quelconque.", "A triangle ABC of any shape."),
    )


def euler(en=False):
    """Axes tracés à la main : `axes: oui` écrit « O » à l'origine, or O est ici le centre du cercle."""
    return bloc(
        """
```figure
fenetre: -4.5 ; 7.5 ; -1.5 ; 7
axes: non
grille: oui
taille: moyenne
description: @DESC
---
droite(point(0, 0, visible=faux), point(1, 0, visible=faux), couleur="noir", epaisseur=1)
droite(point(0, 0, visible=faux), point(0, 1, visible=faux), couleur="noir", epaisseur=1)
texte(1, -0.45, "1")
texte(-0.35, 1, "1")
A = point(0, 6, etiquette="haut-droite")
B = point(-3, 0, etiquette="haut-gauche")
C = point(6, 0, etiquette="haut-droite")
polygone(A, B, C, couleur="bleu", epaisseur=2)
```
""",
        en,
        (
            "Dans un repère, le triangle de sommets A(0 ; 6), B(-3 ; 0) et C(6 ; 0).",
            "In a coordinate system, the triangle with vertices A(0 ; 6), B(-3 ; 0) and C(6 ; 0).",
        ),
    )


def euler_corrige(en=False):
    return bloc(
        """
```figure
fenetre: -4.2 ; 7.2 ; -4 ; 7.2
taille: grande
description: @DESC
---
A = point(0, 6, etiquette="haut-gauche")
B = point(-3, 0, etiquette="gauche")
C = point(6, 0, etiquette="droite")
O = point(1.5, 1.5, etiquette="bas-gauche")
G = point(1, 2, etiquette="bas-gauche")
H = point(0, 3, etiquette="aucune")
texte(0.75, 3.12, "H")
cercle(O, passant=A, couleur="gris")
polygone(A, B, C, couleur="bleu", epaisseur=2)
segment(A, point(0, 0, visible=faux), couleur="gris", trait="tirets")
segment(B, point(1.5, 4.5, visible=faux), couleur="gris", trait="tirets")
segment(C, point(-1.2, 3.6, visible=faux), couleur="gris", trait="tirets")
droite(O, H, couleur="orange", epaisseur=2)
```
""",
        en,
        (
            "Le triangle ABC, son cercle circonscrit de centre O et ses trois hauteurs, qui se coupent en H. Une droite passe par O, G et H.",
            "The triangle ABC, its circumscribed circle with centre O and its three altitudes, which meet at H. A line passes through O, G and H.",
        ),
    )


# (dossier FR, fichier) → bloc ; le dossier anglais (en, sol-en) contient la version anglaise.
FIGURES = {
    ("md", "C01-guided"): champ,
    ("md", "C01-autonomous"): champ,
    ("md", "C02-guided"): chaine,
    ("md", "C02-autonomous"): chaine,
    ("md", "C03-guided"): medianes,
    ("md", "C03-autonomous"): lambda en=False: medianes(en, avec=False),
    ("md", "C04-guided"): euler,
    ("md", "C04-autonomous"): euler,
    ("sol", "C04-guided"): euler_corrige,
    ("sol", "C04-autonomous"): euler_corrige,
}

if __name__ == "__main__":
    for (dossier, nom), fig in FIGURES.items():
        for en in (False, True):
            print(f"== {dossier}/{nom} {'EN' if en else 'FR'}\n{fig(en=en)}\n")
