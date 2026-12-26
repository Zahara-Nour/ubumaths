We calculate the volume of the same hill with horizontal slices, then with vertical slices: the first way gives $\pi$, the second gives $G^2$.

1.
   a. We have $x^2-(2x-1)=x^2-2x+1=(x-1)^2\geqslant0$, so **$x^2\geqslant2x-1$** for every real number $x$.

      Thus $-x^2\leqslant1-2x$. The exponential function is increasing, so $\mathrm{e}^{-x^2}\leqslant\mathrm{e}^{1-2x}$. These functions are continuous and $0\leqslant a$: we integrate.

      $$\begin{align*} \int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x &\leqslant \int_0^a \mathrm{e}^{1-2x}\,\mathrm{d}x \\ &= \left[-\dfrac{1}{2}\mathrm{e}^{1-2x}\right]_0^a \\ &= \dfrac{\mathrm{e}}{2}-\dfrac{1}{2}\mathrm{e}^{1-2a} \end{align*}$$

      Since $\mathrm{e}^{1-2a}>0$, **this integral is less than or equal to $\dfrac{\mathrm{e}}{2}$**.

   b. The function $a\mapsto\displaystyle\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x$ is the antiderivative of $x\mapsto\mathrm{e}^{-x^2}$ that is zero at $0$. Its derivative is strictly positive, so it is increasing on $[0\,;+\infty[$. It is bounded above by $\dfrac{\mathrm{e}}{2}$, which does not depend on $a$. **So it has a finite limit at $+\infty$.**

2.
   a. The area of a rectangle is its height multiplied by its width.

      ```python
      from math import exp

      def aire(n):
          largeur = 8 / n
          s = 0
          for k in range(n):
              x = -4 + k * largeur
              s = s + exp(-x ** 2) * largeur
          return s
      ```

   b. We obtain `aire(1000)` $\approx1.77245$, and its square is about $3.14159$. **We conjecture that $G^2=\pi$**, that is $G=\sqrt{\pi}$.

3.
   a. A point $(x\,;y\,;z)$ at height $z$ is in the hill when $z\leqslant\mathrm{e}^{-(x^2+y^2)}$. The function $\ln$ is strictly increasing, so this is equivalent to $\ln(z)\leqslant-(x^2+y^2)$, that is:

      $$x^2+y^2\leqslant-\ln(z)$$

      Since $0<z\leqslant1$, $-\ln(z)\geqslant0$. The number $x^2+y^2$ is the square of the distance between the point and the vertical axis: **the cross-section is a disc of radius $\sqrt{-\ln(z)}$** (a single point if $z=1$). Its area is:

      $$S(z)=\pi\left(\sqrt{-\ln(z)}\right)^2=-\pi\ln(z)$$

   b. On $]0\,;1]$, the derivative of $z\ln(z)-z$ is $\ln(z)+z\times\dfrac{1}{z}-1=\ln(z)$. **So it is an antiderivative of $\ln$.** Therefore:

      $$\begin{align*} \int_m^1 S(z)\,\mathrm{d}z &= -\pi\left[z\ln(z)-z\right]_m^1 \\ &= -\pi(-1-(m\ln(m)-m)) \\ &= \pi(1-m+m\ln(m)) \end{align*}$$

   c. As $m$ tends to $0$, $m\ln(m)$ is an indeterminate form, but it tends to $0$, because powers dominate the logarithm. So the integral tends to $\pi$: **the volume of the hill is $\pi$**.

4.
   a. We have $\mathrm{e}^{-(x^2+y^2)}=\mathrm{e}^{-y^2}\times\mathrm{e}^{-x^2}$, and $\mathrm{e}^{-y^2}$ does not depend on $x$. By linearity, for every $a\geqslant0$:

      $$\int_0^a \mathrm{e}^{-(x^2+y^2)}\,\mathrm{d}x=\mathrm{e}^{-y^2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x$$

      As $a$ tends to $+\infty$, the right-hand side tends to $\mathrm{e}^{-y^2}\times\dfrac{G}{2}$. The function is even: the total area is twice this limit. **The area of the cross-section is $\mathrm{e}^{-y^2}\times G$.**

   b. We add up the slices along the y-axis. The number $G$ does not depend on $y$, so the volume is:

      $$\int_{-\infty}^{+\infty} \mathrm{e}^{-y^2}\times G\,\mathrm{d}y=G\times\int_{-\infty}^{+\infty} \mathrm{e}^{-y^2}\,\mathrm{d}y$$

      The last integral is equal to $G$: only the name of the variable has changed. **The volume is $G\times G=G^2$.**

   c. Both calculations give the same volume, so $G^2=\pi$. Moreover, for every $x$ in $[0\,;1]$, $\mathrm{e}^{-x^2}\geqslant\mathrm{e}^{-1}$, so the area between $0$ and $1$ is at least $\mathrm{e}^{-1}$, and $G>0$. Thus:

      $$\int_{-\infty}^{+\infty} \mathrm{e}^{-x^2}\,\mathrm{d}x=\sqrt{\pi}$$

      **$G=\sqrt{\pi}\approx1.77245$**: this is the value conjectured in question 2).

5.
   a. We have $\dfrac{(\sqrt{2}x)^2}{2}=\dfrac{2x^2}{2}=x^2$, so **$g(\sqrt{2}x)=\mathrm{e}^{-x^2}$**. The total area under the curve of $g$ is $\sqrt{2}\times\sqrt{\pi}$:

      $$\int_{-\infty}^{+\infty} \mathrm{e}^{-\frac{x^2}{2}}\,\mathrm{d}x=\sqrt{2\pi}$$

      **We must multiply $g$ by $\dfrac{1}{\sqrt{2\pi}}$.** The bell curve used in probability is that of $x\mapsto\dfrac{1}{\sqrt{2\pi}}\mathrm{e}^{-\frac{x^2}{2}}$.

   b. We have $u'(x)=1$ and $v(x)=-\dfrac{1}{2}\mathrm{e}^{-x^2}$: differentiating $v$, we do obtain $-\dfrac{1}{2}\times(-2x)\mathrm{e}^{-x^2}=x\mathrm{e}^{-x^2}$. The functions $u$ and $v$ are differentiable, with continuous derivatives. So:

      $$\begin{align*} & \int_0^a x^2\mathrm{e}^{-x^2}\,\mathrm{d}x \\ &= \left[-\dfrac{x}{2}\mathrm{e}^{-x^2}\right]_0^a+\dfrac{1}{2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x \\ &= -\dfrac{a}{2}\mathrm{e}^{-a^2}+\dfrac{1}{2}\int_0^a \mathrm{e}^{-x^2}\,\mathrm{d}x \end{align*}$$

      For $a\geqslant1$, we have $a^2\geqslant a$, so $0\leqslant a\mathrm{e}^{-a^2}\leqslant a\mathrm{e}^{-a}$. The exponential dominates powers, so $a\mathrm{e}^{-a}$ tends to $0$ as $a$ tends to $+\infty$. By the squeeze theorem, $a\mathrm{e}^{-a^2}$ tends to $0$. So the integral on the left tends to $\dfrac{1}{2}\times\dfrac{\sqrt{\pi}}{2}$.

      The function $x\mapsto x^2\mathrm{e}^{-x^2}$ is continuous and even, so we double this limit:

      $$\int_{-\infty}^{+\infty} x^2\mathrm{e}^{-x^2}\,\mathrm{d}x=\dfrac{\sqrt{\pi}}{2}$$
