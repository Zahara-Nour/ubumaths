We look for the smallest space available during the turn: this is what limits the ladder.

1. The distance from ~C~ to the outer wall on which ~A~ rests is ~2.56~ m. In the right-angled triangle with hypotenuse $[AC]$, it is the side opposite ~\theta~, so $\sin\theta=\dfrac{2.56}{AC}$.

   The distance from ~C~ to the other outer wall is ~1.08~ m, measured parallel to the first wall. In the right-angled triangle with hypotenuse $[CB]$, it is the side adjacent to ~\theta~, so $\cos\theta=\dfrac{1.08}{CB}$.

   The point ~C~ is on $[AB]$, so ~AB=AC+CB~:

   $$L(\theta)=\dfrac{2.56}{\sin\theta}+\dfrac{1.08}{\cos\theta}$$

2. We differentiate ~L~ using the derivative of $\dfrac{1}{u}$, which is $-\dfrac{u'}{u^2}$:

   $$\begin{align*} L'(\theta) &= -\dfrac{2.56\cos\theta}{\sin^2\theta}+\dfrac{1.08\sin\theta}{\cos^2\theta} \\ &= \dfrac{1.08\sin^3\theta-2.56\cos^3\theta}{\sin^2\theta\cos^2\theta} \end{align*}$$

   The denominator is strictly positive, so $L'(\theta)$ has the sign of $N(\theta)=1.08\sin^3\theta-2.56\cos^3\theta$.

   On $\left]0\,;\dfrac{\pi}{2}\right[$, the sine function is positive and strictly increasing, so $\sin^3\theta$ is strictly increasing. The cosine function is positive and strictly decreasing, so $-\cos^3\theta$ is strictly increasing. By addition, ~N~ is strictly increasing.

   By definition, $\cos\theta_0=0.6$ and $\sin\theta_0=0.8$. So:

   $$\begin{align*} N(\theta_0) &= 1.08\times0.512-2.56\times0.216 \\ &= 0.55296-0.55296=0 \end{align*}$$

   Hence $L'(\theta)$ is negative before $\theta_0$ and positive after it.

   ```variation
   variable: \theta
   domain: 0, \theta_0, \pi/2

   sign: L'(\theta)
     0: ||
     0,\theta_0: -
     \theta_0: z
     \theta_0,\pi/2: +
     \pi/2: ||

   variation: L(\theta)
     0: ||, right, +inf, top
     \theta_0: 5, bottom
     \pi/2: ||, left, +inf, top
   ```

   At each end of the interval, one of the two denominators, $\sin\theta$ or $\cos\theta$, tends to ~0~ while staying strictly positive, so $L(\theta)$ tends to $+\infty$. **The function ~L~ reaches its minimum at $\theta_0$**, and:

   $$L(\theta_0)=\dfrac{2.56}{0.8}+\dfrac{1.08}{0.6}=3.2+1.8=5$$

   **This minimum is ~5~ metres**, for an angle of about ~0.927~ radian, that is $53.1^\circ$.

3. For a given angle ~\theta~, the space available is $L(\theta)$. The ladder, of length $\ell$, has to fit for **every** angle: it goes round if and only if $\ell\leqslant L(\theta)$ for every ~\theta~ in $\left]0\,;\dfrac{\pi}{2}\right[$. So what matters is the minimum of ~L~. **The longest ladder that goes round when held flat measures ~5~ metres.**

4. The tilted ladder is the hypotenuse of a right-angled triangle with a vertical side of ~2.40~ m. Seen from above, by Pythagoras' theorem, its length is $\sqrt{\ell^2-2.4^2}$. It turns like a flat ladder of this length, so it goes round if and only if $\sqrt{\ell^2-5.76}\leqslant5$.

   For $\ell=5.50$: $\sqrt{30.25-5.76}=\sqrt{24.49}\approx4.95$. **The ~5.50~ m ladder goes round**, although it would get stuck if held flat.

   Since all the numbers are positive, the condition becomes $\ell^2\leqslant30.76$, that is $\ell\leqslant\sqrt{30.76}$. Now $\sqrt{30.76}\approx5.546$. We round down, otherwise the ladder would be too long: **the maximum length is ~5.54~ m, to the nearest centimetre below**.
