We count deviations in numbers of standard deviations, then look at how the height of the rectangles changes from one value to the next: this gives a differential equation, whose solution is the bell curve.

1.
   a. We write $Z=\dfrac{1}{\sigma}S-\dfrac{\mu}{\sigma}$. By linearity of expectation:

      $$E(Z)=\dfrac{1}{\sigma}E(S)-\dfrac{\mu}{\sigma}=\dfrac{\mu}{\sigma}-\dfrac{\mu}{\sigma}=0$$

      Adding a constant does not change the variance, and multiplying by a constant multiplies the variance by the square of this constant:

      $$V(Z)=\dfrac{1}{\sigma^2}V(S)=\dfrac{\sigma^2}{\sigma^2}=1$$

      **So $E(Z)=0$ and $V(Z)=1$.**

   b. We apply the Bienaymé-Chebyshev inequality to ~Z~, with expected value ~0~ and variance ~1~, taking $\delta=t$, which is strictly positive:

      $$P(|Z-0|\geqslant t)\leqslant\dfrac{V(Z)}{t^2}=\dfrac{1}{t^2}$$

   c. The event $\{|Z|<t\}$ is the complement of $\{|Z|\geqslant t\}$, so $P(|Z|<t)\geqslant1-\dfrac{1}{t^2}$. **The lower bounds are ~0~ for ~t=1~, $\dfrac{3}{4}=0.75$ for ~t=2~ and $\dfrac{8}{9}\approx0.889$ for ~t=3~.** For ~t=1~, we learn nothing.

2.
   a. We repeat ~2m~ times, identically and independently, a trial with two outcomes, and ~S~ counts the heads, whose probability is $\dfrac{1}{2}$. So **~S~ follows the distribution $\mathcal{B}\left(2m\,;\dfrac{1}{2}\right)$**. Its expected value and its variance are:

      $$\begin{align*} \mu &= 2m\times\dfrac{1}{2}=m \\ \sigma^2 &= 2m\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{m}{2} \end{align*}$$

      **So $\mu=m$ and $m=2\sigma^2$.**

   b. The distance between the centres of two neighbouring rectangles is $\dfrac{k+1-\mu}{\sigma}-\dfrac{k-\mu}{\sigma}=\dfrac{1}{\sigma}$. This is exactly the width of a rectangle: each one stops half a width after its centre, where the next one begins.

      The height is the area divided by the width: $P(S=k)\div\dfrac{1}{\sigma}=\sigma P(S=k)$.

      The total area is the sum of the $P(S=k)$ for all the values ~k~ of ~S~: **it is ~1~.**

   c. Here ~2m=100~, so ~m=50~, $\sigma^2=25$ and $\sigma=5$. The calculator gives:

      | $k$ | $50$ | $55$ | $60$ |
      | --- | --- | --- | --- |
      | Abscissa of the centre | $0$ | $1$ | $2$ |
      | Height $5\times P(S=k)$ | $0.3979$ | $0.2424$ | $0.0542$ |

3.
   a. For every integer ~k~ from ~0~ to ~2m~, $P(S=k)=\binom{2m}{k}\times\dfrac{1}{2^{2m}}$. In the quotient, the powers of ~2~ and $(2m)!$ cancel out:

      $$\begin{align*} \dfrac{P(S=m+j+1)}{P(S=m+j)} &= \dfrac{(m+j)!\times(m-j)!}{(m+j+1)!\times(m-j-1)!} \\ &= \dfrac{m-j}{m+j+1} \end{align*}$$

      Indeed, $(m+j+1)!=(m+j+1)\times(m+j)!$ and $(m-j)!=(m-j)\times(m-j-1)!$.

   b. The heights are proportional to the probabilities: the quotient $\dfrac{y_2}{y_1}$ is the one in question 3) a). So:

      $$\begin{align*} \dfrac{y_2-y_1}{y_1} &= \dfrac{y_2}{y_1}-1 \\ &= \dfrac{m-j-(m+j+1)}{m+j+1} \\ &= -\dfrac{2j+1}{m+j+1} \end{align*}$$

   c. Dividing by $\dfrac{1}{\sigma}$ means multiplying by $\sigma$. We then replace ~j~ with $z\sigma$ and ~m~ with $2\sigma^2$:

      $$-\sigma\times\dfrac{2j+1}{m+j+1}=-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}$$

   d. We divide the numerator and the denominator by $\sigma^2$:

      $$-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}=-\dfrac{2z+\dfrac{1}{\sigma}}{2+\dfrac{z}{\sigma}+\dfrac{1}{\sigma^2}}$$

      As $\sigma$ tends to $+\infty$, with ~z~ fixed, $\dfrac{1}{\sigma}$, $\dfrac{z}{\sigma}$ and $\dfrac{1}{\sigma^2}$ tend to ~0~. By the quotient rule for limits, **the limit is $-\dfrac{2z}{2}=-z$**.

4.
   a. The function ~g~ is differentiable, as a product of differentiable functions. The derivative of $z\mapsto e^{\frac{z^2}{2}}$ is $z\mapsto ze^{\frac{z^2}{2}}$. So:

      $$\begin{align*} g'(z) &= f'(z)e^{\frac{z^2}{2}}+f(z)\times ze^{\frac{z^2}{2}} \\ &= (-zf(z)+zf(z))e^{\frac{z^2}{2}} \\ &= 0 \end{align*}$$

      The derivative of ~g~ is zero on the interval $\mathbb{R}$: **~g~ is constant**.

   b. Let ~C~ be this constant. For every real number ~z~, $f(z)e^{\frac{z^2}{2}}=C$, and we multiply by $e^{-\frac{z^2}{2}}$: **$f(z)=Ce^{-\frac{z^2}{2}}$**. Since ~f~ is strictly positive, $C=f(0)>0$.

   c. We get:

      $$\begin{align*} f(0) &= \dfrac{1}{\sqrt{2\pi}}\approx0.3989 \\ f(1) &= \dfrac{1}{\sqrt{2\pi}}e^{-\frac{1}{2}}\approx0.2420 \\ f(2) &= \dfrac{1}{\sqrt{2\pi}}e^{-2}\approx0.0540 \end{align*}$$

      The rectangles in question 2) c) have heights ~0.3979~, ~0.2424~ and ~0.0542~. **With ~100~ tosses, the difference is never more than ~0.001~.**

   d. For every real number ~z~, $f(-z)=f(z)$, because $(-z)^2=z^2$: **~f~ is even**, and its curve is symmetrical about the vertical axis.

      As ~z~ tends to $+\infty$ or to $-\infty$, $-\dfrac{z^2}{2}$ tends to $-\infty$. By composition with the exponential, **~f~ tends to ~0~ at $+\infty$ and at $-\infty$**.

      Since $f'(z)=-zf(z)$ and $f(z)>0$, the number $f'(z)$ has the sign of $-z$. **~f~ is increasing on $]-\infty\,;0]$, then decreasing on $[0\,;+\infty[$.** Its maximum is $f(0)\approx0.3989$.

      We differentiate the product $f'(z)=-zf(z)$:

      $$\begin{align*} f''(z) &= -f(z)-zf'(z) \\ &= -f(z)+z^2f(z) \\ &= (z^2-1)f(z) \end{align*}$$

      Since $f(z)>0$, $f''(z)$ has the sign of $z^2-1$. It changes sign at ~-1~ and at ~1~: **the curve has two points of inflection, with abscissae ~-1~ and ~1~.** The function ~f~ is concave between them, convex outside.

      ```courbe
      x: -4 ; 4
      y: 0 ; 0.5
      grille: 1 ; 0.1
      f(x) = e^(-x^2/2)/sqrt(2*pi)   bleu
      points: A(-1 ; 0.242), B(1 ; 0.242)
      taille: moyenne
      description: The bell curve of the function f, symmetrical about the vertical axis. It rises from 0 to about 0.4 at 0, then falls back towards 0. The points of inflection A and B have abscissae -1 and 1.
      ```

5.
   a. The interval is cut into ~10000~ equal parts, and the area of each rectangle is its height `f(z)` multiplied by its width:

      ```python
      from math import exp, pi, sqrt

      def f(z):
          return exp(-z**2/2) / sqrt(2*pi)

      def area(a, b):
          width = (b - a) / 10000
          total = 0
          for i in range(10000):
              z = a + i*width
              total = total + f(z)*width
          return total
      ```

   b. The program gives, next to the Bienaymé-Chebyshev lower bounds:

      | $t$ | $1$ | $1.96$ | $2$ | $3$ |
      | --- | --- | --- | --- | --- |
      | Area between $-t$ and $t$ | $0.6827$ | $0.9500$ | $0.9545$ | $0.9973$ |
      | Lower bound $1-\dfrac{1}{t^2}$ | $0$ | $0.7397$ | $0.75$ | $0.8889$ |

      **For a sum of many variables, the probability of staying close to the mean is much larger than what the inequality guarantees.** The inequality holds for all distributions and for every ~n~: that is why it is less precise.

6.
   a. For one die, the expected value is $\dfrac{21}{6}=\dfrac{7}{2}$ and the variance is:

      $$\dfrac{1^2+2^2+\ldots+6^2}{6}-\left(\dfrac{7}{2}\right)^2=\dfrac{91}{6}-\dfrac{49}{4}=\dfrac{35}{12}$$

      By linearity, the expected value of the total is $100\times\dfrac{7}{2}=350$. The rolls are independent, so the variances add up: $V(S_{100})=100\times\dfrac{35}{12}=\dfrac{875}{3}$. **The expected value is ~350~ and the standard deviation is $\sqrt{\dfrac{875}{3}}\approx17.08$.**

   b. We apply the inequality to $S_{100}$, with expected value ~350~ and variance $\dfrac{875}{3}$, taking $\delta=30$:

      $$P(|S_{100}-350|\geqslant30)\leqslant\dfrac{875}{3\times30^2}\approx0.324$$

   c. We divide the deviation by the standard deviation: $30\div\sqrt{\dfrac{875}{3}}\approx1.757$. So being at least ~30~ away from ~350~ means having $|Z_{100}|\geqslant1.757$, approximately. The area between ~-1.757~ and ~1.757~ is about ~0.921~, and:

      $$P(|S_{100}-350|\geqslant30)\approx1-0.921=0.079$$

      **The theorem gives ~0.079~, very close to the exact value, ~0.084~.** The inequality only gave "at most ~0.324~".

      We can even explain the small difference. The rectangle for the total ~380~ begins at ~379.5~, half a width before its centre. If we replace ~30~ with ~29.5~, the same calculation gives about ~0.084~.

   d. $S_n$ counts the successes in ~n~ identical and independent trials, so $S_n$ follows the distribution $\mathcal{B}(n\,;p)$: $\mu_n=np$ and $\sigma_n=\sqrt{np(1-p)}$. We divide the numerator and the denominator of $Z_n$ by ~n~:

      $$Z_n=\dfrac{S_n-np}{\sqrt{np(1-p)}}=\dfrac{\dfrac{S_n}{n}-p}{\sqrt{\dfrac{np(1-p)}{n^2}}}=\dfrac{F_n-p}{\sqrt{\dfrac{p(1-p)}{n}}}$$

   e. We have $\dfrac{1}{4}-p(1-p)=p^2-p+\dfrac{1}{4}=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, so **$p(1-p)\leqslant\dfrac{1}{4}$**.

      Let $r=\sqrt{\dfrac{p(1-p)}{n}}$. The event $\{|F_n-p|\leqslant\delta\}$ is $\left\{|Z_n|\leqslant\dfrac{\delta}{r}\right\}$. By question 5) b), the area between ~-1.96~ and ~1.96~ is about ~0.95~. So it is enough to have $\dfrac{\delta}{r}\geqslant1.96$, that is, $1.96r\leqslant\delta$.

      Now $p(1-p)\leqslant\dfrac{1}{4}$, so $r\leqslant\dfrac{1}{2\sqrt{n}}$ and $1.96r\leqslant\dfrac{0.98}{\sqrt{n}}$. It is enough to have $\dfrac{0.98}{\sqrt{n}}\leqslant\delta$, that is, $\sqrt{n}\geqslant\dfrac{0.98}{\delta}$. **Squaring positive numbers: $n\geqslant\left(\dfrac{0.98}{\delta}\right)^2$.**

   f. $\left(\dfrac{0.98}{0.03}\right)^2\approx1067.1$: **it is enough to question ~1068~ people.**

      With the Bienaymé-Chebyshev inequality, the variance of $F_n$ is $\dfrac{p(1-p)}{n}\leqslant\dfrac{1}{4n}$, so:

      $$P(|F_n-p|\geqslant0.03)\leqslant\dfrac{1}{4n\times0.03^2}$$

      This upper bound is at most ~0.05~ when $n\geqslant\dfrac{1}{4\times0.05\times0.03^2}\approx5555.6$, that is, ~5556~ people. **The central limit theorem divides the size of the poll by more than ~5~.** That is why many polls question about ~1000~ people. In exchange, the result is an approximate value, valid for large ~n~, and not a guarantee.
