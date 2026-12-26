The diagonals of a regular pentagon form a five-pointed star, which tradition associates with the Pythagoreans. They also give the exact value of $\cos 36^\circ$. Consider a regular pentagon ~ABCDE~ with side ~1~. Its diagonals all have the same length: let ~x=AC=AD~.

Source: Lucian of Samosata, A Slip of the Tongue in Greeting.

```figure
fenetre: -4 ; 4 ; -3.5 ; 4.1
taille: moyenne
description: A regular pentagon ABCDE and its two diagonals from A, [AC] and [AD].
---
A = point(0, 3.403, etiquette="haut")
B = point(-3.236, 1.051, etiquette="gauche")
C = point(-2, -2.753, etiquette="bas-gauche")
D = point(2, -2.753, etiquette="bas-droite")
E = point(3.236, 1.051, etiquette="droite")
polygone(A, B, C, D, E, couleur="bleu", epaisseur=2)
segment(A, C, couleur="orange", epaisseur=2)
segment(A, D, couleur="orange", epaisseur=2)
```

1. Show that each angle of the pentagon is $108^\circ$, then calculate the angles of the triangle ~ACD~.
2. The bisector of the angle $\widehat{ACD}$ meets $[AD]$ at ~F~. Using isosceles triangles and similar triangles, show that ~x^2-x-1=0~, then calculate ~x~.
3. Find the exact values of $\cos\dfrac{\pi}{5}$, $\cos\dfrac{2\pi}{5}$ and $\cos\dfrac{4\pi}{5}$. You may draw a height in the isosceles triangles ~ACF~ and ~ACD~.
4. In the coordinate system $(O\,;I,J)$, with perpendicular axes and equal units, plot $K\left(-\dfrac{1}{2}\,;0\right)$. The circle with centre ~K~ passing through ~J~ meets the half-line $[OI)$ at ~P~. Show that the perpendicular bisector of $[OP]$ meets the unit circle at two vertices of the regular pentagon which has ~I~ as a vertex and ~O~ as its centre. Deduce a construction of this pentagon with a ruler and compasses.
