A **Pythagorean triple** is made of three strictly positive integers $(a\,;b\,;c)$ such that ~a^2+b^2=c^2~. For example, $(3\,;4\,;5)$ is one. We are looking for all the others with the help of a circle and some lines.

In an orthonormal coordinate system with origin ~O~, let $\mathcal{C}$ be the circle with centre ~O~ and radius ~1~, and let ~A~ be the point $(-1\,;0)$. For every real number ~t~, let ~d_t~ be the line through ~A~ with gradient ~t~.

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

1. From triples to points of the circle.
   a. Show that, if $(a\,;b\,;c)$ is a Pythagorean triple, then the point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ belongs to $\mathcal{C}$.
   b. Which point do we get with the triple $(3\,;4\,;5)$? With the triple $(6\,;8\,;10)$?
2. The second point of intersection.
   a. Find an equation of the line ~d_t~.
   b. Let ~M~ be the point of ~d_t~ with ~x~-coordinate ~x~. Show that ~M~ belongs to $\mathcal{C}$ if and only if $(x+1)\left(x-1+t^2(x+1)\right)=0$. You may factorise ~x^2-1~.
   c. Deduce that ~d_t~ meets $\mathcal{C}$ at ~A~ and at a second point, denoted by ~M_t~, with coordinates:

      $$\left(\dfrac{1-t^2}{1+t^2}\,;\dfrac{2t}{1+t^2}\right)$$

3. Making triples.
   a. Calculate the coordinates of ~M_t~ for $t=\dfrac{1}{2}$, $t=\dfrac{2}{3}$ and $t=\dfrac{1}{4}$. Which Pythagorean triple can be read in each case?
   b. Let ~p~ and ~q~ be two integers such that ~0<p<q~. Show that ~(q^2-p^2)^2+(2pq)^2=(q^2+p^2)^2~. Deduce a Pythagorean triple.
   c. Check that, for $t=\dfrac{p}{q}$, the point ~M_t~ is the point associated with this triple.
   d. Two proportional triples, such as $(3\,;4\,;5)$ and $(6\,;8\,;10)$, give the same point of $\mathcal{C}$. Show that there are infinitely many Pythagorean triples, no two of which are proportional.
4. The function `triplets(n)` must return the list of the triples obtained in question 3) b) for all the integers ~p~ and ~q~ such that $1\leqslant p<q\leqslant n$.
   a. Fill in the dotted lines.

      ```python
      def triplets(n):
          liste = []
          for q in range(2, n + 1):
              for p in range(1, .....):
                  a = .........
                  b = .........
                  c = q**2 + p**2
                  liste.append((a, b, c))
          return liste
      ```

   b. Which list does `triplets(4)` return?
5. Do we have them all?
   a. Let $M(x\,;y)$ be a point of $\mathcal{C}$, other than ~A~, whose two coordinates are rational numbers. Why is $x\neq-1$? Show that ~M=M_t~, where $t=\dfrac{y}{x+1}$, and that ~t~ is a rational number.
   b. Let $(a\,;b\,;c)$ be a Pythagorean triple. Show that the number ~t~ associated with the point $\left(\dfrac{a}{c}\,;\dfrac{b}{c}\right)$ is $t=\dfrac{b}{a+c}$, and that ~0<t<1~.
   c. Deduce that every Pythagorean triple is proportional to a triple from question 3) b).
   d. Find ~p~ and ~q~ for the triple $(21\,;20\,;29)$, then for the triple $(119\,;120\,;169)$. The latter corresponds to the first row of the Babylonian tablet Plimpton 322, engraved around 1800 BC.

      Source: E. Robson, "Neither Sherlock Holmes nor Babylon: A Reassessment of Plimpton 322", Historia Mathematica, 2001.
