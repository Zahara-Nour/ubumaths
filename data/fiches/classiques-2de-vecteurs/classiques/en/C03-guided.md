$ABCD$ is a trapezium: $(AB)$ is parallel to $(CD)$, and the lengths $AB$ and $CD$ are different. The lines $(AD)$ and $(BC)$ meet at $O$. The diagonals $[AC]$ and $[BD]$ meet at $P$. Let $I$ be the midpoint of $[AB]$ and $J$ the midpoint of $[CD]$.

The trapezium theorem states that the four points $O$, $I$, $P$ and $J$ are aligned.

```figure
fenetre: -1 ; 13 ; -1 ; 10
taille: moyenne
grille: 1
description: A trapezium ABCD, in blue, with A(0 ; 0), B(12 ; 0), C(6 ; 6) and D(2 ; 6). The sides AD and BC, extended with dashes, meet at O. The diagonals, in orange, meet at P. I is the midpoint of AB and J that of CD.
---
segment(point(2, 6, visible=faux), point(3, 9, visible=faux), couleur="gris", trait="tirets")
segment(point(6, 6, visible=faux), point(3, 9, visible=faux), couleur="gris", trait="tirets")
segment(point(0, 0, visible=faux), point(6, 6, visible=faux), couleur="orange")
segment(point(12, 0, visible=faux), point(2, 6, visible=faux), couleur="orange")
polygone(point(0, 0, visible=faux), point(12, 0, visible=faux), point(6, 6, visible=faux), point(2, 6, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
A = point(0, 0, couleur="noir", etiquette="bas-gauche")
B = point(12, 0, couleur="noir", etiquette="bas-droite")
C = point(6, 6, couleur="noir", etiquette="droite")
D = point(2, 6, couleur="noir", etiquette="gauche")
O = point(3, 9, couleur="noir", etiquette="haut")
P = point(4.5, 4.5, couleur="noir", etiquette="bas")
I = point(6, 0, couleur="noir", etiquette="bas")
J = point(4, 6, couleur="noir", etiquette="haut")
```

1. An example. In the figure, the coordinate system is orthonormal, with $A(0\,;0)$, $B(12\,;0)$, $C(6\,;6)$ and $D(2\,;6)$.
   a. Using vectors, check that the point $O(3\,;9)$ is on $(AD)$ and on $(BC)$.
   b. In the same way, check that the point $P(4.5\,;4.5)$ is on $(AC)$ and on $(BD)$.
   c. Work out the coordinates of $I$ and $J$, then those of $\overrightarrow{OI}$, $\overrightarrow{OJ}$ and $\overrightarrow{OP}$. Conclude for this example.
2. The general case: the point $O$. There are no coordinates any more. Let ~k~ be the number such that $\overrightarrow{DC}=k\overrightarrow{AB}$. It is positive and different from ~1~.

   **A tool.** If two vectors $\vec{u}$ and $\vec{v}$ are not collinear and if $p\,\vec{u}=q\,\vec{v}$, then ~p=0~ and ~q=0~. Indeed, if ~p~ were not zero, we would have $\vec{u}=\dfrac{q}{p}\,\vec{v}$, and the vectors would be collinear. So ~p=0~, then $q\,\vec{v}=\vec{0}$ gives ~q=0~. For example, if $(a-3)\,\vec{u}=(b+1)\,\vec{v}$, then ~a=3~ and ~b=-1~.

   a. The point $D$ is on $(OA)$ and the point $C$ is on $(OB)$. Let ~m~ and ~n~ be the numbers such that $\overrightarrow{OD}=m\overrightarrow{OA}$ and $\overrightarrow{OC}=n\overrightarrow{OB}$. Show that $\overrightarrow{DC}=n\overrightarrow{OB}-m\overrightarrow{OA}$, then that $\overrightarrow{DC}=k\overrightarrow{OB}-k\overrightarrow{OA}$.
   b. Deduce that $(n-k)\overrightarrow{OB}=(m-k)\overrightarrow{OA}$, then that ~m=n=k~.
   c. Show that $\overrightarrow{OA}+\overrightarrow{OB}=2\overrightarrow{OI}$. It may help to write $\overrightarrow{OA}=\overrightarrow{OI}+\overrightarrow{IA}$. We accept that, in the same way, $\overrightarrow{OC}+\overrightarrow{OD}=2\overrightarrow{OJ}$. Deduce that $\overrightarrow{OJ}=k\overrightarrow{OI}$.
3. The point $P$. Let ~r~ and ~s~ be the numbers such that $\overrightarrow{PC}=r\overrightarrow{PA}$ and $\overrightarrow{PD}=s\overrightarrow{PB}$.
   a. Write $\overrightarrow{DC}$ in two ways, as in question 2). Deduce that ~r=s=-k~.
   b. Deduce that $\overrightarrow{PJ}=-k\overrightarrow{PI}$.
4. Conclusion.
   a. Prove that $O$, $I$, $P$ and $J$ are aligned.
   b. If ~k=1~, $ABCD$ is a parallelogram. Does the point $O$ exist? What can be said about the point $P$ and the segment $[IJ]$?
5. An application: the midpoint with a ruler only. A segment $[AB]$ and a line $d$ parallel to $(AB)$ are already drawn. An unmarked ruler is available, but no compasses.
   a. Choose a point $O$ such that $d$ passes between $O$ and the line $(AB)$. Draw $(OA)$ and $(OB)$, which meet $d$ at $D$ and $C$. Complete the construction of the midpoint of $[AB]$.
   b. Justify the construction.
