The exponential sets the height of the oscillations, the cosine sets their rhythm. We study the height first, then the variations.

1.
   a. For every $t\geqslant0$, $-1\leqslant\cos(2.4t)\leqslant1$. We multiply by $10\mathrm{e}^{-0.7t}$, which is strictly positive: **$-10\mathrm{e}^{-0.7t}\leqslant y(t)\leqslant10\mathrm{e}^{-0.7t}$**.

      As ~t~ tends to $+\infty$, $-0.7t$ tends to $-\infty$, so $\mathrm{e}^{-0.7t}$ tends to ~0~. Both bounds tend to ~0~. By the squeeze theorem:

      $$\lim\limits_{t \to +\infty} y(t)=0$$

      The body returns towards its equilibrium position.
   b. Since $10\mathrm{e}^{-0.7t}$ is not zero, the equality is equivalent to $\cos(2.4t)=1$, that is $2.4t=2n\pi$, where ~n~ is a natural number because $t\geqslant0$. So:

      $$t=\dfrac{2n\pi}{2.4}=n\times\dfrac{5\pi}{6}=nT$$

      **The curve of ~y~ meets that of $t\mapsto10\mathrm{e}^{-0.7t}$ at times ~0~, ~T~, ~2T~, and so on**, with $T\approx2.62$ s.
   c. We have $2.4T=2\pi$, so $\cos(2.4(t+T))=\cos(2.4t+2\pi)=\cos(2.4t)$. Hence:

      $$\begin{align*} y(t+T) &= 10\mathrm{e}^{-0.7(t+T)}\cos(2.4t) \\ &= \mathrm{e}^{-0.7T}\times10\mathrm{e}^{-0.7t}\cos(2.4t) \\ &= \mathrm{e}^{-0.7T}y(t) \end{align*}$$

      **$\mathrm{e}^{-0.7T}\approx0.160$.** Every ~T~ seconds, the displacement is multiplied by about ~0.16~. **The function ~y~ is not periodic**: $y(0)=10$, and $y(t)$ tends to ~0~, whereas a periodic function would keep coming back to the value ~10~.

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
   a. We differentiate the product of $u(t)=10\mathrm{e}^{-0.7t}$ and $v(t)=\cos(2.4t)$, with $u'(t)=-7\mathrm{e}^{-0.7t}$ and $v'(t)=-2.4\sin(2.4t)$:

      $$\begin{align*} y'(t) &= -7\mathrm{e}^{-0.7t}\cos(2.4t) \\ &\ -24\mathrm{e}^{-0.7t}\sin(2.4t) \end{align*}$$

      We take out the factor $-\mathrm{e}^{-0.7t}$:

      $$y'(t)=-\mathrm{e}^{-0.7t}\,(7\cos(2.4t)+24\sin(2.4t))$$
   b. **On $\left[0\,;\dfrac{\pi}{2}\right]$**, $\cos\theta$ and $\sin\theta$ are positive or zero, and never both zero. So $N(\theta)>0$.

      **On $\left[\dfrac{\pi}{2}\,;\pi\right]$**, $N'(\theta)=-7\sin\theta+24\cos\theta$. Here $\sin\theta\geqslant0$ and $\cos\theta\leqslant0$, and they are never both zero. So $N'(\theta)<0$: ~N~ is strictly decreasing. It is continuous, with $N\left(\dfrac{\pi}{2}\right)=24>0$ and $N(\pi)=-7<0$. By the corollary of the intermediate value theorem, it is zero exactly once on this interval.

      **So on $[0\,;\pi]$, ~N~ is zero exactly once, at $\theta_0$. $N(\theta)$ is strictly positive before $\theta_0$ and strictly negative after it.**
   c. The equality $N(\theta_0)=0$ gives $\cos\theta_0=-\dfrac{24}{7}\sin\theta_0$. We substitute into $\cos^2\theta_0+\sin^2\theta_0=1$:

      $$\begin{align*} \left(\dfrac{576}{49}+1\right)\sin^2\theta_0 &= 1 \\ \sin^2\theta_0 &= \dfrac{49}{625} \end{align*}$$

      Since $\theta_0$ is in $[0\,;\pi]$, its sine is positive: **$\sin\theta_0=\dfrac{7}{25}$**. So $\cos\theta_0=-\dfrac{24}{7}\times\dfrac{7}{25}$, that is **$\cos\theta_0=-\dfrac{24}{25}$**. The $\cos^{-1}$ key of the calculator, in radians, gives **$\theta_0\approx2.858$**.

3.
   a. We know that $\cos(\theta+\pi)=-\cos\theta$ and $\sin(\theta+\pi)=-\sin\theta$, so **$N(\theta+\pi)=-N(\theta)$**. So on $[\pi\,;2\pi]$, ~N~ is zero exactly once, at $\theta_0+\pi$: it is negative before and positive after.

      As ~t~ runs through $[0\,;T]$, $\theta=2.4t$ runs through $[0\,;2\pi]$. The exponential is never zero, so $y'(t)=0$ is equivalent to $N(2.4t)=0$, that is $2.4t=\theta_0$ or $2.4t=\theta_0+\pi$. Now $\dfrac{\pi}{2.4}=\dfrac{5\pi}{12}=\dfrac{T}{2}$. **The two solutions are $t_1=\dfrac{\theta_0}{2.4}$ and $t_2=t_1+\dfrac{T}{2}$.** We find $t_1\approx1.19$ and $t_2\approx2.50$.
   b. The number $y'(t)$ has the opposite sign to $N(2.4t)$.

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

      The values are rounded to two decimal places: $t_1\approx1.19$, $t_2\approx2.50$ and $T\approx2.62$. Since $\cos\theta_0=-0.96$:

      $$\begin{align*} y_1 &= y(t_1)=-9.6\mathrm{e}^{-0.7t_1}\approx-4.17 \\ y_2 &= y(t_2)=9.6\mathrm{e}^{-0.7t_2}\approx1.67 \\ y(T) &= 10\mathrm{e}^{-0.7T}\approx1.60 \end{align*}$$

   c. **No.** By question 1) b), the two curves meet at ~t=0~ then at ~t=T~, but not at $t_2$, which is strictly between ~0~ and ~T~. The maximum is reached a little earlier: ~2.50~ s instead of ~2.62~ s. Indeed, $y'(T)=-7\mathrm{e}^{-0.7T}$ is not zero. It is also the gradient of the curve of $t\mapsto10\mathrm{e}^{-0.7t}$ at ~T~: **the two curves have the same tangent there, and it is not horizontal**.

4.
   a. We have $2.4\times\dfrac{T}{2}=\pi$ and $0.7\times\dfrac{T}{2}=\dfrac{7}{10}\times\dfrac{5\pi}{12}=\dfrac{7\pi}{24}$. So:

      $$\begin{align*} y\left(t+\dfrac{T}{2}\right) &= 10\mathrm{e}^{-0.7t-\frac{7\pi}{24}}\cos(2.4t+\pi) \\ &= -q\times10\mathrm{e}^{-0.7t}\cos(2.4t) \\ &= -q\,y(t) \end{align*}$$

      **$q\approx0.400$.** The extrema are $\dfrac{T}{2}\approx1.31$ s apart. Each time, the displacement changes sign and **its height is multiplied by about ~0.4~: it loses $60\,\%$**. So the third extremum is about ~-0.67~ cm.
   b. We have $1$ mm $=0.1$ cm. By question 1) a), $\left|y(t)\right|\leqslant10\mathrm{e}^{-0.7t}$. So it is enough that $10\mathrm{e}^{-0.7t}\leqslant0.1$:

      $$\begin{align*} \mathrm{e}^{-0.7t} &\leqslant 0.01 \\ -0.7t &\leqslant \ln(0.01) \\ t &\geqslant \dfrac{\ln(100)}{0.7} \end{align*}$$

      Now $\dfrac{\ln(100)}{0.7}\approx6.58$. **From ~6.6~ seconds onwards, the displacement stays below ~1~ mm.**

5.
   a. Between ~0~ and $t_1$, ~y~ decreases from ~10~ to $y_1$, which is negative: the distance is **$10-y_1=10+\left|y_1\right|$**, about ~14.2~ cm. Between $t_1$ and $t_2$, ~y~ increases from $y_1$ to $y_2$, which have opposite signs: the distance is **$\left|y_1\right|+\left|y_2\right|$**, about ~5.8~ cm.
   b. Two successive extrema have opposite signs, so the distance between two extrema is the sum of their absolute values. Up to the ~n~-th, the distance travelled is:

      $$10+\left|y_1\right|+(\left|y_1\right|+\left|y_2\right|)+\ldots+(\left|y_{n-1}\right|+\left|y_n\right|)$$

      Each absolute value appears twice, except the last one. Moreover, the sequence $(\left|y_n\right|)$ is geometric with common ratio ~q~, so $\left|y_n\right|=q^{n-1}\left|y_1\right|$. So the distance is indeed:

      $$10+2\left|y_1\right|\left(1+q+\ldots+q^{n-2}\right)+q^{n-1}\left|y_1\right|$$

      The sum in brackets is equal to $\dfrac{1-q^{n-1}}{1-q}$. Since $0<q<1$, $q^{n-1}$ tends to ~0~ as ~n~ tends to $+\infty$. So the distance tends to:

      $$10+\dfrac{2\left|y_1\right|}{1-q}\approx23.9$$

      **The body travels about ~23.9~ cm in total.** According to the formula, it oscillates infinitely many times, and yet the total distance is finite.

6. We start from question 2) a):

   $$y'(t)=\mathrm{e}^{-0.7t}\,(-7\cos(2.4t)-24\sin(2.4t))$$

   We differentiate this product. To keep things short, let $C=\cos(2.4t)$ and $S=\sin(2.4t)$. The derivative of ~C~ is $-2.4S$, that of ~S~ is $2.4C$:

   $$\begin{align*} y''(t) &= \mathrm{e}^{-0.7t}(4.9C+16.8S) \\ &\ +\mathrm{e}^{-0.7t}(16.8S-57.6C) \\ &= \mathrm{e}^{-0.7t}(-52.7C+33.6S) \end{align*}$$

   Moreover:

   $$\begin{align*} 1.4y'(t) &= \mathrm{e}^{-0.7t}(-9.8C-33.6S) \\ 6.25y(t) &= \mathrm{e}^{-0.7t}\times62.5C \end{align*}$$

   We add. The coefficient of ~C~ is $-52.7-9.8+62.5=0$ and that of ~S~ is $33.6-33.6=0$. **So $y''(t)+1.4y'(t)+6.25y(t)=0$ for every $t\geqslant0$.**
