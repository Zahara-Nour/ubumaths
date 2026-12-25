What shape is the shadow of a cube in the sun? The unit is the metre and the coordinate system, with origin ~A~, is orthonormal. The ground is the plane with equation ~z=0~. On it stands a cube ~ABCDEFGH~ with edge ~2~, where $B(2\,;0\,;0)$, $C(2\,;2\,;0)$ and $D(0\,;2\,;0)$. The vertices ~E~, ~F~, ~G~ and ~H~ are above ~A~, ~B~, ~C~ and ~D~.

The Sun is so far away that its rays are parallel, with direction vector $\vec{u}\begin{pmatrix}1\\2\\-2\end{pmatrix}$. The **shadow** of a point ~M~ is the point $M'$ where the line through ~M~ with direction vector $\vec{u}$ meets the ground.

```figure
fenetre: -2.8 ; 4.2 ; -2.1 ; 3.6
taille: moyenne
description: The cube ABCDEFGH on the ground, with hidden edges dashed. A ray of sunlight, in orange, passes through E and hits the ground at E'.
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

1. Express the coordinates of $M'$ in terms of those of $M(a\,;b\,;c)$. Find the shadows of the eight vertices of the cube.
2. We accept without proof that the shadow of the cube is the region bounded by the hexagon $ABF'G'H'D$. Draw this hexagon seen from above, on a grid, then calculate its area.
3. A long wall is built in the plane with equation ~y=3~. Part of the shadow of the cube falls on this wall. We accept without proof that this part is a polygon whose vertices come from ~G~, from ~H~, from a point of $[FG]$ and from a point of $[DH]$. Find these vertices, the type of polygon, then the area of the shadow on the wall and the area of the shadow left on the ground.
