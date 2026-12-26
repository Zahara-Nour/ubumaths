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

1. Prove that the gardener's ellipse is exactly the set of points $M(x\,;y)$ such that $\dfrac{x^2}{25}+\dfrac{y^2}{9}=1$. You may work out $MF'^2-MF^2$, factorise, deduce $MF$ and $MF'$ in terms of ~x~, then write $MF^2$ in two ways. Do not forget the converse.
2. Let ~a~ and ~c~ be two real numbers such that ~0<c<a~, and consider the ellipse of points $M$ such that $MF+MF'=2a$, with $F(c\,;0)$ and $F'(-c\,;0)$. Let $b=\sqrt{a^2-c^2}$. Prove that this ellipse has equation $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$. The gardener wants a flower bed ~4~ m long and ~2.4~ m wide: where should he drive in the pegs, and what length of string does he need?
3. Let $\mathcal{C}$ be the circle with centre $O$ and radius ~5~. With each point $P(x\,;y)$ we associate the point $Q\left(x\,;\dfrac{3y}{5}\right)$. Prove that $P$ lies on $\mathcal{C}$ if and only if $Q$ lies on the gardener's ellipse. By cutting the disc into very thin vertical strips, which are almost rectangular, explain how the area of the disc gives the area inside the ellipse (we assume that this method is exact), then work out this area, in m², to one decimal place.
4. The orbit of Halley's comet is roughly an ellipse with the Sun at one focus, with $a\approx17.8$ and $c\approx17.2$. The unit is the astronomical unit (au), the average distance from the Earth to the Sun. Work out the smallest and the greatest distance from the comet to the Sun.

   Source: NASA, Jet Propulsion Laboratory, Small-Body Database; rounded values.
