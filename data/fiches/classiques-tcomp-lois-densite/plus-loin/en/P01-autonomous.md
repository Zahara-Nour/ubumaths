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

1. **The curve.** Study the function ~f~: parity, limits, where it is increasing or decreasing, convexity and points of inflexion. Sketch its curve.
2. **The standard normal distribution.** Let ~a~ be a strictly positive real number.
   a. Show that $P(-a\leqslant Z\leqslant a)=2P(Z\leqslant a)-1$. Calculate this probability for ~a=1~, ~a=2~ and ~a=3~.
   b. Show that ~Z~ has expected value ~0~ and standard deviation ~1~. You may differentiate the function $x\mapsto xf(x)$, and we accept that $af(a)$ tends to ~0~ when ~a~ tends to $+\infty$.
3. **A blood test.** We study a fictitious model: in an imaginary healthy population, the fasting blood sugar level, in g/L, is a random variable ~X~ that follows the normal distribution with mean ~0.90~ and standard deviation ~0.08~. These numbers are chosen for the exercise: they must not be used to read a real blood test.
   a. Find the interval centred at ~0.90~ that contains the results of ~95~ % of this population. Round its end points to the nearest ~0.01~. It is called the “reference interval”.
   b. A healthy person takes ~20~ different tests. We assume that the results are independent and that each one is in its reference interval with probability ~0.95~. Calculate the probability that at least one result is outside. Does a result outside the interval prove that someone is ill?
4. **Where does the bell come from?** We toss a fair coin ~100~ times and let ~S~ be the number of heads. De Moivre's idea is to replace ~S~ with a random variable ~X~ that follows the normal distribution with the same mean and the same standard deviation. As ~S~ only takes integer values, he replaces each integer ~k~ with the interval from ~k-0.5~ to ~k+0.5~.
   a. Calculate $P(45\leqslant S\leqslant 55)$ with a calculator, then with De Moivre's idea. Compare.
   b. We accept a general result, the **central limit theorem**: the sum of a large number of small independent random effects, none of which dominates the others, approximately follows a normal distribution. Explain why it applies to ~S~. Does it allow us to say that every random quantity follows a normal distribution?
