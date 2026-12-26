A triangle can be made when no piece is too long. The whole question is how the breaking points are chosen.

1. Let ~m~ be the length of the longest piece. The sum of the three lengths is ~1~, so the sum of the other two is ~1-m~. The pieces make a triangle if and only if ~m<1-m~, that is ~2m<1~, or ~m<0.5~. Saying that the longest is shorter than ~0.5~ is the same as saying that all of them are shorter than ~0.5~. **The condition is proved.**

2. First suppose that ~X<Y~. From left to right, the pieces measure ~X~, ~Y-X~ and ~1-Y~. Each must be shorter than $\dfrac{1}{2}$: **$X<\dfrac{1}{2}$, $Y<X+\dfrac{1}{2}$ and $Y>\dfrac{1}{2}$**. These three conditions define the blue triangle. For ~Y<X~, the two breaks swap roles: we obtain the orange triangle, the reflection of the first one in the line with equation ~y=x~.

   ```figure
   fenetre: -0.17 ; 1.12 ; -0.19 ; 1.12
   taille: moyenne
   description: The square of side 1 and its dashed diagonal. Above the diagonal, a blue triangle with vertices (0 ; 0.5), (0.5 ; 0.5) and (0.5 ; 1). Below it, its reflection in orange, with vertices (0.5 ; 0), (0.5 ; 0.5) and (1 ; 0.5).
   ---
   polygone(point(0, 0.5, visible=faux), point(0.5, 0.5, visible=faux), point(0.5, 1, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.3)
   polygone(point(0.5, 0, visible=faux), point(0.5, 0.5, visible=faux), point(1, 0.5, visible=faux), couleur="orange", remplissage="orange", opacite_fond=0.3)
   segment(point(0, 0, visible=faux), point(1, 1, visible=faux), couleur="noir", trait="tirets")
   polygone(point(0, 0, visible=faux), point(1, 0, visible=faux), point(1, 1, visible=faux), point(0, 1, visible=faux), couleur="noir", epaisseur=2)
   texte(0, -0.06, "0", couleur="noir")
   texte(0.5, -0.06, "0.5", couleur="noir")
   texte(1, -0.06, "1", couleur="noir")
   texte(-0.08, 0.5, "0.5", couleur="noir")
   texte(-0.08, 1, "1", couleur="noir")
   texte(0.18, 0.85, "X < Y", couleur="bleu")
   texte(0.82, 0.15, "Y < X", couleur="orange")
   texte(0.5, -0.14, "X", couleur="noir")
   texte(0, 1.07, "Y", couleur="noir")
   ```

   Each triangle is an isosceles right-angled triangle, and its perpendicular sides measure $\dfrac{1}{2}$. The area of the square is ~1~. So the probability is:

   $$2\times\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=2\times\dfrac{1}{8}=\dfrac{1}{4}$$

   **With two random breaks, we can make a triangle one time in four.**

3.
   a. The two pieces measure ~X~ and ~1-X~. For ~t~ in $\left[\dfrac{1}{2}\,;1\right]$, the longer one measures at most ~t~ when $X\leqslant t$ and $1-X\leqslant t$, that is when $1-t\leqslant X\leqslant t$. Since ~X~ is uniform on $[0\,;1]$:

      $$P(L\leqslant t)=t-(1-t)=2t-1$$

      The density of ~L~ is the derivative of this function: **$f(t)=2$ on $\left[\dfrac{1}{2}\,;1\right]$**. It is constant. **So ~L~ follows the uniform distribution on $\left[\dfrac{1}{2}\,;1\right]$.**

   b. Let ~C~ be the distance between the second break and one end of the piece of length ~t~. ~C~ follows the uniform distribution on $[0\,;t]$. The three pieces measure ~C~, ~t-C~ and ~1-t~. Since $t>\dfrac{1}{2}$, the last one is shorter than $\dfrac{1}{2}$. What remains is $C<\dfrac{1}{2}$ and $t-C<\dfrac{1}{2}$, that is:

      $$t-\dfrac{1}{2}<C<\dfrac{1}{2}$$

      This interval is contained in $[0\,;t]$, and its length is $\dfrac{1}{2}-\left(t-\dfrac{1}{2}\right)=1-t$. We divide it by ~t~: **$q(t)=\dfrac{1-t}{t}$**.

   c. We replace $f(t)$ with ~2~, and write $\dfrac{1-t}{t}=\dfrac{1}{t}-1$:

      $$\begin{align*} \displaystyle\int_{1/2}^1 \dfrac{1-t}{t}\times 2\,\mathrm{d}t &= \displaystyle\int_{1/2}^1\left(\dfrac{2}{t}-2\right)\,\mathrm{d}t \\ &= \left[2\ln(t)-2t\right]_{1/2}^1 \\ &= -2-\left(2\ln\left(\dfrac{1}{2}\right)-1\right) \\ &= 2\ln(2)-1 \end{align*}$$

      **The probability is $2\ln(2)-1\approx 0.3863$, more than $\dfrac{1}{4}$.** By always breaking the longer piece, we often avoid being left with a piece longer than ~0.5~ m.

4. In the first function, `a` and `b` are the two breaks in order from left to right, and `m` is the length of the longest piece. In the second, `t * random()` imitates the uniform distribution between ~0~ and ~t~; the piece of length ~1-t~ never exceeds ~0.5~.

   ```python
   from random import random

   def method1():
       x = random()
       y = random()
       a = min(x, y)
       b = max(x, y)
       m = max(a, b - a, 1 - b)
       return m < 0.5

   def method2():
       x = random()
       t = max(x, 1 - x)
       c = t * random()
       return c < 0.5 and t - c < 0.5

   n = 100000
   triangles1 = 0
   triangles2 = 0
   for k in range(n):
       if method1():
           triangles1 = triangles1 + 1
       if method2():
           triangles2 = triangles2 + 1
   print(triangles1 / n)
   print(triangles2 / n)
   ```

   The frequencies change with each run. The first is almost always between ~0.244~ and ~0.256~, the second between ~0.38~ and ~0.393~. **They agree with the probabilities ~0.25~ and ~0.3863~.**

   **The question asked does not have a single answer: the way of breaking the stick is missing.** Saying "at random" is not enough, we must say how.
