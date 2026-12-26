Pierre Varignon, a French mathematician (1654-1722), studied the midpoints of the sides of a quadrilateral. What shape do they form?

$ABCD$ is any quadrilateral. Let $I$, $J$, $K$ and $L$ be the midpoints of $[AB]$, $[BC]$, $[CD]$ and $[DA]$ respectively.

```figure
fenetre: -1 ; 9 ; -1 ; 9
taille: moyenne
description: A quadrilateral ABCD, in blue. The midpoints I, J, K and L of its sides are marked, but not joined.
---
polygone(point(0, 0, visible=faux), point(8, 2, visible=faux), point(6, 8, visible=faux), point(2, 6, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
A = point(0, 0, couleur="noir", etiquette="bas-gauche")
B = point(8, 2, couleur="noir", etiquette="droite")
C = point(6, 8, couleur="noir", etiquette="haut")
D = point(2, 6, couleur="noir", etiquette="haut-gauche")
I = point(4, 1, couleur="orange", etiquette="bas")
J = point(7, 5, couleur="orange", etiquette="droite")
K = point(4, 7, couleur="orange", etiquette="haut")
L = point(1, 3, couleur="orange", etiquette="gauche")
```

1. Prove that $IJKL$ is a parallelogram. It may help to compare $\overrightarrow{IJ}$ and $\overrightarrow{LK}$ with the vector $\overrightarrow{AC}$. Is the result still true if the quadrilateral has a dent?
2. Suppose that $ABCD$ is convex: its diagonals $[AC]$ and $[BD]$ cross. Under what condition on these diagonals is $IJKL$ a rhombus? a rectangle? a square?
3. Suppose again that $ABCD$ is convex, and let ~S~ be its area. Express the area of $IJKL$ in terms of ~S~. It may help to compare the triangles $BIJ$ and $BAC$.
4. The problem in reverse. A parallelogram $IJKL$ and any point $A$ are given. Let $B$ be the reflection of $A$ in the point $I$, $C$ that of $B$ in the point $J$, and $D$ that of $C$ in the point $K$. Prove that $L$ is the midpoint of $[DA]$. How many quadrilaterals have $IJKL$ as the parallelogram of their midpoints?
