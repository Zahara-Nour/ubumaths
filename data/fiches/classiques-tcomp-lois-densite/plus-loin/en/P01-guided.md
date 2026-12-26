When we measure the heights of thousands of adults, or when we repeat the same measurement a thousand times, the results are often spread out along a bell-shaped curve. De Moivre studied this curve in the 18th century, followed by Laplace and Gauss. We are going to understand where it comes from and how it is used.

**A density on the whole of $\mathbb{R}$.** For every real number ~x~, let:

$$f(x)=\dfrac{1}{\sqrt{2\pi}}\,e^{-\frac{x^2}{2}}$$

We say that a random variable ~Z~ follows the **standard normal distribution** if its probability density function is ~f~. Probabilities are areas, as for the other continuous distributions:

- for all real numbers $r\leqslant s$, $P(r\leqslant Z\leqslant s)=\displaystyle\int_r^s f(x)\,\mathrm{d}x$;
- $P(Z\leqslant z)$ is the area of the whole region under the curve of ~f~, to the left of the value ~z~ on the horizontal axis.

**What we accept without proof.** The total area under the curve of ~f~ is equal to ~1~. The usual rules still hold: $P(Z=c)=0$ and $P(Z>c)=1-P(Z\leqslant c)$. Finally, no antiderivative of ~f~ can be written with the functions we know. So we use approximate values, calculated by a computer:

| $z$ | $P(Z\leqslant z)$ |
| --- | --- |
| $1$ | $0.84134$ |
| $1.1$ | $0.86433$ |
| $1.96$ | $0.97500$ |
| $2$ | $0.97725$ |
| $3$ | $0.99865$ |

The probabilities asked for will be rounded to the nearest $10^{-4}$.

**Mean (expected value) and variance.** The density ~f~ is not zero outside an interval $[-a\,;a]$. So we first calculate the integral from ~-a~ to ~a~, then we let ~a~ tend to $+\infty$:

- the expected value $E(Z)$ is the limit of $\displaystyle\int_{-a}^{a} x f(x)\,\mathrm{d}x$;
- if $E(Z)=0$, the variance of ~Z~ is the limit of $\displaystyle\int_{-a}^{a} x^2 f(x)\,\mathrm{d}x$.

**Other normal distributions.** Let $\mu$ be a real number and $\sigma$ a strictly positive real number. We say that ~X~ follows the normal distribution with mean $\mu$ and standard deviation $\sigma$ if $X=\mu+\sigma Z$, where ~Z~ follows the standard normal distribution.

1. **The shape of the curve.**
   a. Show that ~f~ is an even function. Find its limits at $-\infty$ and at $+\infty$.
   b. Show that, for every real number ~x~, $f'(x)=-xf(x)$. Deduce where ~f~ is increasing or decreasing, and its maximum.
   c. Show that, for every real number ~x~, $f''(x)=(x^2-1)f(x)$. Deduce the points of inflexion of the curve, then sketch this curve.
2. **Using the symmetry.** Let ~a~ be a strictly positive real number.
   a. Explain why $P(Z\leqslant 0)=\dfrac{1}{2}$ and why $P(Z\leqslant -a)=P(Z\geqslant a)$.
   b. Deduce that $P(-a\leqslant Z\leqslant a)=2P(Z\leqslant a)-1$.
   c. Calculate this probability for ~a=1~, ~a=1.96~, ~a=2~ and ~a=3~.
3. **Why “standard”?** A random variable is standardised if its expected value is ~0~ and its standard deviation is ~1~. Let ~a~ be a strictly positive real number.
   a. Using question 1) b), give an antiderivative of the function $x\mapsto xf(x)$. Calculate $\displaystyle\int_{-a}^{a} x f(x)\,\mathrm{d}x$, then $E(Z)$.
   b. For every real number ~x~, let $g(x)=xf(x)$. Show that $g'(x)=f(x)-x^2f(x)$. Deduce that:

      $$\int_{-a}^{a} x^2 f(x)\,\mathrm{d}x=P(-a\leqslant Z\leqslant a)-2af(a)$$

   c. We accept that $af(a)$ tends to ~0~ when ~a~ tends to $+\infty$. Calculate the variance of ~Z~ and conclude.
4. **A blood test.** We study a fictitious model: in an imaginary healthy population, the fasting blood sugar level, in g/L, is a random variable ~X~ that follows the normal distribution with mean $\mu=0.90$ and standard deviation $\sigma=0.08$. These numbers are chosen for the exercise: they must not be used to read a real blood test.
   a. Show that $P(\mu-\sigma\leqslant X\leqslant\mu+\sigma)=P(-1\leqslant Z\leqslant 1)$. In the same way, what is $P(\mu-2\sigma\leqslant X\leqslant\mu+2\sigma)$? Do these results depend on the values of $\mu$ and $\sigma$?
   b. The laboratory calls the interval from $\mu-1.96\sigma$ to $\mu+1.96\sigma$ the “reference interval”. Calculate its end points, rounded to the nearest ~0.01~. What proportion of this population has a result in this interval? Does a result outside the interval prove that someone is ill?
   c. A healthy person takes ~20~ different tests. We assume that the results are independent and that each one is in its reference interval with probability ~0.95~. Calculate the probability that at least one result is outside. Interpret.
5. **Where does the bell come from?** We toss a fair coin ~100~ times and let ~S~ be the number of heads.
   a. Give the distribution of ~S~, its expected value and its standard deviation. With a calculator, calculate $P(45\leqslant S\leqslant 55)$.
   b. De Moivre's idea is to replace ~S~ with a random variable ~X~ that follows the normal distribution with the same mean and the same standard deviation: ~X=50+5Z~. But ~S~ only takes integer values, whereas ~X~ takes all real values. So we replace each integer ~k~ with the interval from ~k-0.5~ to ~k+0.5~. Which interval then replaces the integers from ~45~ to ~55~? Calculate the probability that ~X~ is in this interval, then compare with question 5) a).
   c. We accept a general result, the **central limit theorem**: the sum of a large number of small independent random effects, none of which dominates the others, approximately follows a normal distribution. Explain why it applies to ~S~. Does it allow us to say that every random quantity follows a normal distribution?
