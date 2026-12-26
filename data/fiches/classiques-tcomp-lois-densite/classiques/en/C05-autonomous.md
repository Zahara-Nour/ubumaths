A stick of length ~1~ metre is broken at random into three pieces. Can we make a triangle with the three pieces? The answer depends on how the stick is broken.

Remember that three pieces make a triangle if and only if the longest one is shorter than the sum of the other two. When they are equal, the triangle is flat: we assume that this case has probability zero. Lengths are in metres.

1. Show that the three pieces make a triangle if and only if each of them is shorter than ~0.5~.
2. First way of breaking: we choose two breaking points at random. Let ~X~ and ~Y~ be their distances from the left end. ~X~ and ~Y~ are independent and follow the uniform distribution on $[0\,;1]$. The point $M(X\,;Y)$ is then a random point in the square below.

   ```figure
   fenetre: -0.17 ; 1.12 ; -0.19 ; 1.12
   taille: moyenne
   description: An empty square of side 1, with a grid every 0.1. On the horizontal axis, the first break X; on the vertical axis, the second break Y.
   ---
   pour i de 1 a 9:
       segment(point(0.1*i, 0, visible=faux), point(0.1*i, 1, visible=faux), couleur="gris", epaisseur=0.5)
       segment(point(0, 0.1*i, visible=faux), point(1, 0.1*i, visible=faux), couleur="gris", epaisseur=0.5)
   polygone(point(0, 0, visible=faux), point(1, 0, visible=faux), point(1, 1, visible=faux), point(0, 1, visible=faux), couleur="noir", epaisseur=2)
   texte(0, -0.06, "0", couleur="noir")
   texte(0.5, -0.06, "0.5", couleur="noir")
   texte(1, -0.06, "1", couleur="noir")
   texte(-0.08, 0.5, "0.5", couleur="noir")
   texte(-0.08, 1, "1", couleur="noir")
   texte(0.5, -0.14, "X", couleur="noir")
   texte(0, 1.07, "Y", couleur="noir")
   ```

   We assume that the probability that ~M~ falls in a region of the square is equal to the area of this region divided by the area of the square. Copy the square, colour the region which makes it possible to form a triangle, then calculate the probability of this event. You may start with the case ~X<Y~.
3. Second way of breaking: we choose a first breaking point ~X~, uniformly distributed on $[0\,;1]$, then we break the longer of the two pieces at a point chosen at random, uniformly, on this piece.
   a. Let ~L~ be the length of the longer piece, before it is broken. Find $P(L\leqslant t)$ for ~t~ in $\left[\dfrac{1}{2}\,;1\right]$. Deduce the distribution of ~L~ and its density ~f~.
   b. Suppose that this piece measures ~t~, with $\dfrac{1}{2}<t<1$. Show that the probability of then making a triangle is $q(t)=\dfrac{1-t}{t}$.
   c. We assume that the required probability is $\displaystyle\int_{1/2}^1 q(t)\times f(t)\,\mathrm{d}t$: each length ~t~ counts according to the density of ~L~. Calculate it.
4. Write a Python program which simulates each way of breaking the stick ~100000~ times and displays the two frequencies of triangles. After `from random import random`, the instruction `random()` imitates the uniform distribution between ~0~ and ~1~. Conclude: what is missing in the question "a stick is broken at random, can we make a triangle?"
