The two sequences trap $\pi$, one from below and the other from above, and the gap between them is more than halved each time the number of sides is doubled.

1.
   a. The sides of an equilateral triangle all have the same length. In the inscribed hexagon, two of them are radii of the circle: so the side of the hexagon measures ~1~. The perimeter is ~6~ and the semi-perimeter is **~b_0=3~**.

   b. Let ~c~ be the side of the circumscribed hexagon. The height of an equilateral triangle with side ~c~ measures $\dfrac{\sqrt{3}}{2}c$. Here, this height is a radius:

      $$\begin{align*} \dfrac{\sqrt{3}}{2}c &= 1 \\ c &= \dfrac{2}{\sqrt{3}} \end{align*}$$

      The semi-perimeter is the length of three sides:

      $$a_0=3\times\dfrac{2}{\sqrt{3}}=\dfrac{6}{\sqrt{3}}=2\sqrt{3}$$

2. The semi-perimeters ~a_n~ and ~b_n~ are strictly positive, and $b_n<\pi<a_n$ gives ~a_n-b_n>0~.
   a. $$\begin{align*} a_{n+1}-a_n &= \dfrac{2a_nb_n-a_n(a_n+b_n)}{a_n+b_n} \\ &= \dfrac{a_nb_n-a_n^2}{a_n+b_n} \\ &= \dfrac{a_n(b_n-a_n)}{a_n+b_n} \end{align*}$$

      Now ~b_n-a_n<0~, ~a_n>0~ and ~a_n+b_n>0~, so ~a_{n+1}-a_n<0~: the sequence ~(a_n)~ is **decreasing**.

   b. $$\begin{align*} a_{n+1}-b_n &= \dfrac{2a_nb_n-b_n(a_n+b_n)}{a_n+b_n} \\ &= \dfrac{a_nb_n-b_n^2}{a_n+b_n} \\ &= \dfrac{b_n(a_n-b_n)}{a_n+b_n} \end{align*}$$

      This number is strictly positive, so ~a_{n+1}>b_n~. Multiplying by ~b_n>0~, we get ~a_{n+1}b_n>b_n^2~. The square root function is strictly increasing, so:

      $$b_{n+1}=\sqrt{a_{n+1}b_n}>\sqrt{b_n^2}=b_n$$

      The sequence ~(b_n)~ is **increasing**.

3.
   a. Since ~b_{n+1}>b_n~, we have ~a_{n+1}-b_{n+1}<a_{n+1}-b_n~. By question 2) b):

      $$a_{n+1}-b_{n+1}<\dfrac{b_n}{a_n+b_n}(a_n-b_n)$$

      Now ~b_n<a_n~, so ~2b_n<a_n+b_n~, that is $\dfrac{b_n}{a_n+b_n}<\dfrac{1}{2}$. Since ~a_n-b_n>0~:

      $$a_{n+1}-b_{n+1}<\dfrac{a_n-b_n}{2}$$

   b. For ~n=0~, the gap is $a_0-b_0=2\sqrt{3}-3$. For ~n=1~, question 3) a) gives $a_1-b_1<\dfrac{2\sqrt{3}-3}{2}$: the inequality is true for ~n=1~.

      If $a_n-b_n<\dfrac{2\sqrt{3}-3}{2^n}$ for some ~n~, then:

      $$a_{n+1}-b_{n+1}<\dfrac{a_n-b_n}{2}<\dfrac{2\sqrt{3}-3}{2^{n+1}}$$

      The inequality carries over to the next value. Step by step (this is a proof by induction), it is true for every integer ~n>=1~.

      We find ~n~ by trial and error, with $2\sqrt{3}-3\approx0.4641$:

      $$\dfrac{2\sqrt{3}-3}{2^5}\approx0.0145$$

      $$\dfrac{2\sqrt{3}-3}{2^6}\approx0.0073$$

      The integer **~n=6~** guarantees a gap of less than ~0.01~. It corresponds to polygons with $6\times2^6=384$ sides.

4.
   a. The sequence ~(b_n)~ is increasing and the sequence ~(a_n)~ is decreasing. Moreover:

      $$0<a_n-b_n<\dfrac{2\sqrt{3}-3}{2^n}$$

      Now ~2^n~ becomes as large as we like, so the gap gets closer and closer to ~0~: the sequences are **adjacent**. They approach the same number. Since $b_n<\pi<a_n$ for every ~n~, this number is **$\pi$**.

   b. When the new `b` is worked out, the variable `a` already contains ~a_{n+1}~, as in the formula:

      ```python
      from math import sqrt

      def archimede(n):
          a = 2 * sqrt(3)
          b = 3
          for k in range(n):
              a = 2 * a * b / (a + b)
              b = sqrt(a * b)
          return b, a
      ```

      We have $96=6\times2^4$, so ~n=4~. The call `archimede(4)` gives $b_4\approx3.14103$ and $a_4\approx3.14271$. Hence:

      $$3.141<\pi<3.143$$

      The actual gap, about ~0.0017~, is much smaller than what question 3) b) guarantees: $\dfrac{2\sqrt{3}-3}{2^4}\approx0.029$.
