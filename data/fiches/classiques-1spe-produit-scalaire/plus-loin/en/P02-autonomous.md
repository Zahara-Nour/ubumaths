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

**A new tool.** The **power** of the point $M$ with respect to the circle is the number $MO^2-R^2$. It depends only on the point and the circle. For example, if ~R=2~ and $MO=6$, the power of $M$ equals ~6^2-2^2=32~. In question 2), we prove that it can be found on any line through $M$ that meets the circle at two points $A$ and $B$:

$$\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$$

**Reminder.** If two non-zero vectors are collinear, their scalar product equals the product of their magnitudes when they have the same direction, and the opposite of this product when they have opposite directions.

1. Practice: work out the power of $M$ when ~R=5~ and $MO=13$, then $MO=5$, then $MO=3$. In the general case, what does the sign of the power say about the position of $M$?
2. Prove the equality $\overrightarrow{MA}\cdot\overrightarrow{MB}=MO^2-R^2$. Use the point $E$ diametrically opposite $A$: first prove that $\overrightarrow{MA}\cdot\overrightarrow{MB}=\overrightarrow{MA}\cdot\overrightarrow{ME}$, without forgetting the case where $B$ is at $E$, then bring in the point $O$.
3. Suppose that $M$ is not on the circle. A second line through $M$ meets the circle at $C$ and $D$. Prove that $MA\times MB=MC\times MD$, whether $M$ is outside or inside the circle. If $M$ is outside and a line through $M$ is tangent to the circle at $T$ (it is then perpendicular to $(OT)$), prove that $MT^2=MA\times MB$. **Application**, with ~R=5~:
   a. $MO=13$ and $MA=9$: work out $MT$, $MB$, $AB$, then the distance from $O$ to the line $(AB)$, to two decimal places;
   b. $MO=3$ and $MA=2$: work out $MB$ and $AB$. What can be said about the chord $[AB]$?
4. We model the Earth as a ball of radius $R=6370$ km. An observer's eye is at $M$, at a height ~h~ above the sea, in km. The furthest point visible on the sea is the point $T$ where a line through $M$ is tangent to the Earth (we ignore the bending of light rays in the air). Express $MT$ in terms of ~h~ and $R$, then work out this distance, to the nearest tenth of a kilometre, from the top of a ~50~ m lighthouse and from a ~3000~ m summit.
