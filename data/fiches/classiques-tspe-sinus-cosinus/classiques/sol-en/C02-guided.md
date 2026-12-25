We look for the smallest space available during the turn: this is what limits the ladder.

1.
   a. The distance from ~C~ to the outer wall on which ~A~ rests is ~2.56~ m. In the right-angled triangle with hypotenuse $[AC]$, this distance is the side opposite ~\theta~: $\sin\theta=\dfrac{2.56}{AC}$, so $AC=\dfrac{2.56}{\sin\theta}$.

      The distance from ~C~ to the other outer wall is ~1.08~ m. The segment that measures it is parallel to the first wall: it also makes the angle ~\theta~ with $[CB]$. It is the side adjacent to ~\theta~ in the right-angled triangle with hypotenuse $[CB]$: $\cos\theta=\dfrac{1.08}{CB}$, so $CB=\dfrac{1.08}{\cos\theta}$.

      The point ~C~ is on $[AB]$, so **$L(\theta)=AC+CB=\dfrac{2.56}{\sin\theta}+\dfrac{1.08}{\cos\theta}$**.
   b. As ~\theta~ tends to ~0~, $\sin\theta$ tends to ~0~ while staying strictly positive, so $\dfrac{2.56}{\sin\theta}$ tends to $+\infty$. Moreover, $\dfrac{1.08}{\cos\theta}$ tends to ~1.08~. By addition, **$L(\theta)$ tends to $+\infty$**.

      As ~\theta~ tends to $\dfrac{\pi}{2}$, $\cos\theta$ tends to ~0~ while staying strictly positive, so $\dfrac{1.08}{\cos\theta}$ tends to $+\infty$. Moreover, $\dfrac{2.56}{\sin\theta}$ tends to ~2.56~. By addition, **$L(\theta)$ also tends to $+\infty$**.

2.
   a. We use the derivative of $\dfrac{1}{u}$, which is $-\dfrac{u'}{u^2}$:

      $$\begin{align*} L'(\theta) &= -\dfrac{2.56\cos\theta}{\sin^2\theta}+\dfrac{1.08\sin\theta}{\cos^2\theta} \\ &= \dfrac{-2.56\cos^3\theta+1.08\sin^3\theta}{\sin^2\theta\cos^2\theta} \\ &= \dfrac{N(\theta)}{\sin^2\theta\cos^2\theta} \end{align*}$$

   b. On $\left]0\,;\dfrac{\pi}{2}\right[$, the sine function is strictly increasing and positive. The cube function is strictly increasing, so $1.08\sin^3\theta$ is strictly increasing. The cosine function is strictly decreasing and positive, so $\cos^3\theta$ is strictly decreasing and $-2.56\cos^3\theta$ is strictly increasing. **The function ~N~ is a sum of two strictly increasing functions: it is strictly increasing.**
   c. We calculate $\left(\dfrac{3}{5}\right)^2+\left(\dfrac{4}{5}\right)^2=\dfrac{9+16}{25}=1$: the point is at the distance ~1~ from the origin, so **it is on the unit circle**. Its two coordinates are strictly positive: it is the point associated with an angle $\theta_0$ in $\left]0\,;\dfrac{\pi}{2}\right[$, with $\cos\theta_0=0.6$ and $\sin\theta_0=0.8$. So:

      $$\begin{align*} N(\theta_0) &= 1.08\times0.8^3-2.56\times0.6^3 \\ &= 0.55296-0.55296 \\ &= 0 \end{align*}$$

   d. The denominator $\sin^2\theta\cos^2\theta$ is strictly positive, so $L'(\theta)$ has the sign of $N(\theta)$. Since ~N~ is strictly increasing and $N(\theta_0)=0$, $N(\theta)$ is negative before $\theta_0$ and positive after it.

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

      The minimum is:

      $$L(\theta_0)=\dfrac{2.56}{0.8}+\dfrac{1.08}{0.6}=3.2+1.8=5$$

      **The minimum of ~L~ is exactly ~5~ metres.** The $\cos^{-1}$ key of the calculator gives **$\theta_0\approx0.927$ radian, about $53.1^\circ$**.

3.
   a. For a given angle ~\theta~, the space available between the two outer walls is $L(\theta)$. In this position, the ladder fits if its length is at most $L(\theta)$. **It has to fit for every angle**, not just for one. So a large value of $L(\theta)$ near ~0~ is of no use if there is not enough room a little further on: what matters is the minimum of ~L~, not its maximum.
   b. The ladder goes round if and only if $\ell\leqslant L(\theta)$ for every ~\theta~ in $\left]0\,;\dfrac{\pi}{2}\right[$, where $\ell$ is its length. This happens if and only if $\ell$ is less than or equal to the minimum of ~L~. **The longest ladder that goes round when held flat measures ~5~ metres.**

4.
   a. The ladder is the hypotenuse of a right-angled triangle. One side is vertical and measures ~2.40~ m; the other is the length seen from above. By Pythagoras' theorem, **this length is $\sqrt{\ell^2-2.4^2}$**.
   b. Seen from above, the tilted ladder turns like a flat ladder of length $\sqrt{\ell^2-2.4^2}$. It goes round if and only if this length is at most ~5~ m.

      For $\ell=5.50$: $\sqrt{30.25-5.76}=\sqrt{24.49}\approx4.95$. **The ~5.50~ m ladder goes round**, although it would get stuck if held flat.

      In general, since all the numbers are positive:

      $$\begin{align*} \sqrt{\ell^2-5.76} &\leqslant 5 \\ \ell^2 &\leqslant 30.76 \\ \ell &\leqslant \sqrt{30.76} \end{align*}$$

      Now $\sqrt{30.76}\approx5.546$. We round down, otherwise the ladder would be too long: **the maximum length is ~5.54~ m, to the nearest centimetre below**.

5.
   a. We have $\left(\dfrac{q}{r}\right)^2+\left(\dfrac{p}{r}\right)^2=\dfrac{q^2+p^2}{r^2}=1$: **the point is on the unit circle**. Its coordinates are strictly positive, so it is the point associated with an angle $\theta_1$ in $\left]0\,;\dfrac{\pi}{2}\right[$, with $\cos\theta_1=\dfrac{q}{r}$ and $\sin\theta_1=\dfrac{p}{r}$.

      The calculation in question 2) a) gives a derivative with the sign of $q^3\sin^3\theta-p^3\cos^3\theta$. For $\theta=\theta_1$:

      $$q^3\times\dfrac{p^3}{r^3}-p^3\times\dfrac{q^3}{r^3}=0$$

      **The angle $\theta_1$ does make the derivative of ~L~ equal to zero.**
   b. As in question 2), the derivative is negative before $\theta_1$ and positive after it: ~L~ has its minimum at $\theta_1$. This minimum is:

      $$\begin{align*} L(\theta_1) &= p^3\times\dfrac{r}{p}+q^3\times\dfrac{r}{q} \\ &= (p^2+q^2)r \\ &= r^2\times r=r^3 \end{align*}$$

      By question 3), **the longest ladder that goes round when held flat measures ~r^3~ metres**.

      If ~p=q~, then $r=p\sqrt{2}$ and $r^3=2\sqrt{2}\,p^3$. Moreover, $\cos\theta_1=\sin\theta_1=\dfrac{1}{\sqrt{2}}$, so $\theta_1=\dfrac{\pi}{4}$. **In two corridors of the same width, the longest ladder measures $2\sqrt{2}$ times this width**, about ~2.83~ times.
