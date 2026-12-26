$ABCD$ is a trapezium: $(AB)$ is parallel to $(CD)$, and the lengths $AB$ and $CD$ are different. The lines $(AD)$ and $(BC)$ meet at $O$. The diagonals $[AC]$ and $[BD]$ meet at $P$. Let $I$ be the midpoint of $[AB]$ and $J$ the midpoint of $[CD]$.

```figure
fenetre: -1 ; 13 ; -1 ; 10
taille: moyenne
description: A trapezium ABCD, in blue. The sides AD and BC, extended with dashes, meet at O. The diagonals, in orange, meet at P. I is the midpoint of AB and J that of CD.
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

We want to prove the trapezium theorem: the four points $O$, $I$, $P$ and $J$ are aligned.

**A tool.** If two vectors $\vec{u}$ and $\vec{v}$ are not collinear and if $p\,\vec{u}=q\,\vec{v}$, then ~p=0~ and ~q=0~. Indeed, if ~p~ were not zero, we would have $\vec{u}=\dfrac{q}{p}\,\vec{v}$, and the vectors would be collinear. So ~p=0~, then $q\,\vec{v}=\vec{0}$ gives ~q=0~.

For example, if $(a-3)\,\vec{u}=(b+1)\,\vec{v}$, then ~a-3=0~ and ~b+1=0~, so ~a=3~ and ~b=-1~.

1. Let ~k~ be the number such that $\overrightarrow{DC}=k\overrightarrow{AB}$.
   a. Prove that $\overrightarrow{OD}=k\overrightarrow{OA}$ and $\overrightarrow{OC}=k\overrightarrow{OB}$. It may help to let $\overrightarrow{OD}=m\overrightarrow{OA}$ and $\overrightarrow{OC}=n\overrightarrow{OB}$, then to write $\overrightarrow{DC}$ in two ways.
   b. Prove that $\overrightarrow{OA}+\overrightarrow{OB}=2\overrightarrow{OI}$. Deduce that $O$, $I$ and $J$ are aligned.
2. In the same way, prove that $P$, $I$ and $J$ are aligned. Conclude.
3. What does the result become if $ABCD$ is a parallelogram?
4. A segment $[AB]$ and a line $d$ parallel to $(AB)$ are already drawn. With an unmarked ruler, and no compasses, construct the midpoint of $[AB]$. Justify.
