We study the tangent function on an interval of length $\pi$, and periodicity gives the rest. As it is strictly increasing on this interval, it lets us find an angle from a gradient.

1.
   a. $\tan(x)$ is defined when $\cos(x)\neq0$, that is for every real number ~x~ **other than the numbers $\dfrac{\pi}{2}+k\pi$**, where $k$ is an integer.

      As $\cos(-x)=\cos(x)$ and $\cos(x+\pi)=-\cos(x)$, if $\tan(x)$ is defined, so are $\tan(-x)$ and $\tan(x+\pi)$. Moreover:

      $$\begin{align*} \tan(-x) &= \dfrac{-\sin(x)}{\cos(x)}=-\tan(x) \\ \tan(x+\pi) &= \dfrac{-\sin(x)}{-\cos(x)}=\tan(x) \end{align*}$$

      The tangent function is **odd** and **periodic with period $\pi$**.

   b. **The derivative.** On this interval, $\cos(x)>0$: the function is the quotient of two differentiable functions, and the denominator is never zero. It is differentiable, and:

      $$\begin{align*} \tan'(x) &= \dfrac{\cos(x)\cos(x)-\sin(x)(-\sin(x))}{\cos^2(x)} \\ &= \dfrac{\cos^2(x)+\sin^2(x)}{\cos^2(x)} \\ &= 1+\tan^2(x) \end{align*}$$

      This derivative is strictly positive: the function is **strictly increasing** on $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.

      **The limits.** As ~x~ tends to $\dfrac{\pi}{2}$ from below, $\sin(x)$ tends to ~1~ and $\cos(x)$ tends to ~0~ while staying strictly positive. By quotient, $\tan(x)$ tends to **$+\infty$**. As the function is odd, its limit at $-\dfrac{\pi}{2}$ is **$-\infty$**. The lines with equations $x=\dfrac{\pi}{2}$ and $x=-\dfrac{\pi}{2}$ are asymptotes of the curve.

      **On its domain**, the function is **not increasing**: $\dfrac{\pi}{4}<\dfrac{3\pi}{4}$, but $\tan\left(\dfrac{\pi}{4}\right)=1$ and $\tan\left(\dfrac{3\pi}{4}\right)=\tan\left(-\dfrac{\pi}{4}\right)=-1$. The sign of the derivative gives the direction of variation only on an interval.

      ```courbe
      x: -pi/2 ; 3*pi/2
      y: -6 ; 6
      grille: pi/2 ; 1
      f(x) = tan(x)   bleu
      d(x) = x   orange pointillé
      asymptotes: x=pi/2
      taille: moyenne
      description: The curve of the tangent function over two periods, on either side of the vertical asymptote with equation x = π/2, and the dashed line with equation y = x, tangent to the curve at 0.
      ```

      The dashed line, with equation ~y=x~, will be used in question c).

   c. The derivative of $1+\tan^2(x)$ has the form $2uu'$:

      $$\tan''(x)=2\tan(x)\left(1+\tan^2(x)\right)$$

      It has the sign of $\tan(x)$, so it is negative before ~0~ and positive after. The function is **concave** on $\left]-\dfrac{\pi}{2}\,;0\right]$ and **convex** on $\left[0\,;\dfrac{\pi}{2}\right[$; the origin is a point of inflexion.

      The tangent to the curve at this point has equation ~y=x~, because $\tan(0)=0$ and $\tan'(0)=1$. On $\left[0\,;\dfrac{\pi}{2}\right[$, the function is convex, so its curve is above this tangent: **$\tan(x)\geqslant x$**.

2.
   a. On $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, the function is continuous, since it is differentiable, and strictly increasing, with limits $-\infty$ and $+\infty$. By the corollary of the intermediate value theorem, the equation $\tan(x)=m$ has **a unique solution** $\alpha$ there.

      The function has period $\pi$: in each interval obtained by shifting the first one by $k\pi$, the unique solution is $\alpha+k\pi$. The solutions in $\mathbb{R}$ are **the real numbers $\alpha+k\pi$**, where $k$ is an integer.

   b. In the right-angled triangle formed by the road and the horizontal, the side opposite the required angle measures ~10~ m and the adjacent side ~100~ m. The angle $\alpha$ satisfies $\tan(\alpha)=\dfrac{10}{100}=0.1$. The calculator gives $\alpha\approx0.0997$ rad, or about **$5.7^\circ$**.

3. **The position.** The beam turns by $2\pi$ radians in ~12~ s, so by $\dfrac{\pi}{6}$ radian per second. At time ~t~, it has turned by $\dfrac{\pi t}{6}$. The lighthouse, the closest point of the wall and the spot form a triangle right-angled at this point. The adjacent side measures ~100~ m. The distance ~d(t)~, in metres, between the spot and the closest point is therefore:

   $$d(t)=100\tan\left(\dfrac{\pi t}{6}\right)$$

   **The speed.** We differentiate a composite function:

   $$d'(t)=\dfrac{100\pi}{6}\left(1+\tan^2\left(\dfrac{\pi t}{6}\right)\right)$$

   At time ~0~, $d'(0)=\dfrac{100\pi}{6}\approx52.4$ m/s. At time ~2~, $\tan^2\left(\dfrac{\pi}{3}\right)=3$, so $d'(2)=4\times\dfrac{100\pi}{6}\approx209.4$ m/s. The speed is **exactly four times greater**.

   **As ~t~ tends to ~3~**, $\dfrac{\pi t}{6}$ tends to $\dfrac{\pi}{2}$ from below. By composition, ~d(t)~ tends to **$+\infty$**: the spot moves away without limit. At time ~3~, the beam is parallel to the wall and no longer lights it.
