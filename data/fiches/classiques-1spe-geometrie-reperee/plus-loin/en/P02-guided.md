A gardener wants to mark out an oval flower bed. He drives in two pegs $F(4\,;0)$ and $F'(-4\,;0)$, and ties one end of a string of length ~10~ to each of them (orthonormal coordinate system, unit: ~1~ m). Then he moves a marker $M$, always keeping the string taut: $MF+MF'=10$. What curve does he obtain?

```figure
fenetre: -6.2 ; 6.2 ; -1.2 ; 3.4
axes: oui
graduations: non
description: Two pegs F and F′ on the x-axis, at 4 and at −4. The marker M keeps the string taut: it forms the segments [F′M] and [MF].
---
F = point(4, 0, etiquette="bas")
F' = point(-4, 0, etiquette="bas")
M = point(3, 2.4, couleur="bleu", etiquette="haut-droite")
O = point(0, 0, etiquette="bas-gauche")
segment(F', M, couleur="orange")
segment(M, F, couleur="orange")
texte(-1.2, 1.65, "string", couleur="orange")
```

**A new object: the ellipse**

Let $F$ and $F'$ be two distinct points and ~a~ a real number such that $2a>FF'$. The **ellipse** with **foci** $F$ and $F'$ (singular: focus) associated with ~a~ is the set of points $M$ of the plane such that $MF+MF'=2a$.

**Example.** Here $FF'=8$ and ~2a=10~, so ~a=5~. For $M(4\,;1.8)$, we work out $MF=1.8$ and $MF'=\sqrt{8^2+1.8^2}=\sqrt{67.24}=8.2$. The sum is ~10~: $M$ lies on the ellipse. For $N(4\,;2)$, $NF=2$ and $NF'=\sqrt{68}\approx8.25$: the sum is not equal to ~10~, so $N$ does not lie on the ellipse.

1. The first points.
   a. Let $M(x\,;0)$ be a point on the x-axis. What is $MF+MF'$ if ~-4<=x<=4~? Express this sum in terms of ~x~ if ~x>4~, then if ~x< -4~. Deduce the points of the ellipse lying on this axis.
   b. Find the points of the ellipse lying on the y-axis.
2. An equation. Let $M(x\,;y)$ be a point on the ellipse.
   a. Express $MF^2$ and $MF'^2$ in terms of ~x~ and ~y~, then check that $MF'^2-MF^2=16x$.
   b. By factorising $MF'^2-MF^2$, show that $MF'-MF=\dfrac{8x}{5}$. Deduce that $MF=5-\dfrac{4x}{5}$ and $MF'=5+\dfrac{4x}{5}$.
   c. By writing $MF^2$ in two ways, prove that $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$.
   d. Conversely, let $M(x\,;y)$ be a point such that $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. Justify that ~-5<=x<=5~, prove that $MF^2=\left(5-\dfrac{4x}{5}\right)^2$, then that $MF+MF'=10$. Conclude.
3. The general case. Let ~a~ and ~c~ be two real numbers such that ~0<c<a~, and consider the ellipse of points $M$ such that $MF+MF'=2a$, with $F(c\,;0)$ and $F'(-c\,;0)$. Let $b=\sqrt{a^2-c^2}$.
   a. Following question 2), prove that $MF=a-\dfrac{cx}{a}$ for every point $M(x\,;y)$ on the ellipse, then that the ellipse has equation $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$.
   b. Find the points of the ellipse lying on the axes. Deduce the length and the width of the ellipse in terms of ~a~ and ~b~.
   c. The gardener wants a flower bed ~4~ m long and ~2.4~ m wide. How far apart should he drive in the pegs? What length of string is needed between the two pegs?
4. A flattened circle. We return to the ellipse with equation $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. Let $\mathcal{C}$ be the circle with centre $O$ and radius ~5~.
   a. Let $P(x\,;y)$ be a point of the plane and $Q\left(x\,;\dfrac{3y}{5}\right)$. Prove that $P$ lies on $\mathcal{C}$ if and only if $Q$ lies on the ellipse. How do we obtain the ellipse from the circle?
   b. We cut the disc of radius ~5~ into very thin vertical strips, which are almost rectangular. What happens to the width and the height of each strip when the disc is flattened? We assume that the area inside the ellipse is obtained in this way. Work out this area, in m², to one decimal place.
5. A comet. The orbit of Halley's comet is roughly an ellipse with the Sun at one focus $F$, with $a\approx17.8$ and $c\approx17.2$. The unit is the astronomical unit (au), the average distance from the Earth to the Sun. We choose the coordinate system as in question 3): the Sun is at $F(c\,;0)$.

   Source: NASA, Jet Propulsion Laboratory, Small-Body Database; rounded values.

   a. Using the formula $MF=a-\dfrac{cx}{a}$, find the values between which $MF$ varies as $M$ moves along the ellipse.
   b. Work out the smallest and the greatest distance from the comet to the Sun.
