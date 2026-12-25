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

1. A parallelogram.
   a. Express $\overrightarrow{IJ}$ and $\overrightarrow{LK}$ in terms of $\overrightarrow{AC}$. What can be deduced about $IJKL$?
   b. Express $\overrightarrow{IL}$ in terms of $\overrightarrow{BD}$. Prove that $\overrightarrow{IJ}$ and $\overrightarrow{IL}$ are not collinear.
   c. Are the points $I$, $J$, $K$ and $L$ coplanar?
2. The plane $(IJK)$.
   a. Prove that $(\overrightarrow{AC}\,;\overrightarrow{BD})$ is a basis of the direction of the plane $(IJK)$. Deduce that this plane is parallel to the lines $(AC)$ and $(BD)$.
   b. Prove that none of the points $A$, $B$, $C$ and $D$ lies in the plane $(IJK)$. You may suppose that $A$ lies in it, and see what follows for $B$, then $C$, then $D$.
   c. Can the plane $(IJK)$ contain the line $(AC)$ or the line $(BD)$?
3. Three segments, a single midpoint. Let $M$ be the midpoint of $[AC]$ and $N$ the midpoint of $[BD]$.
   a. Express $\overrightarrow{IM}$ and $\overrightarrow{NK}$ in terms of $\overrightarrow{BC}$.
   b. Prove that the segments $[IK]$, $[JL]$ and $[MN]$ have the same midpoint $O$.
4. Special cases. Here we compare lengths.
   a. Prove that $IJKL$ is a rhombus if and only if $AC=BD$.
   b. Which equality between $IK$ and $JL$ characterises the case where $IJKL$ is a rectangle?
5. The regular tetrahedron. Suppose that the six segments joining two of the points $A$, $B$, $C$ and $D$ have the same length $a$.
   a. Calculate $AK$ and $BK$ in terms of $a$.
   b. In the triangle $ABK$, prove that $IK^2=\dfrac{a^2}{2}$. We accept that, similarly, $JL^2=\dfrac{a^2}{2}$.
   c. What kind of quadrilateral is $IJKL$? Express its area in terms of $a$, then calculate it for $a=6$ cm.
