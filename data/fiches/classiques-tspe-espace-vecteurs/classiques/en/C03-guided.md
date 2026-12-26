When a cube is cut by a plane, the cross-section can be a triangle, a square or a rectangle. Can it be a regular hexagon?

Let $ABCDEFGH$ be a cube with edge $c$: $ABCD$ is the bottom face, and $E$, $F$, $G$ and $H$ are above $A$, $B$, $C$ and $D$. We work in the coordinate system $(A\,;\overrightarrow{AB}\,,\overrightarrow{AD}\,,\overrightarrow{AE})$. Let $I$ be the midpoint of $[BC]$, $J$ that of $[CD]$, $K$ that of $[DH]$, $L$ that of $[EH]$, $M$ that of $[EF]$ and $N$ that of $[BF]$. The points $I$, $J$ and $K$ are marked on the figure.

```figure
fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
taille: moyenne
description: The cube ABCDEFGH in perspective, with ABCD at the bottom. The hidden edges, from A, are dashed. The midpoints I of [BC], J of [CD] and K of [DH] are marked.
---
segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="noir", trait="tirets")
segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="noir", trait="tirets")
segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="noir", trait="tirets")
segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="noir")
segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="noir")
segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="noir")
segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir")
segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="noir")
segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="noir")
segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="noir")
segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir")
segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="noir")
A = point(0, 0, couleur="noir", etiquette="haut-gauche")
B = point(-1.68, -1.44, couleur="noir", etiquette="bas-gauche")
C = point(2.32, -1.44, couleur="noir", etiquette="bas-droite")
D = point(4, 0, couleur="noir", etiquette="bas-droite")
E = point(0, 4, couleur="noir", etiquette="haut-gauche")
F = point(-1.68, 2.56, couleur="noir", etiquette="haut-gauche")
G = point(2.32, 2.56, couleur="noir", etiquette="haut-gauche")
H = point(4, 4, couleur="noir", etiquette="haut-droite")
I = point(0.32, -1.44, couleur="orange", etiquette="haut")
J = point(3.16, -0.72, couleur="orange", etiquette="bas-droite")
K = point(4, 2, couleur="orange", etiquette="gauche")
```

**Reminder.** If $I$, $J$ and $K$ are not collinear, a point $P$ lies in the plane $(IJK)$ if and only if $\overrightarrow{IP}$ is a linear combination of $\overrightarrow{IJ}$ and $\overrightarrow{IK}$.

1. The plane $(IJK)$.
   a. Give the coordinates of the points $I$, $J$, $K$, $L$, $M$ and $N$.
   b. Calculate the coordinates of $\overrightarrow{IJ}$ and of $\overrightarrow{IK}$. Prove that $I$, $J$ and $K$ are not collinear.
2. Six points in the same plane.
   a. Find two real numbers $x$ and $y$ such that $\overrightarrow{IL}=x\overrightarrow{IJ}+y\overrightarrow{IK}$. What can be deduced about $L$?
   b. In the same way, prove that $M$ and $N$ lie in the plane $(IJK)$.
3. The cross-section of the cube by the plane $(IJK)$.
   a. Prove that this plane cuts the face $ABCD$ along the segment $[IJ]$.
   b. Give, without repeating the proof, the segment obtained in each of the five other faces. What is the cross-section?
4. A regular hexagon. Let $O$ be the centre of the cube, with coordinates $\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;\dfrac{1}{2}\right)$.
   a. Prove that $O$ is the midpoint of $[IL]$, of $[JM]$ and of $[KN]$.
   b. Prove that $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{BD}$ and that $\overrightarrow{OI}=\dfrac{1}{2}\overrightarrow{EB}$. Deduce the lengths $IJ$ and $OI$ in terms of $c$.
   c. We accept that the other sides of $IJKLMN$ and the lengths $OJ$, $OK$, $OL$, $OM$ and $ON$ are calculated in the same way: they are all halves of diagonals of faces. Prove that the hexagon is regular.
5. The area of the cross-section.
   a. Express the area of the hexagon in terms of $c$. Is it larger than the area of a face of the cube?
   b. Calculate this area for $c=4$ cm: exact value, then rounded to the nearest tenth.
6. Can the cross-section of a cube by a plane be a heptagon, that is, a polygon with seven sides?
