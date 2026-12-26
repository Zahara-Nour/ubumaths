A **Pythagorean triple** is made of three strictly positive integers $(a\,;b\,;c)$ such that ~a^2+b^2=c^2~. For example, $(3\,;4\,;5)$ is one. We are looking for all the others with the help of a circle and some lines.

In an orthonormal coordinate system with origin ~O~, let $\mathcal{C}$ be the circle with centre ~O~ and radius ~1~, and let ~A~ be the point $(-1\,;0)$. For every real number ~t~, the line ~d_t~ through ~A~ with gradient ~t~ meets $\mathcal{C}$ at a second point ~M_t~.

```figure
fenetre: -1.7 ; 1.7 ; -1.3 ; 1.3
axes: oui
graduations: non
taille: moyenne
description: The circle with centre O and radius 1, the point A on the left on the x-axis, a line through A which meets the circle again.
---
O = point(0, 0, etiquette="bas-droite")
cercle(O, 1, couleur="bleu", epaisseur=2)
A = point(-1, 0, etiquette="haut-gauche")
S = point(0.7817, 0.6236, etiquette="aucune")
droite(A, S, couleur="orange", epaisseur=2)
texte(0.86, 0.82, "Mₜ")
texte(1.45, 0.7, "dₜ")
```

1. Show that ~M_t~ has coordinates $\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$.
2. Take $t=\dfrac{p}{q}$, where ~p~ and ~q~ are two integers such that ~0<p<q~. Which Pythagorean triple can be read from the coordinates of ~M_t~? Deduce that there are infinitely many Pythagorean triples, no two of which are proportional.
3. Write a Python function `triplets(n)` which returns the list of the triples from question 2) for all the integers ~p~ and ~q~ such that $1\leqslant p<q\leqslant n$. Which list does `triplets(4)` return?
4. Conversely, let $(a\,;b\,;c)$ be a Pythagorean triple. We associate with it the point $M\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$.
   a. Show that ~M~ is a point ~M_t~ for a rational number ~t~ between ~0~ and ~1~. Deduce that every Pythagorean triple is proportional to a triple from question 2).
   b. Find ~p~ and ~q~ for the triple $(21\,;20\,;29)$, then for the triple $(119\,;120\,;169)$. The latter corresponds to the first row of the Babylonian tablet Plimpton 322, engraved around 1800 BC.

      Source: E. Robson, "Neither Sherlock Holmes nor Babylon: A Reassessment of Plimpton 322", Historia Mathematica, 2001.
