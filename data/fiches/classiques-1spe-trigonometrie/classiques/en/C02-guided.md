The diagonals of a regular pentagon form a five-pointed star, which tradition associates with the Pythagoreans. They also give the exact value of $\cos 36^\circ$. Consider a regular pentagon ~ABCDE~ with side ~1~, inscribed in a circle with centre ~O~. Its diagonals all have the same length: let ~x=AC=AD~. The bisector of the angle $\widehat{ACD}$ meets $[AD]$ at ~F~.

Source: Lucian of Samosata, A Slip of the Tongue in Greeting.

```figure
fenetre: -4 ; 4 ; -3.5 ; 4.1
taille: moyenne
description: A regular pentagon ABCDE and its two diagonals from A, [AC] and [AD]. The bisector of the angle at C of the triangle ACD, dashed, meets [AD] at F.
---
A = point(0, 3.403, etiquette="haut")
B = point(-3.236, 1.051, etiquette="gauche")
C = point(-2, -2.753, etiquette="bas-gauche")
D = point(2, -2.753, etiquette="bas-droite")
E = point(3.236, 1.051, etiquette="droite")
polygone(A, B, C, D, E, couleur="bleu", epaisseur=2)
segment(A, C, couleur="orange", epaisseur=2)
segment(A, D, couleur="orange", epaisseur=2)
F = point(1.236, -0.402, etiquette="droite")
segment(C, F, couleur="rouge", trait="tirets", epaisseur=2)
angle(D, C, F, couleur="rouge", arcRadiusPx=22)
angle(F, C, A, couleur="rouge", arcRadiusPx=28)
```

1. The angles, in degrees.
   a. Calculate the angle $\widehat{AOB}$. Deduce that each angle of the pentagon, for example $\widehat{BAE}$, is $108^\circ$.
   b. Calculate the base angles of the triangle ~ABC~, which is isosceles with ~BA=BC~. Deduce that $\widehat{CAD}=36^\circ$.
   c. Calculate the other two angles of the triangle ~ACD~.
2. The length of the diagonal.
   a. Show that the triangles ~ACF~ and ~CDF~ are isosceles. Deduce that ~CF=FA=1~ and ~FD=x-1~.
   b. Show that the triangles ~ACD~ and ~CDF~ are similar. Deduce that ~x^2-x-1=0~.
   c. Calculate the exact value of ~x~.
3. The exact values.
   a. In the triangle ~ACF~, draw the height from ~F~. Show that $\cos\dfrac{\pi}{5}=\dfrac{1+\sqrt{5}}{4}$.
   b. In the triangle ~ACD~, draw the height from ~A~. Show that $\cos\dfrac{2\pi}{5}=\dfrac{\sqrt{5}-1}{4}$.
   c. Show that $\sin\dfrac{\pi}{5}=\dfrac{\sqrt{10-2\sqrt{5}}}{4}$.
4. The points of the unit circle associated with ~0~, $\dfrac{2\pi}{5}$, $\dfrac{4\pi}{5}$, $\dfrac{6\pi}{5}$ and $\dfrac{8\pi}{5}$ are the vertices of a regular pentagon.
   a. Find the exact ~x~-coordinates of these five points, then their sum.
   b. Calculate the side of this pentagon: exact value, then rounded to three decimal places.
5. Constructing this pentagon with a ruler and compasses. In the coordinate system $(O\,;I,J)$, with perpendicular axes and equal units, plot $K\left(-\dfrac{1}{2}\,;0\right)$. The circle with centre ~K~ passing through ~J~ meets the half-line $[OI)$ at ~P~.
   a. Calculate ~KJ~, then the ~x~-coordinate of ~P~.
   b. Show that the perpendicular bisector of $[OP]$ meets the unit circle at the points associated with $\dfrac{2\pi}{5}$ and $-\dfrac{2\pi}{5}$. How can the construction be completed?
