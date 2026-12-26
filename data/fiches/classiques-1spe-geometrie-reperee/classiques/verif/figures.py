"""Figures des énoncés et des corrigés — « Géométrie repérée · Grands classiques ».

Chaque fonction rend le bloc ```figure exact du markdown (FR, ou EN avec en=True) ;
assert_all.py vérifie que les fichiers contiennent ces blocs.
"""


def bloc(entete, desc_fr, desc_en, corps, textes=()):
    """textes : couples (français, anglais) à traduire dans le corps."""

    def rend(en=False):
        c = corps.strip("\n")
        for fr, ang in textes:
            c = c.replace(f'"{fr}"', f'"{ang if en else fr}"')
        return f"```figure\n{entete.strip()}\ndescription: {desc_en if en else desc_fr}\n---\n{c}\n```"

    return rend


bateaux = bloc(
    """fenetre: -1 ; 7.5 ; -1 ; 4
axes: oui
graduations: non
taille: moyenne""",
    "Les points A et B sur l'axe des abscisses, un point M au-dessus de l'axe, les segments MA et MB.",
    "The points A and B on the x-axis, a point M above the axis, the segments MA and MB.",
    """
A = point(0, 0, etiquette="bas-gauche")
B = point(6, 0, etiquette="bas")
M = point(5, 3, etiquette="haut")
segment(A, M, couleur="orange", epaisseur=2)
segment(B, M, couleur="bleu", epaisseur=2)
""",
)

apollonius = bloc(
    """fenetre: -1 ; 13.4 ; -4.6 ; 5
axes: oui
graduations: non
taille: grande""",
    "Le cercle de centre Ω(8 ; 0) et de rayon 4, les points A, B et K. Le port P est à l'intérieur du cercle, le port Q est à l'extérieur.",
    "The circle with centre Ω(8 ; 0) and radius 4, the points A, B and K. The port P is inside the circle, the port Q is outside.",
    """
Ω = point(8, 0, etiquette="haut-droite")
cercle(Ω, 4, couleur="bleu", epaisseur=2)
A = point(0, 0, etiquette="haut-gauche")
B = point(6, 0, etiquette="haut")
K = point(8, 4, etiquette="haut")
P = point(9, 3, etiquette="droite", couleur="orange")
Q = point(6, 4, etiquette="gauche", couleur="orange")
E = point(4, 0, etiquette="aucune")
F = point(12, 0, etiquette="aucune")
texte(3.6, -0.6, "4")
texte(6, -0.6, "6")
texte(8, -0.6, "8")
texte(12.6, -0.6, "12")
""",
)

echelle = bloc(
    """fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
taille: moyenne""",
    "Un mur vertical, le sol horizontal et une échelle dans trois positions. Sur la position du milieu, le pied est A, le sommet est B et le milieu est M.",
    "A vertical wall, the horizontal floor and a ladder in three positions. On the middle position, the foot is A, the top is B and the midpoint is M.",
    """
O = point(0, 0, etiquette="bas-gauche")
segment(O, point(0, 5.3, visible=faux), couleur="noir", epaisseur=2)
segment(O, point(5.5, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.4, 0, visible=faux), point(0, 4.8, visible=faux), couleur="gris", trait="tirets")
segment(point(4.4, 0, visible=faux), point(0, 2.375, visible=faux), couleur="gris", trait="tirets")
A = point(3.2, 0, etiquette="bas")
B = point(0, 3.842, etiquette="gauche")
segment(A, B, couleur="orange", epaisseur=3)
M = point(1.6, 1.921, etiquette="haut-droite")
texte(-0.5, 5, "mur")
texte(5.1, -0.35, "sol")
""",
    (("mur", "wall"), ("sol", "floor")),
)

trajets = bloc(
    """fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
taille: grande""",
    "L'échelle avec son pied à 3 m du mur, le quart de cercle parcouru par M et le quart d'ellipse parcouru par P.",
    "The ladder with its foot 3 m from the wall, the quarter circle described by M and the quarter ellipse described by P.",
    """
O = point(0, 0, etiquette="bas-gauche")
segment(O, point(0, 5.3, visible=faux), couleur="noir")
segment(O, point(5.5, 0, visible=faux), couleur="noir")
A = point(3, 0, etiquette="bas")
B = point(0, 4, etiquette="gauche")
segment(A, B, couleur="gris", epaisseur=2)
arc(O, rayon=2.5, debut=0, fin=90, couleur="bleu", epaisseur=2)
pour i de 0 a 30:
    E[i] = point(4*sin(3*i), cos(3*i), visible=faux)
pour i de 0 a 29:
    segment(E[i], E[i+1], couleur="orange", epaisseur=2)
M = point(1.5, 2, etiquette="haut-droite", couleur="bleu")
P = point(2.4, 0.8, etiquette="haut-droite", couleur="orange")
texte(-0.35, 2.5, "2.5")
texte(2.4, -0.35, "2.5")
texte(-0.3, 1, "1")
texte(4, -0.35, "4")
""",
)

secante = bloc(
    """fenetre: -1.7 ; 1.7 ; -1.3 ; 1.3
axes: oui
graduations: non
taille: moyenne""",
    "Le cercle de centre O et de rayon 1, le point A à gauche sur l'axe des abscisses, une droite passant par A qui recoupe le cercle.",
    "The circle with centre O and radius 1, the point A on the left on the x-axis, a line through A which meets the circle again.",
    """
O = point(0, 0, etiquette="bas-droite")
cercle(O, 1, couleur="bleu", epaisseur=2)
A = point(-1, 0, etiquette="haut-gauche")
S = point(0.7817, 0.6236, etiquette="aucune")
droite(A, S, couleur="orange", epaisseur=2)
texte(0.86, 0.82, "Mₜ")
texte(1.45, 0.7, "dₜ")
""",
)

distance = bloc(
    """fenetre: -2.6 ; 7.4 ; -2.4 ; 5.8
taille: moyenne""",
    "Une droite d, un point A hors de cette droite, son projeté orthogonal H sur d et un autre point M de d.",
    "A line d, a point A not on this line, its orthogonal projection H on d and another point M of d.",
    """
A = point(5, 5, etiquette="haut-droite")
H = point(2, 1, etiquette="bas-gauche")
M = point(5.2, -1.4, etiquette="bas-gauche")
droite(H, M, couleur="bleu", epaisseur=2)
segment(A, H, couleur="orange", epaisseur=2)
segment(A, M, couleur="noir", trait="tirets")
angle(A, H, M, marque="carre", couleur="orange")
texte(-1.6, 4.4, "d")
""",
)

tangentes = bloc(
    """fenetre: -6 ; 6 ; -3.6 ; 5.8
axes: oui
graduations: non
taille: moyenne""",
    "Le cercle de centre O et de rayon 3 et les deux tangentes issues du point P(0 ; 5).",
    "The circle with centre O and radius 3 and the two tangents from the point P(0 ; 5).",
    """
O = point(0, 0, etiquette="bas-gauche")
cercle(O, 3, couleur="bleu", epaisseur=2)
P = point(0, 5, etiquette="droite")
droite(P, point(3, 1, visible=faux), couleur="orange", epaisseur=2)
droite(P, point(-3, 1, visible=faux), couleur="orange", epaisseur=2)
segment(O, point(2.4, 1.8, etiquette="aucune"), couleur="noir", trait="tirets")
segment(O, point(-2.4, 1.8, etiquette="aucune"), couleur="noir", trait="tirets")
""",
)

bissectrices = bloc(
    """fenetre: -3 ; 9 ; -4 ; 5
axes: oui
graduations: non
taille: moyenne""",
    "La droite d, l'axe des abscisses et les deux droites perpendiculaires formées des points à égale distance de d et de l'axe. Les quatre droites passent par I.",
    "The line d, the x-axis and the two perpendicular lines made of the points equidistant from d and the axis. The four lines pass through I.",
    """
I = point(10/3, 0, etiquette="aucune")
droite(I, point(-2, 4, visible=faux), couleur="bleu", epaisseur=2)
droite(I, point(13/3, 3, visible=faux), couleur="orange", epaisseur=2)
droite(I, point(-5/3, 5/3, visible=faux), couleur="orange", epaisseur=2)
texte(4.1, 0.55, "I")
texte(-1.4, 4.2, "d")
""",
)

hauteurs = bloc(
    """fenetre: -3 ; 7 ; -1 ; 7
axes: oui
graduations: non
taille: grande""",
    "Le triangle ABC et ses trois hauteurs, qui se coupent en H. Les pieds des hauteurs sont O sur le côté BC, K sur le côté AC et L sur le côté AB.",
    "The triangle ABC and its three altitudes, which meet at H. The feet of the altitudes are O on the side BC, K on the side AC and L on the side AB.",
    """
A = point(0, 6, etiquette="haut-droite")
B = point(-2, 0, etiquette="bas")
C = point(6, 0, etiquette="bas")
polygone(A, B, C, couleur="bleu", epaisseur=2)
O = point(0, 0, etiquette="bas-gauche")
K = point(2, 4, etiquette="haut-droite")
L = point(-1.2, 2.4, etiquette="gauche")
H = point(0, 2, etiquette="aucune")
texte(0.32, 1.45, "H")
segment(A, O, couleur="orange", epaisseur=2)
segment(B, K, couleur="orange", epaisseur=2)
segment(C, L, couleur="orange", epaisseur=2)
angle(C, O, A, marque="carre", couleur="orange")
angle(C, K, B, marque="carre", couleur="orange")
angle(A, L, C, marque="carre", couleur="orange")
""",
)

neuf_points = bloc(
    """fenetre: -3 ; 7 ; -1 ; 7
axes: oui
graduations: non
taille: grande""",
    "Le triangle ABC, ses hauteurs et le cercle de centre N qui passe par les trois milieux des côtés, les trois pieds des hauteurs O, K, L et les milieux U, V, W.",
    "The triangle ABC, its altitudes and the circle with centre N which passes through the three midpoints of the sides, the three feet of the altitudes O, K, L and the midpoints U, V, W.",
    """
A = point(0, 6, etiquette="haut-droite")
B = point(-2, 0, etiquette="bas")
C = point(6, 0, etiquette="bas")
polygone(A, B, C, couleur="gris", epaisseur=2)
O = point(0, 0, etiquette="bas-gauche", couleur="orange")
K = point(2, 4, etiquette="haut-droite", couleur="orange")
L = point(-1.2, 2.4, etiquette="gauche", couleur="orange")
segment(A, O, couleur="gris", trait="tirets")
segment(B, K, couleur="gris", trait="tirets")
segment(C, L, couleur="gris", trait="tirets")
N = point(1, 2, etiquette="droite")
cercle(N, passant=O, couleur="noir", epaisseur=2)
H = point(0, 2, etiquette="aucune")
texte(0.32, 1.45, "H")
A' = point(2, 0, etiquette="bas", couleur="bleu")
B' = point(3, 3, etiquette="haut-droite", couleur="bleu")
C' = point(-1, 3, etiquette="haut-gauche", couleur="bleu")
U = point(0, 4, etiquette="haut-gauche", couleur="rouge")
V = point(-1, 1, etiquette="gauche", couleur="rouge")
W = point(3, 1, etiquette="aucune", couleur="rouge")
texte(3.3, 0.5, "W")
""",
)

FIGURES = {
    ("md", "C01-guided"): (bateaux,),
    ("md", "C01-autonomous"): (bateaux,),
    ("md", "C02-guided"): (echelle,),
    ("md", "C02-autonomous"): (echelle,),
    ("md", "C03-guided"): (secante,),
    ("md", "C03-autonomous"): (secante,),
    ("md", "C04-guided"): (distance,),
    ("md", "C04-autonomous"): (distance,),
    ("md", "C05-guided"): (hauteurs,),
    ("md", "C05-autonomous"): (hauteurs,),
    ("sol", "C01-guided"): (apollonius,),
    ("sol", "C01-autonomous"): (apollonius,),
    ("sol", "C02-guided"): (trajets,),
    ("sol", "C02-autonomous"): (trajets,),
    ("sol", "C04-guided"): (tangentes, bissectrices),
    ("sol", "C04-autonomous"): (tangentes, bissectrices),
    ("sol", "C05-guided"): (neuf_points,),
    ("sol", "C05-autonomous"): (neuf_points,),
}
