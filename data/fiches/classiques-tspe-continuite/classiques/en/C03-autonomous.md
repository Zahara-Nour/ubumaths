A square table has four legs of the same length, but the ground is uneven: the table wobbles. Is it enough to turn it on the spot to make it steady?

The ends of the legs are the vertices, in this order, of a square ~ABCD~ with centre ~O~. The table is turned about ~O~. Seen from above, the legs stay on a circle. A point of this circle is located by an angle in radians. When ~A~ is at the point with angle ~x~, the legs ~B~, ~C~ and ~D~ are at the points with angles $x+\dfrac{\pi}{2}$, $x+\pi$ and $x+\dfrac{3\pi}{2}$.

```figure
fenetre: -1.5 ; 1.5 ; -1.3 ; 1.3
taille: moyenne
description: The table seen from above. The four legs A, B, C, D are the vertices of a square inscribed in a circle with centre O. Leg A is at the point with angle x, measured from a dashed reference ray.
---
O = point(0, 0, etiquette="bas")
cercle(O, 1, couleur="gris")
A = point(0.9063, 0.4226, etiquette="droite")
B = point(-0.4226, 0.9063, etiquette="haut-gauche")
C = point(-0.9063, -0.4226, etiquette="gauche")
D = point(0.4226, -0.9063, etiquette="bas-droite")
polygone(A, B, C, D, couleur="bleu", epaisseur=2)
segment(O, point(1.35, 0, visible=faux), couleur="noir", trait="tirets")
segment(O, A, couleur="orange")
arc(O, rayon=0.4, debut=0, fin=25, couleur="orange")
texte(0.52, 0.12, "x", couleur="orange")
```

For every real number ~x~, let ~z(x)~ be the height of the ground, in centimetres, under the point with angle ~x~, measured from a reference level. We assume that ~z~ is continuous on $\mathbb{R}$. After a full turn, we are back at the same point: $z(x+2\pi)=z(x)$ for every real number ~x~. The bumps are small: we accept that, even if the table is slightly tilted, its legs stay above these four points. The table is **stable** when its four legs touch the ground.

1. For every real number ~x~, let:

   $$\begin{align*} b(x) &= z(x)+z(x+\pi) \\ &-z\left(x+\dfrac{\pi}{2}\right)-z\left(x+\dfrac{3\pi}{2}\right) \end{align*}$$

   Prove that, if the table is stable, then ~b(x)=0~. We accept the converse. Then prove that, by turning the table by at most a quarter turn, we find a stable position. You may compare ~b(x)~ and $b\left(x+\dfrac{\pi}{2}\right)$.

2. In this question, we assume that $z(x)=2\cos(2x)+\cos(x)$ for every real number ~x~. Is the table stable when ~x=0~? By what angle, between ~0~ and $\dfrac{\pi}{2}$, must it be turned to make it steady? Is it then horizontal?
3. The ground forms a step between two flat parts, and the step crosses the circle. Why does the reasoning of question 1) no longer apply?
4. A rectangular table. The ends of the legs ~A~, ~B~, ~C~ and ~D~ of a rectangular table are at the points with angles ~x~, ~x+c~, $x+\pi$ and $x+c+\pi$, where ~c~ is a fixed real number such that $0<c<\pi$. For every real number ~x~, let $s(x)=z(x)+z(x+\pi)$. We accept that the table is stable if and only if ~s(x)=s(x+c)~, and that the function ~s~ reaches a maximum at a real number ~m~. Prove that a rectangular table can also be made steady by turning it. You may study the sign of ~s(x)-s(x+c)~ at ~m~, then at ~m-c~.
