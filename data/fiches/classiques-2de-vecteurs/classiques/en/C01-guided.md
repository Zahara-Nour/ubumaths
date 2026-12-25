Pierre Varignon, a French mathematician (1654-1722), studied the midpoints of the sides of a quadrilateral. What shape do they form? Vectors give the answer in two lines.

Throughout the exercise, $I$, $J$, $K$ and $L$ are the midpoints of $[AB]$, $[BC]$, $[CD]$ and $[DA]$ respectively.

```figure
fenetre: -1 ; 9 ; -1 ; 9
taille: moyenne
grille: 1
description: A quadrilateral ABCD, in blue, with A(0 ; 0), B(8 ; 2), C(6 ; 8) and D(2 ; 6). The midpoints I, J, K and L of its sides are marked, but not joined.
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

1. An example. In the figure, the coordinate system is orthonormal, with $A(0\,;0)$, $B(8\,;2)$, $C(6\,;8)$ and $D(2\,;6)$.
   a. Work out the coordinates of $I$, $J$, $K$ and $L$.
   b. Work out the coordinates of the vectors $\overrightarrow{IJ}$ and $\overrightarrow{LK}$. What can be deduced about $IJKL$?
2. The general case. $ABCD$ is now any quadrilateral, without coordinates.
   a. Write $\overrightarrow{IJ}=\overrightarrow{IB}+\overrightarrow{BJ}$. Express $\overrightarrow{IB}$ in terms of $\overrightarrow{AB}$, and $\overrightarrow{BJ}$ in terms of $\overrightarrow{BC}$. Deduce that $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{AC}$.
   b. In the same way, write $\overrightarrow{LK}=\overrightarrow{LD}+\overrightarrow{DK}$. Show that $\overrightarrow{LK}=\dfrac{1}{2}\overrightarrow{AC}$. Conclude.
   c. Draw a quadrilateral with a dent, then the midpoints of its sides. Is the result still true? Why?
3. The shape of $IJKL$. Suppose that $ABCD$ is convex: its diagonals $[AC]$ and $[BD]$ cross.
   a. Show that, for the lengths, $IJ=\dfrac{1}{2}AC$ and $JK=\dfrac{1}{2}BD$. Deduce that the perimeter of $IJKL$ is equal to $AC+BD$. Work it out in the example of question 1).
   b. Under what condition on the diagonals of $ABCD$ is the parallelogram $IJKL$ a rhombus? a rectangle? a square?
   c. What type of quadrilateral is $IJKL$ when $ABCD$ is a rhombus? when $ABCD$ is a rectangle?
4. The area. $ABCD$ is still convex. Let ~S~ be its area.
   a. Compare the sides of the triangles $BIJ$ and $BAC$. Deduce that the area of $BIJ$ is a quarter of that of $BAC$.
   b. Show that the triangles $BIJ$ and $DKL$ together have an area of $\dfrac{1}{4}S$. What about the triangles $AIL$ and $CJK$?
   c. Deduce the area of $IJKL$ in terms of ~S~. Work out these two areas in the example of question 1). It may help to place $ABCD$ inside a square of side ~8~.
5. The problem in reverse. The midpoints are known, and the quadrilateral is to be found.
   a. Take the points $I$, $J$, $K$ and $L$ of question 1) again, but with $A(1\,;0)$. Let $B$ be the reflection of $A$ in the point $I$, $C$ that of $B$ in the point $J$, and $D$ that of $C$ in the point $K$. Work out the coordinates of $B$, $C$ and $D$. Check that $L$ is the midpoint of $[DA]$.
   b. General case. $IJKL$ is a given parallelogram and $A$ is any point. Construct $B$, $C$ and $D$ as in question a). Let $L'$ be the midpoint of $[DA]$. Using question 2), show that $\overrightarrow{L'K}=\overrightarrow{IJ}$. Deduce that $L'=L$.
   c. How many quadrilaterals have $IJKL$ as the parallelogram of their midpoints?
