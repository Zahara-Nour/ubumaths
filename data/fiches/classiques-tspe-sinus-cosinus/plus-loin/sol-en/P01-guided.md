We study the tangent function on an interval of length $\pi$, and periodicity gives the rest. As it is strictly increasing on this interval, it lets us find an angle from a gradient.

1.
   a. $\tan(x)$ is not defined when $\cos(x)=0$, that is for $x=\dfrac{\pi}{2}+k\pi$, where $k$ is an integer.

      The values of sine and cosine give $\tan(0)=\dfrac{0}{1}=0$, then:

      $$\begin{align*} \tan\left(\dfrac{\pi}{6}\right) &= \dfrac{1}{2}\times\dfrac{2}{\sqrt{3}}=\dfrac{1}{\sqrt{3}} \\ \tan\left(\dfrac{\pi}{4}\right) &= 1 \\ \tan\left(\dfrac{\pi}{3}\right) &= \dfrac{\sqrt{3}}{2}\times\dfrac{2}{1}=\sqrt{3} \end{align*}$$

   b. If $\cos(x)\neq0$, then $\cos(-x)=\cos(x)\neq0$: the domain is symmetric about ~0~. Moreover:

      $$\tan(-x)=\dfrac{-\sin(x)}{\cos(x)}=-\tan(x)$$

      The tangent function is **odd**.

   c. We have $\cos(x+\pi)=-\cos(x)$ and $\sin(x+\pi)=-\sin(x)$. So $\cos(x+\pi)$ is non-zero whenever $\cos(x)$ is, and:

      $$\tan(x+\pi)=\dfrac{-\sin(x)}{-\cos(x)}=\tan(x)$$

      The tangent function is **periodic with period $\pi$**. Sine and cosine both change sign, but their quotient does not.

   d. We have $M(\cos(x)\,;\sin(x))$, and $T$ has x-coordinate ~1~, because the tangent at $I$ has equation ~x=1~. For the x-coordinates, $\overrightarrow{OT}=k\overrightarrow{OM}$ gives $1=k\cos(x)$, so $k=\dfrac{1}{\cos(x)}$. The y-coordinate of $T$ is then:

      $$k\sin(x)=\dfrac{\sin(x)}{\cos(x)}=\tan(x)$$

2.
   a. On this interval, $\cos(x)>0$: the function is the quotient of two differentiable functions, and the denominator is never zero. So it is differentiable, and:

      $$\begin{align*} \tan'(x) &= \dfrac{\cos(x)\cos(x)-\sin(x)(-\sin(x))}{\cos^2(x)} \\ &= \dfrac{\cos^2(x)+\sin^2(x)}{\cos^2(x)} \end{align*}$$

      As $\cos^2(x)+\sin^2(x)=1$, we get $\tan'(x)=\dfrac{1}{\cos^2(x)}$. Splitting the fraction in two, we also get $\tan'(x)=1+\dfrac{\sin^2(x)}{\cos^2(x)}=1+\tan^2(x)$.

   b. For every ~x~ in the interval, $1+\tan^2(x)\geqslant1>0$. The tangent function is **strictly increasing** on $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$.

   c. As ~x~ tends to $\dfrac{\pi}{2}$ from below, $\sin(x)$ tends to ~1~ and $\cos(x)$ tends to ~0~ while staying strictly positive. By quotient, $\tan(x)$ tends to $+\infty$. The function is odd, so it tends to $-\infty$ at $-\dfrac{\pi}{2}$.

      The lines with equations $x=\dfrac{\pi}{2}$ and $x=-\dfrac{\pi}{2}$ are **vertical asymptotes** of the curve.

      ```variation
      variable: x
      domain: -\frac{\pi}{2}, \frac{\pi}{2}

      sign: \tan'(x)
        -\frac{\pi}{2}: ||
        -\frac{\pi}{2},\frac{\pi}{2}: +
        \frac{\pi}{2}: ||

      variation: \tan(x)
        -\frac{\pi}{2}: ||, right, -inf, bottom
        \frac{\pi}{2}: ||, left, +inf, top
      ```

   d. As $\dfrac{3\pi}{4}=-\dfrac{\pi}{4}+\pi$, we have $\tan\left(\dfrac{3\pi}{4}\right)=\tan\left(-\dfrac{\pi}{4}\right)=-1$. Now $\dfrac{\pi}{4}<\dfrac{3\pi}{4}$ and yet $\tan\left(\dfrac{\pi}{4}\right)=1>-1$: the function is **not increasing** on its domain.

      The sign of the derivative gives the direction of variation **on an interval**. The domain is not an interval: it is cut at $\dfrac{\pi}{2}$, where the function starts again from $-\infty$.

      ```courbe
      x: -pi/2 ; 3*pi/2
      y: -6 ; 6
      grille: pi/2 ; 1
      f(x) = tan(x)   bleu
      d(x) = x   orange pointillé
      asymptotes: x=pi/2
      taille: moyenne
      description: The curve of the tangent function over two periods, on either side of the vertical asymptote with equation x = π/2, and the dashed line with equation y = x. The line touches the curve at 0 and meets it only once between π/2 and 3π/2.
      ```

      The dashed line, with equation ~y=x~, will be used in questions 3) and 6).

3.
   a. The function $1+\tan^2(x)$ has the form ~1+u^2~, whose derivative is $2uu'$:

      $$\begin{align*} \tan''(x) &= 2\tan(x)\times\tan'(x) \\ &= 2\tan(x)\left(1+\tan^2(x)\right) \end{align*}$$

   b. As $1+\tan^2(x)>0$, the second derivative has the sign of $\tan(x)$. The tangent function is strictly increasing and is zero at ~0~: $\tan(x)$ is negative before ~0~ and positive after.

      The function is **concave** on $\left]-\dfrac{\pi}{2}\,;0\right]$ and **convex** on $\left[0\,;\dfrac{\pi}{2}\right[$. Its second derivative is zero and changes sign at ~0~: the origin is a **point of inflexion**. As $\tan(0)=0$ and $\tan'(0)=1$, the tangent at this point has equation **~y=x~**.

   c. On $\left[0\,;\dfrac{\pi}{2}\right[$, the function is convex: its curve is above its tangents, so above the line with equation ~y=x~. Hence **$\tan(x)\geqslant x$**.

4.
   a. On $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, the tangent function is continuous, since it is differentiable, and strictly increasing. Its limits at the ends are $-\infty$ and $+\infty$, and ~m~ lies between them. By the corollary of the intermediate value theorem, the equation $\tan(x)=m$ has **a unique solution** in this interval.

   b. The function has period $\pi$. In each interval obtained by shifting the first one by $k\pi$, there is therefore a unique solution, which is $\alpha+k\pi$. These intervals contain all the real numbers where the tangent is defined. The solutions are **the real numbers $\alpha+k\pi$**, where $k$ is an integer.

   c. We look for $\alpha$ in $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$ such that $\tan(\alpha)=\dfrac{1}{\sqrt{3}}$. By question 1) a), **$\alpha=\dfrac{\pi}{6}$**, that is $30^\circ$.

   d. The gradient is $\dfrac{10}{100}=0.1$. The $\tan^{-1}$ key gives $\alpha\approx0.0997$ rad. We multiply by $\dfrac{180}{\pi}$: the road makes an angle of about **$5.7^\circ$** with the horizontal.

5.
   a. One turn, or $2\pi$ radians, takes ~12~ s: the beam turns by $\dfrac{2\pi}{12}=\dfrac{\pi}{6}$ radian per second. At time ~t~, it has turned by $\dfrac{\pi t}{6}$.

      The lighthouse, the point $P$ and the spot form a triangle right-angled at $P$. The side adjacent to this angle measures ~100~ m and the opposite side measures ~d(t)~, so $\dfrac{d(t)}{100}=\tan\left(\dfrac{\pi t}{6}\right)$ and:

      $$d(t)=100\tan\left(\dfrac{\pi t}{6}\right)$$

      For ~t=0~, the triangle is flat, and the formula does give ~d(0)=0~.

   b. We differentiate a composite function; the derivative of $\dfrac{\pi t}{6}$ is $\dfrac{\pi}{6}$:

      $$d'(t)=\dfrac{100\pi}{6}\left(1+\tan^2\left(\dfrac{\pi t}{6}\right)\right)$$

      - At time ~0~: $d'(0)=\dfrac{100\pi}{6}\approx52.4$ m/s.
      - At time ~2~: $\tan^2\left(\dfrac{\pi}{3}\right)=3$, so $d'(2)=\dfrac{100\pi}{6}\times4\approx209.4$ m/s.

      The speed has been **multiplied by ~4~**, although the beam always turns at the same rate.

   c. As ~t~ tends to ~3~, $\dfrac{\pi t}{6}$ tends to $\dfrac{\pi}{2}$ from below. By composition, ~d(t)~ tends to **$+\infty$**. After ~3~ s, the beam has made a quarter turn: it is parallel to the wall and no longer lights it.

6.
   a. On this interval, cosine is never zero. The function ~v~ is differentiable and $v'(x)=1+\tan^2(x)-1=\tan^2(x)$. This derivative is positive or zero, and is zero only when $\tan(x)=0$, that is at $\pi$. So ~v~ is **strictly increasing**.

   b. As $\tan(x)=\tan(x-\pi)$, and as $x-\pi$ is in $\left]-\dfrac{\pi}{2}\,;\dfrac{\pi}{2}\right[$, question 2) c) gives the limit of $\tan(x)$: $-\infty$ at $\dfrac{\pi}{2}$ and $+\infty$ at $\dfrac{3\pi}{2}$. Meanwhile, ~-x~ has a finite limit. By sum, ~v(x)~ tends to **$-\infty$** at $\dfrac{\pi}{2}$ and to **$+\infty$** at $\dfrac{3\pi}{2}$.

   c. The function ~v~ is continuous and strictly increasing, and ~0~ lies between its limits. By the corollary of the intermediate value theorem, the equation ~v(x)=0~, that is $\tan(x)=x$, has a unique solution. The calculator, in radians, gives $v(4.493)<0$ and $v(4.494)>0$: the solution is about **$4.493$**. It is the x-coordinate of the point where the line with equation ~y=x~ meets the second branch of the curve.
