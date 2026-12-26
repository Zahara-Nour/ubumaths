Pierre Varignon, a French mathematician (1654-1722), studied the midpoints of the sides of a quadrilateral. In the plane, they form a parallelogram. Is this still true when the four vertices are not in the same plane?

Let $A$, $B$, $C$ and $D$ be four **non-coplanar** points. The closed line $ABCD$ is a **skew quadrilateral**: its sides are $[AB]$, $[BC]$, $[CD]$ and $[DA]$, its diagonals are $[AC]$ and $[BD]$. Let $I$, $J$, $K$ and $L$ be the midpoints of $[AB]$, $[BC]$, $[CD]$ and $[DA]$ respectively.

```figure
fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
taille: moyenne
description: Four non-coplanar points A, B, C and D. The sides [AB], [BC], [CD] and [DA] are blue, the diagonals [AC] and [BD] are grey. The midpoints I, J, K and L of the four sides are marked, but not joined.
---
segment(point(4.4, 3.9, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
segment(point(0, 0, visible=faux), point(1.7, -1.1, visible=faux), couleur="bleu", epaisseur=2)
segment(point(1.7, -1.1, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.4, 3.9, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
segment(point(4.4, 3.9, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
segment(point(0, 0, visible=faux), point(6, -0.3, visible=faux), couleur="gris", trait="tirets")
A = point(4.4, 3.9, couleur="noir", etiquette="haut-droite")
B = point(0, 0, couleur="noir", etiquette="haut-gauche")
C = point(1.7, -1.1, couleur="noir", etiquette="bas-gauche")
D = point(6, -0.3, couleur="noir", etiquette="bas-droite")
I = point(2.2, 1.95, couleur="noir", etiquette="haut-gauche")
J = point(0.85, -0.55, couleur="noir", etiquette="bas-gauche")
K = point(3.85, -0.7, couleur="noir", etiquette="bas-droite")
L = point(5.2, 1.8, couleur="noir", etiquette="haut-droite")
```

1. Prove that $IJKL$ is a non-degenerate parallelogram, and that its four vertices are coplanar.
2. Prove that the plane $(IJK)$ is parallel to the lines $(AC)$ and $(BD)$, and that it contains none of the points $A$, $B$, $C$ and $D$.
3. Let $M$ be the midpoint of $[AC]$ and $N$ the midpoint of $[BD]$. Prove that the segments $[IK]$, $[JL]$ and $[MN]$ have the same midpoint.
4. Suppose that $ABCD$ is a regular tetrahedron: its six edges have the same length $a$.
   a. Calculate the lengths $IK$ and $JL$ in terms of $a$. You may use the triangles $ABK$ and $BCL$.
   b. The tetrahedron is cut by the plane $(IJK)$: the cross-section is $IJKL$. What kind of quadrilateral is it? Calculate its area for $a=6$ cm.
