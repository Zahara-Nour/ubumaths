Everything rests on one equality: expanding $(x-a)(x-b)(x-c)$ brings out the sum of the roots, the sum of their products in pairs, and their product.

1.
   a. We expand the first two factors:

      $$(x-a)(x-b)=x^2-(a+b)x+ab$$

      Then we multiply by ~x-c~:

      $$\begin{align*} &\left(x^2-(a+b)x+ab\right)(x-c) \\ &= x^3-cx^2-(a+b)x^2 \\ &+(a+b)cx+abx-abc \\ &= x^3-(a+b+c)x^2 \\ &+(ac+bc+ab)x-abc \end{align*}$$

      Since $ac+bc+ab=ab+bc+ca$, this is the required equality.

   b. By tool 2, $x^3+mx^2+nx+r=(x-a)(x-b)(x-c)$ for every real number ~x~. We compare the coefficients with those of question a) (tool 1): $m=-(a+b+c)$, $n=ab+bc+ca$ and $r=-abc$. So:

      $$\begin{align*} a+b+c &= -m \\ ab+bc+ca &= n \\ abc &= -r \end{align*}$$

   c. We multiply ~a~, then ~b~, then ~c~ by the second bracket:

      $$\begin{align*} a(a+b+c) &= a^2+ab+ac \\ b(a+b+c) &= ab+b^2+bc \\ c(a+b+c) &= ca+bc+c^2 \end{align*}$$

      We add these three lines. Each product $ab$, $bc$ and $ca$ appears twice, so:

      $$(a+b+c)^2=a^2+b^2+c^2+2(ab+bc+ca)$$

2.
   a. We replace the three expressions by their values in the equality of question 1) a). For every real number ~x~:

      $$(x-a)(x-b)(x-c)=x^3-4x^2+x+6$$

      For ~x=a~, ~x=b~ or ~x=c~, one of the factors is zero, so the product is zero. **The three numbers are solutions of ~x^3-4x^2+x+6=0~.** Moreover, there is no other solution, because a product is zero only if one of its factors is zero.

   b. We replace ~x~ by ~-1~: ~(-1)^3-4*(-1)^2+(-1)+6=-1-4-1+6=0~. So ~-1~ is indeed a solution. Then we expand the right-hand side:

      $$\begin{align*} &(x+1)(x^2-5x+6) \\ &= x^3-5x^2+6x+x^2-5x+6 \\ &= x^3-4x^2+x+6 \end{align*}$$

   c. The equation can be written $(x+1)(x^2-5x+6)=0$, that is ~x=-1~ or ~x^2-5x+6=0~. The discriminant of ~x^2-5x+6~ is $\Delta=(-5)^2-4\times1\times6=1$. The two solutions are $\dfrac{5-1}{2}=2$ and $\dfrac{5+1}{2}=3$.

      The equation has exactly three solutions, so they are the three numbers we are looking for: **~-1~, ~2~ and ~3~**, in any order. We check:

      $$\begin{align*} -1+2+3 &= 4 \\ (-1)\times2+2\times3+3\times(-1) &= -2+6-3=1 \\ (-1)\times2\times3 &= -6 \end{align*}$$

3.
   a. The cuboid has ~4~ edges of each length, so $4(a+b+c)=48$, hence $a+b+c=12$.

      It has ~2~ faces of each kind, with areas $ab$, $bc$ and $ca$, so $2(ab+bc+ca)=94$, hence $ab+bc+ca=47$.

      Its volume is $abc$, so $abc=60$.

   b. By question 1) c), $a^2+b^2+c^2=(a+b+c)^2-2(ab+bc+ca)$. So:

      $$d^2=12^2-2\times47=144-94=50$$

      The length ~d~ is positive, so $d=\sqrt{50}=5\sqrt{2}$. **The space diagonal measures $5\sqrt{2}\,\text{cm}$, about $7.07\,\text{cm}$**, although we do not know the dimensions yet.

   c. As in question 2) a), ~a~, ~b~ and ~c~ are solutions of the equation:

      $$x^3-12x^2+47x-60=0$$

      We replace ~x~ by ~3~: ~27-108+141-60=0~. So ~3~ is indeed a solution. We expand:

      $$\begin{align*} &(x-3)(x^2+px+q) \\ &= x^3+px^2+qx-3x^2-3px-3q \\ &= x^3+(p-3)x^2+(q-3p)x-3q \end{align*}$$

      We compare the coefficients with those of ~x^3-12x^2+47x-60~:

      $$\begin{align*} p-3 &= -12 \\ q-3p &= 47 \\ -3q &= -60 \end{align*}$$

      The first equality gives ~p=-9~ and the third one gives ~q=20~. The second one then holds: ~20-3*(-9)=47~. So:

      $$x^3-12x^2+47x-60=(x-3)(x^2-9x+20)$$

   d. The dimensions are ~3~ and the solutions of ~x^2-9x+20=0~. The discriminant is $\Delta=(-9)^2-4\times1\times20=1$. The solutions are $\dfrac{9-1}{2}=4$ and $\dfrac{9+1}{2}=5$.

      **The cuboid has dimensions $3\,\text{cm}$, $4\,\text{cm}$ and $5\,\text{cm}$.** We find again ~d^2=9+16+25=50~, so $d=5\sqrt{2}$.

4.
   a. We work out the four values:

      | $x$ | $-2$ | $-1$ | $1$ | $2$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $-1$ | $3$ | $-1$ | $3$ |

      The function ~f~ changes sign between ~-2~ and ~-1~, between ~-1~ and ~1~, then between ~1~ and ~2~. So the graph crosses the ~x~-axis at least once in each of these three intervals. **The equation has at least three distinct solutions**, with:

      $$-2<a<-1<b<1<c<2$$

      ```courbe
      x: -3 ; 3
      y: -3 ; 4
      taille: petite
      f(x) = x^3 - 3x + 1   bleu
      description: The graph of the function f crosses the x-axis three times.
      ```

   b. By tool 2, $f(x)=(x-a)(x-b)(x-c)$ for every real number ~x~. This product is zero only if ~x=a~, ~x=b~ or ~x=c~: **there are no other solutions**.

      We write $f(x)=x^3+0x^2-3x+1$. With ~m=0~, ~n=-3~ and ~r=1~, question 1) b) gives:

      $$\begin{align*} a+b+c &= 0 \\ ab+bc+ca &= -3 \\ abc &= -1 \end{align*}$$

   c. By question 1) c):

      $$\begin{align*} &a^2+b^2+c^2 \\ &= (a+b+c)^2-2(ab+bc+ca) \\ &= 0-2\times(-3) \\ &= 6 \end{align*}$$

      **The sum of the squares of the three solutions is ~6~.**

   d. We have ~f(0)=1~, so ~0~ is not a solution: ~a~, ~b~ and ~c~ are not zero and we can divide by these numbers. The common denominator is $abc$:

      $$\begin{align*} \dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c} &= \dfrac{bc+ca+ab}{abc} \\ &= \dfrac{-3}{-1} \\ &= 3 \end{align*}$$

      **The sum of the reciprocals of the three solutions is ~3~.**

   e. The number ~a~ is a solution of the equation, so $a^3-3a+1=0$, that is $a^3=3a-1$. In the same way, $b^3=3b-1$ and $c^3=3c-1$. We add these three equalities:

      $$a^3+b^3+c^3=3(a+b+c)-3=-3$$

      **The sum of the cubes of the three solutions is ~-3~.**

   f. With the approximate values, $a^2+b^2+c^2\approx5.998$, $a^3+b^3+c^3\approx-2.997$ and:

      $$\dfrac{1}{a}+\dfrac{1}{b}+\dfrac{1}{c}\approx3.002$$

      These results are very close to ~6~, ~-3~ and ~3~: the small gaps come from rounding. **We have found exact values without knowing the solutions.**
