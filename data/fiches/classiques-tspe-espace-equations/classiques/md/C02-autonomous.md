Quelle forme a l'ombre d'un cube au soleil ? L'unité est le mètre et le repère, d'origine ~A~, est orthonormé. Le sol est le plan d'équation ~z=0~. On y pose un cube ~ABCDEFGH~ d'arête ~2~, avec $B(2\,;0\,;0)$, $C(2\,;2\,;0)$ et $D(0\,;2\,;0)$. Les sommets ~E~, ~F~, ~G~ et ~H~ sont au-dessus de ~A~, ~B~, ~C~ et ~D~.

Le Soleil est si loin que ses rayons sont parallèles, de vecteur directeur $\vec{u}\begin{pmatrix}1\\2\\-2\end{pmatrix}$. L'**ombre** d'un point ~M~ est le point $M'$ où la droite passant par ~M~ et dirigée par $\vec{u}$ coupe le sol.

```figure
fenetre: -2.8 ; 4.2 ; -2.1 ; 3.6
taille: moyenne
description: Le cube ABCDEFGH posé sur le sol, arêtes cachées en tirets. Un rayon du Soleil, en orange, passe par E et touche le sol en E'.
---
polygone(point(-0.665, 0.575, visible=faux), point(-2.609, -1.121, visible=faux), point(2.104, -2.015, visible=faux), point(4.048, -0.319, visible=faux), couleur="gris", remplissage="gris", opacite_fond=0.15, epaisseur=1)
A = point(0, 0, etiquette="haut-droite")
B = point(-0.845, -0.737, etiquette="gauche")
C = point(0.967, -1.081, etiquette="bas")
D = point(1.813, -0.344, etiquette="droite")
E = point(0, 1.827, etiquette="haut-droite")
F = point(-0.845, 1.09, etiquette="gauche")
G = point(0.967, 0.746, etiquette="bas-droite")
H = point(1.813, 1.483, etiquette="droite")
E' = point(1.39, -0.712, etiquette="bas-droite")
segment(A, B, couleur="bleu", trait="tirets")
segment(B, C, couleur="bleu", epaisseur=2)
segment(C, D, couleur="bleu", epaisseur=2)
segment(D, A, couleur="bleu", trait="tirets")
segment(E, F, couleur="bleu", epaisseur=2)
segment(F, G, couleur="bleu", epaisseur=2)
segment(G, H, couleur="bleu", epaisseur=2)
segment(H, E, couleur="bleu", epaisseur=2)
segment(A, E, couleur="bleu", trait="tirets")
segment(B, F, couleur="bleu", epaisseur=2)
segment(C, G, couleur="bleu", epaisseur=2)
segment(D, H, couleur="bleu", epaisseur=2)
segment(point(-1.042, 3.732, visible=faux), point(0, 1.827, visible=faux), couleur="orange", epaisseur=2)
vecteur(point(-1.042, 3.732, visible=faux), point(-0.486, 2.716, visible=faux), couleur="orange", epaisseur=2)
segment(E, E', couleur="orange", epaisseur=2, trait="tirets")
texte(-0.484, 3.344, "u⃗")
```

1. Exprimer les coordonnées de $M'$ en fonction de celles de $M(a\,;b\,;c)$. Déterminer les ombres des huit sommets du cube.
2. On admet que l'ombre du cube est la surface limitée par l'hexagone $ABF'G'H'D$. Dessiner cet hexagone vu de dessus, sur un quadrillage, puis calculer son aire.
3. On dresse un long mur dans le plan d'équation ~y=3~. L'ombre du cube tombe en partie sur ce mur. On admet que cette partie est un polygone dont les sommets viennent de ~G~, de ~H~, d'un point de $[FG]$ et d'un point de $[DH]$. Déterminer ces sommets, la nature du polygone, puis l'aire de l'ombre sur le mur et l'aire de celle qui reste au sol.
