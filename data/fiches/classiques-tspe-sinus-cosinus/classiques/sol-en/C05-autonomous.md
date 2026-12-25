The exponential sets the height of the oscillations, the cosine sets their rhythm.

1. For every $t\geqslant0$, $-1\leqslant\cos(2.4t)\leqslant1$. We multiply by $10\mathrm{e}^{-0.7t}$, which is strictly positive:

   $$-10\mathrm{e}^{-0.7t}\leqslant y(t)\leqslant10\mathrm{e}^{-0.7t}$$

   As ~t~ tends to $+\infty$, $-0.7t$ tends to $-\infty$, so $\mathrm{e}^{-0.7t}$ tends to ~0~. By the squeeze theorem, **$y(t)$ tends to ~0~**. The body returns towards its equilibrium position.

   ```courbe
   x: 0 ; 6
   y: -11 ; 11
   grille: 1 ; 5
   f(x) = 10*e^(-0.7*x)*cos(2.4*x)   bleu
   g(x) = 10*e^(-0.7*x)   orange pointillé
   h(x) = -10*e^(-0.7*x)   orange pointillé
   axes: x = time (s) ; y = displacement (cm)
   description: The curve of y, in blue, oscillates between the two curves dotted in orange, which are symmetrical about the x-axis and get closer to this axis. The oscillations become very small after 4 seconds.
   ```

   In blue, the curve of ~y~; dotted in orange, the two curves that enclose it.

2.
   a. Let $N(\theta)=7\cos\theta+24\sin\theta$.

      **On $\left[0\,;\dfrac{\pi}{2}\right]$**, $\cos\theta$ and $\sin\theta$ are positive or zero, and never both zero. So $N(\theta)>0$.

      **On $\left[\dfrac{\pi}{2}\,;\pi\right]$**, $N'(\theta)=-7\sin\theta+24\cos\theta$. Here $\sin\theta\geqslant0$ and $\cos\theta\leqslant0$, and they are never both zero. So $N'(\theta)<0$: ~N~ is strictly decreasing. It is continuous, with $N\left(\dfrac{\pi}{2}\right)=24>0$ and $N(\pi)=-7<0$. By the corollary of the intermediate value theorem, it is zero exactly once.

      **So the equation has a unique solution $\theta_0$ in $[0\,;\pi]$**, and $N(\theta)$ is positive before $\theta_0$, negative after it.

      We know that $\cos(\theta+\pi)=-\cos\theta$ and $\sin(\theta+\pi)=-\sin\theta$, so $N(\theta+\pi)=-N(\theta)$. On $[\pi\,;2\pi]$, the only solution is $\theta_0+\pi$. **The solutions in $[0\,;2\pi]$ are $\theta_0$ and $\theta_0+\pi$.**

      To calculate $\theta_0$, we replace $\cos\theta_0$ by $-\dfrac{24}{7}\sin\theta_0$ in $\cos^2\theta_0+\sin^2\theta_0=1$: $\dfrac{625}{49}\sin^2\theta_0=1$. The sine is positive on $[0\,;\pi]$, so $\sin\theta_0=\dfrac{7}{25}$ and $\cos\theta_0=-\dfrac{24}{25}$. The calculator gives $\theta_0\approx2.858$.
   b. We differentiate the product:

      $$\begin{align*} y'(t) &= -7\mathrm{e}^{-0.7t}\cos(2.4t) \\ &\ -24\mathrm{e}^{-0.7t}\sin(2.4t) \\ &= -\mathrm{e}^{-0.7t}N(2.4t) \end{align*}$$

      So $y'(t)$ has the opposite sign to $N(2.4t)$. As ~t~ runs through $[0\,;T]$, $2.4t$ runs through $[0\,;2\pi]$. The derivative is zero at $t_1=\dfrac{\theta_0}{2.4}\approx1.19$ and at $t_2=\dfrac{\theta_0+\pi}{2.4}\approx2.50$. By question 2) a), $N(2.4t)$ is positive before $t_1$, negative between $t_1$ and $t_2$, and positive after $t_2$.

      ```variation
      variable: t
      domain: 0, t_1, t_2, T

      sign: y'(t)
        0,t_1: -
        t_1: z
        t_1,t_2: +
        t_2: z
        t_2,T: -

      variation: y(t)
        0: 10, top
        t_1: -4.17, bottom
        t_2: 1.67, top
        T: 1.60, bottom
      ```

      The values are rounded to two decimal places. With $T\approx2.62$ and $\cos\theta_0=-0.96$:

      $$\begin{align*} y(t_1) &= -9.6\mathrm{e}^{-0.7t_1}\approx-4.17 \\ y(t_2) &= 9.6\mathrm{e}^{-0.7t_2}\approx1.67 \\ y(T) &= 10\mathrm{e}^{-0.7T}\approx1.60 \end{align*}$$

      Be careful: the maximum at $t_2$ is not on the orange curve. The curve of ~y~ touches it when $\cos(2.4t)=1$, so at ~T~, a little after $t_2$.

3. We have $2.4\times\dfrac{T}{2}=\pi$ and $0.7\times\dfrac{T}{2}=\dfrac{7}{10}\times\dfrac{5\pi}{12}=\dfrac{7\pi}{24}$. So:

   $$\begin{align*} y\left(t+\dfrac{T}{2}\right) &= 10\mathrm{e}^{-0.7t-\frac{7\pi}{24}}\cos(2.4t+\pi) \\ &= -\mathrm{e}^{-\frac{7\pi}{24}}\,y(t) \end{align*}$$

   **When $y(t)$ is not zero, the quotient is constant: it is $-\mathrm{e}^{-\frac{7\pi}{24}}\approx-0.400$.**

   The derivative satisfies the same relation. So it is zero at $t_1$, then every $\dfrac{T}{2}$ seconds, changing sign each time: the extrema are $\dfrac{T}{2}\approx1.31$ s apart. **From one extremum to the next, the displacement changes sign and its height is multiplied by about ~0.4~: it loses $60\,\%$.**

4. We have $1$ mm $=0.1$ cm. By question 1), $\left|y(t)\right|\leqslant10\mathrm{e}^{-0.7t}$. So it is enough that $10\mathrm{e}^{-0.7t}\leqslant0.1$:

   $$\begin{align*} \mathrm{e}^{-0.7t} &\leqslant 0.01 \\ -0.7t &\leqslant \ln(0.01) \\ t &\geqslant \dfrac{\ln(100)}{0.7} \end{align*}$$

   Now $\dfrac{\ln(100)}{0.7}\approx6.58$. **From ~6.6~ seconds onwards, the displacement stays below ~1~ mm.**
