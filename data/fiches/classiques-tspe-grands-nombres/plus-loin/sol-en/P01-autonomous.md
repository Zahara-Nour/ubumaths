We look at how the height of the rectangles changes from one value to the next: this gives a differential equation, whose solution is the bell curve. We then replace probabilities with areas under this curve.

1. **The parameters.** ~S~ counts the heads in ~2m~ identical and independent trials, so ~S~ follows the distribution $\mathcal{B}\left(2m\,;\dfrac{1}{2}\right)$. Thus **$\mu=2m\times\dfrac{1}{2}=m$ and $\sigma^2=2m\times\dfrac{1}{4}=\dfrac{m}{2}$**, so $m=2\sigma^2$. The height of a rectangle is its area divided by its width $\dfrac{1}{\sigma}$: **it is $\sigma P(S=k)$**.

   **The relative change.** The heights $y_1$ and $y_2$ are proportional to the probabilities, so the quotient $\dfrac{y_2}{y_1}$ is the one given in the question:

   $$\begin{align*} \dfrac{y_2-y_1}{y_1} &= \dfrac{y_2}{y_1}-1 \\ &= \dfrac{m-j-(m+j+1)}{m+j+1} \\ &= -\dfrac{2j+1}{m+j+1} \end{align*}$$

   Dividing by the step $\dfrac{1}{\sigma}$ means multiplying by $\sigma$. We replace ~j~ with $z\sigma$ and ~m~ with $2\sigma^2$. We get:

   $$-\dfrac{\sigma(2z\sigma+1)}{2\sigma^2+z\sigma+1}=-\dfrac{2z+\dfrac{1}{\sigma}}{2+\dfrac{z}{\sigma}+\dfrac{1}{\sigma^2}}$$

   The last form comes from dividing the numerator and the denominator by $\sigma^2$. As $\sigma$ tends to $+\infty$, with ~z~ fixed, $\dfrac{1}{\sigma}$, $\dfrac{z}{\sigma}$ and $\dfrac{1}{\sigma^2}$ tend to ~0~. By the quotient rule for limits, **the limit is $-\dfrac{2z}{2}=-z$**.

2. **Solving.** The function ~g~ is differentiable, as a product of differentiable functions. The derivative of $z\mapsto e^{\frac{z^2}{2}}$ is $z\mapsto ze^{\frac{z^2}{2}}$. So:

   $$\begin{align*} g'(z) &= f'(z)e^{\frac{z^2}{2}}+f(z)\times ze^{\frac{z^2}{2}} \\ &= (-zf(z)+zf(z))e^{\frac{z^2}{2}} \\ &= 0 \end{align*}$$

   The derivative of ~g~ is zero on the interval $\mathbb{R}$, so ~g~ is constant, equal to a real number ~C~, and $f(z)=Ce^{-\frac{z^2}{2}}$. Since ~f~ is strictly positive, $C=f(0)>0$. Conversely, if $f(z)=Ce^{-\frac{z^2}{2}}$ with ~C>0~, then ~f~ is strictly positive and $f'(z)=-zf(z)$. **The possible functions are the functions $z\mapsto Ce^{-\frac{z^2}{2}}$, with ~C>0~.** The condition on the area gives $f(z)=\dfrac{1}{\sqrt{2\pi}}e^{-\frac{z^2}{2}}$.

   **The study.** Since $(-z)^2=z^2$, **~f~ is even**. As ~z~ tends to $+\infty$ or to $-\infty$, $-\dfrac{z^2}{2}$ tends to $-\infty$, so, by composition with the exponential, **$f(z)$ tends to ~0~**.

   The number $f'(z)=-zf(z)$ has the sign of $-z$. **~f~ is increasing on $]-\infty\,;0]$, then decreasing on $[0\,;+\infty[$**, with maximum $f(0)$.

   $$\begin{align*} f''(z) &= -f(z)-zf'(z) \\ &= (z^2-1)f(z) \end{align*}$$

   $f''(z)$ has the sign of $z^2-1$, which changes sign at ~-1~ and at ~1~. **The curve has two points of inflection, with abscissae ~-1~ and ~1~.**

   ```courbe
   x: -4 ; 4
   y: 0 ; 0.5
   grille: 1 ; 0.1
   f(x) = e^(-x^2/2)/sqrt(2*pi)   bleu
   points: A(-1 ; 0.242), B(1 ; 0.242)
   taille: moyenne
   description: The bell curve of the function f, symmetrical about the vertical axis. It rises from 0 to about 0.4 at 0, then falls back towards 0. The points of inflection A and B have abscissae -1 and 1.
   ```

   **One hundred tosses.** Here $\mu=50$ and $\sigma=5$. The abscissae ~0~, ~1~ and ~2~ correspond to $50$, $55$ and $60$ heads. The calculator gives:

   | $k$ | $50$ | $55$ | $60$ |
   | --- | --- | --- | --- |
   | Abscissa $z$ | $0$ | $1$ | $2$ |
   | Height $5\times P(S=k)$ | $0.3979$ | $0.2424$ | $0.0542$ |
   | $f(z)$ | $0.3989$ | $0.2420$ | $0.0540$ |

   **The difference is never more than ~0.001~.**

3. **The program.** The area of each rectangle is its height `f(z)` multiplied by its width:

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

   **The standard deviation.** For one die, the expected value is $\dfrac{21}{6}=\dfrac{7}{2}$ and the variance is $\dfrac{91}{6}-\left(\dfrac{7}{2}\right)^2=\dfrac{35}{12}$. Let $S_{100}$ be the total of the ~100~ dice. By linearity, its expected value is $100\times\dfrac{7}{2}=350$. The rolls are independent, so the variances add up: $V(S_{100})=100\times\dfrac{35}{12}=\dfrac{875}{3}$. **The standard deviation is $\sqrt{\dfrac{875}{3}}\approx17.08$.**

   **The theorem.** Since $30\div\sqrt{\dfrac{875}{3}}\approx1.757$, being at least ~30~ away from ~350~ means having $|Z_{100}|\geqslant1.757$, approximately. The call `area(-1.757, 1.757)` gives about ~0.921~, so:

   $$P(|S_{100}-350|\geqslant30)\approx1-0.921=0.079$$

   **The upper bound.** We apply the Bienaymé-Chebyshev inequality to $S_{100}$, with expected value ~350~ and variance $\dfrac{875}{3}$, taking $\delta=30$:

   $$P(|S_{100}-350|\geqslant30)\leqslant\dfrac{875}{3\times30^2}\approx0.324$$

   **The theorem gives ~0.079~, very close to the exact value, ~0.084~. The inequality only says "at most ~0.324~": it is true, but not very precise.**

4. **With the theorem.** Let $X_i=1$ if person number ~i~ is in favour, $X_i=0$ otherwise. The sum $S_n$ of the $X_i$ follows the distribution $\mathcal{B}(n\,;p)$, so $\mu_n=np$ and $\sigma_n=\sqrt{np(1-p)}$. Since $F_n=\dfrac{S_n}{n}$, we divide the numerator and the denominator of $Z_n$ by ~n~:

   $$Z_n=\dfrac{S_n-np}{\sqrt{np(1-p)}}=\dfrac{F_n-p}{r}$$

   where $r=\sqrt{\dfrac{p(1-p)}{n}}$. So the event $\{|F_n-p|\leqslant0.03\}$ is $\left\{|Z_n|\leqslant\dfrac{0.03}{r}\right\}$. For its probability to be at least ~0.95~, approximately, it is enough to have $\dfrac{0.03}{r}\geqslant1.96$, that is, $1.96r\leqslant0.03$.

   We do not know ~p~, but $\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant0$, so $p(1-p)\leqslant\dfrac{1}{4}$ and $r\leqslant\dfrac{1}{2\sqrt{n}}$. So it is enough to have $\dfrac{0.98}{\sqrt{n}}\leqslant0.03$, that is:

   $$n\geqslant\left(\dfrac{0.98}{0.03}\right)^2\approx1067.1$$

   **Questioning ~1068~ people is enough.**

   **With the inequality.** The variance of $F_n$ is $\dfrac{p(1-p)}{n}\leqslant\dfrac{1}{4n}$, so:

   $$P(|F_n-p|\geqslant0.03)\leqslant\dfrac{1}{4n\times0.03^2}$$

   This upper bound is at most ~0.05~ when $n\geqslant\dfrac{1}{4\times0.05\times0.03^2}\approx5555.6$, that is, ~5556~ people. **The central limit theorem divides the size of the poll by more than ~5~.** In exchange, the result is an approximate value, valid for large ~n~, and not a guarantee.
