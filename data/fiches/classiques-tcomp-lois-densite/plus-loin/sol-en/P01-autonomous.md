We first study the curve, then we use its symmetry: all the probabilities can then be read from the small table of values.

1. For every real number ~x~, $(-x)^2=x^2$, so ~f(-x)=f(x)~: **~f~ is even**. Its curve is symmetrical about the vertical axis.

   When ~x~ tends to $-\infty$ or to $+\infty$, $-\dfrac{x^2}{2}$ tends to $-\infty$, so the exponential tends to ~0~. **Both limits of ~f~ are equal to ~0~.**

   Let $u(x)=-\dfrac{x^2}{2}$, so $u'(x)=-x$. The derivative of $e^u$ is $u'e^u$, so:

   $$f'(x)=\dfrac{1}{\sqrt{2\pi}}\times(-x)\,e^{-\frac{x^2}{2}}=-xf(x)$$

   An exponential is strictly positive, so ~f(x)>0~: $f'(x)$ has the same sign as ~-x~. **~f~ is increasing on $]-\infty\,;0]$ and decreasing on $[0\,;+\infty[$.** Its maximum is reached at ~0~:

   $$f(0)=\dfrac{1}{\sqrt{2\pi}}\approx0.3989$$

   We differentiate the product $-x\times f(x)$:

   $$\begin{align*} f''(x) &= -f(x)-xf'(x) \\ &= -f(x)+x^2f(x) \\ &= (x^2-1)f(x) \end{align*}$$

   As ~f(x)>0~, $f''(x)$ has the same sign as ~x^2-1~: negative between ~-1~ and ~1~, positive outside. It changes sign at ~-1~ and at ~1~. **The curve has two points of inflexion, at ~-1~ and ~1~ on the horizontal axis**, with height $f(1)\approx0.2420$. It is concave between them and convex outside.

   ```courbe
   x: -4 ; 4
   y: 0 ; 0.5
   grille: 1 ; 0.1
   f(x) = e^(-x^2/2)/sqrt(2*\pi)   bleu   nom=f
   points: I(-1 ; 0.242), J(1 ; 0.242)
   taille: moyenne
   description: The bell-shaped curve of f, symmetrical about the vertical axis. Its top is at a height of about 0.4. The points of inflexion I and J have x-coordinates -1 and 1.
   ```

2.
   a. The curve is symmetrical about the vertical axis. This symmetry swaps the region to the left of ~-a~ and the region to the right of ~a~. Their areas are equal: **$P(Z\leqslant -a)=P(Z\geqslant a)$**.

      Since $P(Z=a)=0$:

      $$P(Z\leqslant -a)=P(Z\geqslant a)=1-P(Z\leqslant a)$$

      To obtain the area between ~-a~ and ~a~, we take the area to the left of ~a~ and remove the area to the left of ~-a~:

      $$\begin{align*} P(-a\leqslant Z\leqslant a) &= P(Z\leqslant a)-P(Z\leqslant -a) \\ &= P(Z\leqslant a)-1+P(Z\leqslant a) \\ &= 2P(Z\leqslant a)-1 \end{align*}$$

      We use the table given in the question:

      $$\begin{align*} P(-1\leqslant Z\leqslant 1) &\approx 2\times0.84134-1 \\ &\approx 0.6827 \\ P(-2\leqslant Z\leqslant 2) &\approx 2\times0.97725-1 \\ &\approx 0.9545 \\ P(-3\leqslant Z\leqslant 3) &\approx 2\times0.99865-1 \\ &\approx 0.9973 \end{align*}$$

   b. By question 1), the derivative of ~-f~ is the function $x\mapsto xf(x)$: **~-f~ is an antiderivative of it**. So, as ~f~ is even:

      $$\int_{-a}^{a} x f(x)\,\mathrm{d}x=-f(a)+f(-a)=0$$

      This integral is zero for every ~a>0~, so its limit is too: **$E(Z)=0$**.

      Let $g(x)=xf(x)$. We differentiate this product, with $f'(x)=-xf(x)$:

      $$g'(x)=f(x)+xf'(x)=f(x)-x^2f(x)$$

      So $x^2f(x)=f(x)-g'(x)$. We integrate from ~-a~ to ~a~. The integral of ~f~ is $P(-a\leqslant Z\leqslant a)$. The integral of $g'$ is $g(a)-g(-a)$:

      $$g(a)-g(-a)=af(a)+af(-a)=2af(a)$$

      We obtain:

      $$\int_{-a}^{a} x^2 f(x)\,\mathrm{d}x=P(-a\leqslant Z\leqslant a)-2af(a)$$

      When ~a~ tends to $+\infty$, $P(-a\leqslant Z\leqslant a)$ tends to the total area, equal to ~1~, and $2af(a)$ tends to ~0~. So the variance of ~Z~ is ~1~, and its standard deviation is $\sqrt{1}=1$. **~Z~ has expected value ~0~ and standard deviation ~1~: it is indeed standardised.**

3.
   a. We first look for ~a>0~ such that $P(-a\leqslant Z\leqslant a)=0.95$. By question 2) a), this means that $2P(Z\leqslant a)-1=0.95$, that is, $P(Z\leqslant a)=0.975$. The table gives ~a=1.96~.

      As ~X=0.90+0.08Z~, the event $\{-1.96\leqslant Z\leqslant1.96\}$ means that ~X~ is between the following two numbers:

      $$\begin{align*} 0.90-1.96\times0.08 &= 0.7432 \\ 0.90+1.96\times0.08 &= 1.0568 \end{align*}$$

      **The reference interval goes from about ~0.74~ g/L to about ~1.06~ g/L.**

   b. The results are independent. The probability that the ~20~ results are all in their interval is $0.95^{20}$. We use the complementary event:

      $$1-0.95^{20}\approx0.6415$$

      **A healthy person has about a ~64~ % chance of having at least one result outside.** The more tests we take, the more ordinary it is for one of them to fall outside its interval by chance alone.

      **No, a result outside does not prove that someone is ill.** The whole population of the model is healthy, and yet about ~5~ % of the people are outside. The interval tells us what is usual.

4.
   a. We repeat the same trial ~100~ times, independently, with probability $\dfrac{1}{2}$ of getting heads. **~S~ follows the binomial distribution with parameters ~100~ and $\dfrac{1}{2}$.** So:

      $$\begin{align*} E(S) &= 100\times\dfrac{1}{2}=50 \\ \sigma(S) &= \sqrt{100\times\dfrac{1}{2}\times\dfrac{1}{2}}=5 \end{align*}$$

      The calculator gives **$P(45\leqslant S\leqslant 55)\approx0.7287$**. It is $P(S\leqslant 55)-P(S\leqslant 44)$.

      We now replace ~S~ with ~X=50+5Z~. The integer ~45~ becomes the interval from ~44.5~ to ~45.5~, the integer ~46~ the one from ~45.5~ to ~46.5~, and so on up to ~55~. Placed end to end, **these intervals form $[44.5\,;55.5]$**. We have:

      $$\begin{align*} 44.5\leqslant 50+5Z &\leqslant 55.5 \\ -5.5\leqslant 5Z &\leqslant 5.5 \\ -1.1\leqslant Z &\leqslant 1.1 \end{align*}$$

      By question 2) a):

      $$\begin{align*} P(-1.1\leqslant Z\leqslant 1.1) &\approx 2\times0.86433-1 \\ &\approx 0.7287 \end{align*}$$

      **The two results are equal to the nearest $10^{-4}$**: the normal distribution is a very good replacement for this binomial distribution.

   b. We write ~1~ when a toss gives heads and ~0~ when it gives tails. Then ~S~ is the sum of ~100~ independent random numbers, and each one counts for little in the total: **the theorem applies to ~S~**.

      **No, not every random quantity follows a normal distribution.** The theorem is only about a sum of many small independent effects. For example, the score on a single fair dice follows a uniform distribution over six values. And a length of time that follows an exponential distribution has a density that is always decreasing, with no symmetry: it is not a bell.
