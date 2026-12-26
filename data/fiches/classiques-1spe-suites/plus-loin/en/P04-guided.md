A circle of radius ~1~ has semi-perimeter $\pi$. Archimedes had the idea of trapping this circle between two regular polygons: one **inscribed** (its vertices are on the circle), the other **circumscribed** (its sides touch the circle). He starts with two hexagons, then doubles the number of sides.

Source: Archimedes, Measurement of a Circle.

```figure
fenetre: -1.3 ; 1.3 ; -1.15 ; 1.15
description: A circle of radius 1, a regular hexagon inscribed in the circle and a circumscribed regular hexagon, whose sides touch the circle.
---
O = point(0, 0, etiquette="bas")
c = cercle(O, rayon=1, couleur="noir")
p = polygone_regulier(O, 1, 6)
style(p, couleur="bleu")
q = polygone_regulier(O, 1.1547, 6)
style(q, couleur="orange", trait="tirets")
```

For every natural number ~n~, let ~b_n~ be the semi-perimeter of the inscribed polygon with $6\times2^n$ sides, and ~a_n~ that of the circumscribed polygon with the same number of sides. We **assume** that $b_n<\pi<a_n$ and that:

$$a_{n+1}=\dfrac{2a_nb_n}{a_n+b_n}$$

$$b_{n+1}=\sqrt{a_{n+1}b_n}$$

1. The hexagons. Joining the centre of the circle to the vertices divides each hexagon into six equilateral triangles.
   a. Explain why ~b_0=3~.
   b. In the circumscribed hexagon, the height of each equilateral triangle is a radius of the circle. Deduce that ~a_0=2sqrt(3)~.
2. Increasing or decreasing?
   a. Express ~a_{n+1}-a_n~ in terms of ~a_n~ and ~b_n~, and deduce that the sequence ~(a_n)~ is decreasing.
   b. Prove that:

      $$a_{n+1}-b_n=\dfrac{b_n(a_n-b_n)}{a_n+b_n}$$

      Deduce that the sequence ~(b_n)~ is increasing.
3. The gap between the two sequences.
   a. Prove that, for every natural number ~n~:

      $$a_{n+1}-b_{n+1}<\dfrac{a_n-b_n}{2}$$

   b. Deduce that, for every integer ~n>=1~:

      $$a_n-b_n<\dfrac{2\sqrt{3}-3}{2^n}$$

      Find an integer ~n~ for which this inequality guarantees a gap of less than ~0.01~.
4. Two sequences, one increasing and the other decreasing, whose gap gets closer and closer to ~0~ are called **adjacent**. We **assume** that they then approach the same number.
   a. Explain why the sequences ~(a_n)~ and ~(b_n)~ are adjacent. Which number do they approach?
   b. Complete the Python function `archimede(n)`, which returns approximations of ~b_n~ and ~a_n~. Use it to find bounds for $\pi$ with the ~96~-sided polygons.

      ```python
      from math import sqrt

      def archimede(n):
          a = 2 * sqrt(3)
          b = 3
          for k in range(n):
              a = ............
              b = ............
          return b, a
      ```
