Consider a circle with centre $O$ and radius $R$, and a point $M$ in the plane. A line through $M$ meets the circle at two points $A$ and $B$. If this line is rotated about $M$, the lengths $MA$ and $MB$ change. And yet one quantity does not change.

```figure
fenetre: -7.4 ; 4.4 ; -3.6 ; 4
taille: moyenne
description: A circle with centre O and a point M outside it. A line through M meets the circle at A, then at B. The line segment [AE] is a diameter; the line segment [BE] is dashed.
---
O = point(0, 0, couleur="noir", etiquette="haut")
M = point(-6.2, -1.6, couleur="noir", etiquette="bas-droite")
A = point(-2.995, -0.173, couleur="noir", etiquette="haut-gauche")
B = point(2.133, 2.11, couleur="noir", etiquette="haut")
E = point(2.995, 0.173, couleur="noir", etiquette="droite")
droite(M, B, couleur="noir")
cercle(O, rayon=3, couleur="bleu")
segment(A, E, couleur="orange")
segment(B, E, couleur="orange", trait="tirets")
```

**A new tool.** The **power** of the point $M$ with respect to the circle is the number $MO^2-R^2$. It depends only on the point and the circle, and it can be negative. In question 2), we prove that it can be found on any line through $M$ that meets the circle at two points $A$ and $B$:

$$\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$$

**Reminder.** If two non-zero vectors are collinear, their scalar product equals the product of their magnitudes when they have the same direction, and the opposite of this product when they have opposite directions.

1. Practice.
   a. The radius of the circle is ~R=5~. Work out the power of $M$ when $MO=13$, when $MO=5$, then when $MO=3$.
   b. In the general case, how does the sign of the power tell us whether $M$ is outside the circle, on the circle or inside it?
2. The proof. Let $E$ be the point of the circle diametrically opposite $A$. The points $A$ and $B$ are distinct.
   a. Suppose that $B$ is not at $E$. Why is $\overrightarrow{BA}\cdot\overrightarrow{BE}=0$? Deduce that $\overrightarrow{MA}\cdot\overrightarrow{BE}=0$.
   b. By writing $\overrightarrow{ME}=\overrightarrow{MB}+\overrightarrow{BE}$, prove that $\overrightarrow{MA}\cdot\overrightarrow{MB}=\overrightarrow{MA}\cdot\overrightarrow{ME}$.
   c. What does this equality become when $B$ is at $E$? What can then be said about the line $(AB)$?
   d. Express $\overrightarrow{MA}$ and $\overrightarrow{ME}$ in terms of $\overrightarrow{MO}$ and $\overrightarrow{OA}$, then prove that $\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$.
3. With lengths. Suppose that $M$ is not on the circle.
   a. Do the vectors $\overrightarrow{MA}$ and $\overrightarrow{MB}$ have the same direction when $M$ is outside the circle? And when $M$ is inside? Use the sign of the power.
   b. A second line through $M$ meets the circle at $C$ and $D$. Prove that $MA\times MB=MC\times MD$, whether $M$ is outside or inside the circle.
   c. Suppose that $M$ is outside the circle. A line through $M$ is tangent to the circle at $T$: it is perpendicular to $(OT)$. Prove that $MT^2=MO^2-R^2$, then that $MT^2=MA\times MB$.
4. Two examples, with ~R=5~.
   a. Suppose that $MO=13$. Work out $MT$. A line through $M$ meets the circle at $A$ and $B$, with $MA=9$. Work out $MB$, then $AB$, then the distance from the point $O$ to this line, to two decimal places.
   b. Suppose that $MO=3$. A line through $M$ meets the circle at $A$ and $B$, with $MA=2$. Work out $MB$, then $AB$. What can be said about the chord $[AB]$?
5. How far can we see? We model the Earth as a ball of radius $R=6370$ km. An observer's eye is at $M$, at a height ~h~ above the sea, in km. The furthest point visible on the sea is the point $T$ where a line through $M$ is tangent to the Earth. We ignore the bending of light rays in the air.
   a. Prove that $MT=\sqrt{h(2R+h)}$.
   b. Work out $MT$, to the nearest tenth of a kilometre, from the top of a ~50~ m lighthouse, then from a ~3000~ m summit.
