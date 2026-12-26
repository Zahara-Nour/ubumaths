A stick of length ~1~ metre is broken at random into three pieces. Can we make a triangle with the three pieces? The answer depends on how the stick is broken.

Remember that three pieces make a triangle if and only if the longest one is shorter than the sum of the other two. When they are equal, the triangle is flat: we assume that this case has probability zero. Lengths are in metres.

1. The condition.
   a. The stick is broken at ~0.2~ and at ~0.6~ from its left end. What are the lengths of the pieces? Do they make a triangle? Same question for breaks at ~0.1~ and at ~0.3~.
   b. Show that the three pieces make a triangle if and only if each of them is shorter than ~0.5~.
2. First way of breaking: we choose two breaking points at random. Let ~X~ and ~Y~ be their distances from the left end. ~X~ and ~Y~ are independent and follow the uniform distribution on $[0\,;1]$.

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

   a. Suppose that ~X<Y~. Express the lengths of the three pieces in terms of ~X~ and ~Y~. Deduce three inequalities which translate the condition of question 1) b).
   b. The point $M(X\,;Y)$ is a random point in the square. Copy this square and colour the points such that ~X<Y~ which are suitable. Complete it with the points such that ~Y<X~.
   c. We assume that the probability that ~M~ falls in a region of the square is equal to the area of this region divided by the area of the square. Calculate the probability of making a triangle.
3. Second way of breaking: we choose a first breaking point ~X~, uniformly distributed on $[0\,;1]$, then we break the longer of the two pieces at random. Let ~L~ be the length of this longer piece, before it is broken.
   a. Let ~t~ be a number in $\left[\dfrac{1}{2}\,;1\right]$. Show that $L\leqslant t$ is equivalent to $1-t\leqslant X\leqslant t$. Deduce $P(L\leqslant t)$.
   b. Show that ~L~ follows a uniform distribution. Give its density ~f~ and its expected value.
4. Suppose that the longer piece measures ~t~, with $\dfrac{1}{2}<t<1$. We break it at the distance ~C~ from one of its ends, where ~C~ follows the uniform distribution on $[0\,;t]$. Let $q(t)$ be the probability of then making a triangle.
   a. Show that the three pieces make a triangle if and only if $t-\dfrac{1}{2}<C<\dfrac{1}{2}$. Deduce that $q(t)=\dfrac{1-t}{t}$.
   b. Calculate $q(0.6)$ and $q(0.9)$. Comment.
5. We assume that the probability of making a triangle with the second way of breaking is $\displaystyle\int_{1/2}^1 q(t)\times f(t)\,\mathrm{d}t$: each length ~t~ counts according to the density of ~L~.
   a. Calculate this integral. Give the exact value, then round it to $10^{-4}$.
   b. Compare the two ways of breaking. Why is the second one more favourable?
6. We check with a simulation. In Python, after `from random import random`, the instruction `random()` imitates the uniform distribution between ~0~ and ~1~.
   a. Write two functions `method1()` and `method2()` which each simulate one way of breaking the stick. They return `True` if the pieces make a triangle and `False` otherwise.
   b. Calculate the frequency of triangles over ~100000~ trials, for each method. Compare with the probabilities.
