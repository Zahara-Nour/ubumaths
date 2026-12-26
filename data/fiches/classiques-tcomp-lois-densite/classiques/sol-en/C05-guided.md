A triangle can be made when no piece is too long. The whole question is how the breaking points are chosen.

1.
   a. For breaks at ~0.2~ and at ~0.6~, the pieces measure ~0.2~, ~0.4~ and ~0.4~. The longest is shorter than the sum of the other two: $0.4<0.2+0.4$. **They make a triangle.** For breaks at ~0.1~ and at ~0.3~, the pieces measure ~0.1~, ~0.2~ and ~0.7~. Since $0.7>0.1+0.2$, **they do not make a triangle.**
   b. Let ~m~ be the length of the longest piece. The sum of the three lengths is ~1~, so the sum of the other two is ~1-m~. The pieces make a triangle if and only if ~m<1-m~, that is ~2m<1~, or ~m<0.5~. Saying that the longest is shorter than ~0.5~ is the same as saying that all of them are shorter than ~0.5~. **The condition is proved.**

2.
   a. From left to right, the pieces measure ~X~, ~Y-X~ and ~1-Y~. Each must be shorter than $\dfrac{1}{2}$:

      $$\begin{align*} X &< \dfrac{1}{2} \\ Y-X &< \dfrac{1}{2} \\ 1-Y &< \dfrac{1}{2} \end{align*}$$

      **So the conditions are $X<\dfrac{1}{2}$, $Y<X+\dfrac{1}{2}$ and $Y>\dfrac{1}{2}$.**

   b. For ~X<Y~, the point ~M~ must be to the left of the line with equation $x=\dfrac{1}{2}$, above the line with equation $y=\dfrac{1}{2}$ and below the line with equation $y=x+\dfrac{1}{2}$. We obtain the blue triangle. For ~Y<X~, the two breaks swap roles: we obtain the orange triangle, the reflection of the first one in the line with equation ~y=x~.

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

   c. Each triangle is an isosceles right-angled triangle, and its perpendicular sides measure $\dfrac{1}{2}$. The area of the square is ~1~. So the probability is:

      $$2\times\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=2\times\dfrac{1}{8}=\dfrac{1}{4}$$

      **With two random breaks, we can make a triangle one time in four.**

3.
   a. The two pieces measure ~X~ and ~1-X~. The longer one measures at most ~t~ when both measure at most ~t~: $X\leqslant t$ and $1-X\leqslant t$, that is $X\geqslant 1-t$. **So $L\leqslant t$ is equivalent to $1-t\leqslant X\leqslant t$.** Since ~X~ is uniform on $[0\,;1]$, the probability is the length of this interval:

      $$P(L\leqslant t)=t-(1-t)=2t-1$$

   b. The longer piece always measures between $\dfrac{1}{2}$ and ~1~. Moreover:

      $$P(L\leqslant t)=2t-1=\dfrac{t-\frac{1}{2}}{1-\frac{1}{2}}$$

      This is the cumulative distribution function of the uniform distribution on $\left[\dfrac{1}{2}\,;1\right]$. **So ~L~ follows this distribution.** Its density is the derivative of $t\mapsto 2t-1$: **$f(t)=2$**. Its expected value is the midpoint of the interval:

      $$E(L)=\dfrac{1}{2}\left(\dfrac{1}{2}+1\right)=\dfrac{3}{4}$$

      **The longer of the two pieces measures ~0.75~ m on average.**

4.
   a. The three pieces measure ~C~, ~t-C~ and ~1-t~. Since $t>\dfrac{1}{2}$, the last one is already shorter than $\dfrac{1}{2}$. Two conditions remain: $C<\dfrac{1}{2}$ and $t-C<\dfrac{1}{2}$, that is $C>t-\dfrac{1}{2}$. **So we can make a triangle if and only if $t-\dfrac{1}{2}<C<\dfrac{1}{2}$.**

      Since $\dfrac{1}{2}<t<1$, this interval is contained in $[0\,;t]$. Its length is:

      $$\dfrac{1}{2}-\left(t-\dfrac{1}{2}\right)=1-t$$

      ~C~ follows the uniform distribution on $[0\,;t]$: we divide by ~t~. **So $q(t)=\dfrac{1-t}{t}$.**

   b. We calculate:

      $$\begin{align*} q(0.6) &= \dfrac{0.4}{0.6}=\dfrac{2}{3} \\ q(0.9) &= \dfrac{0.1}{0.9}=\dfrac{1}{9} \end{align*}$$

      **If the stick is first broken near the middle, we have a good chance of making a triangle. If it is broken near one end, we have very little.**

5.
   a. On $\left[\dfrac{1}{2}\,;1\right]$, $f(t)=2$, and we write $\dfrac{1-t}{t}=\dfrac{1}{t}-1$:

      $$\begin{align*} \displaystyle\int_{1/2}^1 \dfrac{1-t}{t}\times 2\,\mathrm{d}t &= \displaystyle\int_{1/2}^1\left(\dfrac{2}{t}-2\right)\,\mathrm{d}t \\ &= \left[2\ln(t)-2t\right]_{1/2}^1 \\ &= -2-\left(2\ln\left(\dfrac{1}{2}\right)-1\right) \\ &= -2+2\ln(2)+1 \\ &= 2\ln(2)-1 \end{align*}$$

      **The probability is $2\ln(2)-1\approx 0.3863$.**

   b. **The second way gives about ~39~% of triangles, against ~25~% for the first.** With two random breaks, both points can fall in the same half of the stick. Then a piece longer than ~0.5~ m is left, and the triangle is impossible. By always breaking the longer piece, we often avoid this case. **Saying "at random" is not enough: we must say how.**

6.
   a. In the first function, `a` and `b` are the two breaks in order from left to right, and `m` is the length of the longest piece. In the second, `t * random()` imitates the uniform distribution between ~0~ and ~t~; the piece of length ~1-t~ never exceeds ~0.5~.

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
      ```

   b. We count the triangles obtained with each method.

      ```python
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
