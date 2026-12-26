A ladder of length ~5~ m leans against a vertical wall and slides along the floor, from the vertical position to the horizontal position. A cat is sitting on one rung and does not move from this rung.

We choose an orthonormal coordinate system with origin ~O~ at the foot of the wall; the unit is the metre. The foot of the ladder is $A(a\,;0)$ and its top is $B(0\,;b)$, with ~a>=0~ and ~b>=0~.

```figure
fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
taille: moyenne
description: A vertical wall, the horizontal floor and a ladder in three positions. On the middle position, the foot is A, the top is B and the midpoint is M.
---
O = point(0, 0, etiquette="bas-gauche")
segment(O, point(0, 5.3, visible=faux), couleur="noir", epaisseur=2)
segment(O, point(5.5, 0, visible=faux), couleur="noir", epaisseur=2)
segment(point(1.4, 0, visible=faux), point(0, 4.8, visible=faux), couleur="gris", trait="tirets")
segment(point(4.4, 0, visible=faux), point(0, 2.375, visible=faux), couleur="gris", trait="tirets")
A = point(3.2, 0, etiquette="bas")
B = point(0, 3.842, etiquette="gauche")
segment(A, B, couleur="orange", epaisseur=3)
M = point(1.6, 1.921, etiquette="haut-droite")
texte(-0.5, 5, "wall")
texte(5.1, -0.35, "floor")
```

1. The cat is at the midpoint ~M~ of the ladder. Calculate ~OM~, then find exactly the set of points through which it passes. Do not forget the converse.
2. The cat is now at the point ~P~ of the ladder which is ~1~ m from the foot ~A~. Express the coordinates of ~P~ in terms of ~a~ and ~b~. Show that ~P~ describes the set of points $(x\,;y)$ such that ~x>=0~, ~y>=0~ and $\dfrac{x^2}{16}+y^2=1$. Is it part of a circle with centre ~O~?
3. Where is the point $\left(\dfrac{x}{4}\,;y\right)$ when $(x\,;y)$ are the coordinates of ~P~? Deduce how to draw the path of ~P~ from a quarter circle.
