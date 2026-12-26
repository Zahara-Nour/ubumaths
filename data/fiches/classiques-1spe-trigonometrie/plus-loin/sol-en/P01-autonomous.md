We trap $\sin x$ between two quantities by comparing areas, then a chord and an arc. The quotient $\dfrac{\sin x}{x}$ then approaches ~1~, and the derivative of the sine follows.

1. **Triangle $OIM$.** Its base is $OI=1$ and its height is $MH=\sin x$: its area is $\dfrac{\sin x}{2}$.

   **Sector $OIM$.** The disc has area $\pi$, for an angle of $2\pi$. By proportionality, the area of the sector is $\pi\times\dfrac{x}{2\pi}=\dfrac{x}{2}$.

   **Triangle $OIT$.** The lines $(HM)$ and $(IT)$ are perpendicular to $(OI)$, so they are parallel. By the intercept theorem, $\dfrac{OH}{OI}=\dfrac{HM}{IT}$, that is, $\cos x=\dfrac{\sin x}{IT}$. So $IT=\dfrac{\sin x}{\cos x}$, and the area of the triangle, right-angled at $I$, is $\dfrac{\sin x}{2\cos x}$.

   The triangle $OIM$ is contained in the sector. The points of the disc have an ~x~-coordinate less than or equal to ~1~, so the sector is contained in the triangle $OIT$. Doubling the areas:

   $$\sin x<x<\dfrac{\sin x}{\cos x}$$

   Since ~x>0~, the first inequality gives $\dfrac{\sin x}{x}<1$. Since $\cos x>0$, the second gives $x\cos x<\sin x$, so $\cos x<\dfrac{\sin x}{x}$. **So $\cos x<\dfrac{\sin x}{x}<1$.**

2. With $I(1\,;0)$ and $M(\cos x\,;\sin x)$:

   $$\begin{align*} IM^2 &= (\cos x-1)^2+\sin^2x \\ &= \cos^2x+\sin^2x-2\cos x+1 \\ &= 2-2\cos x \end{align*}$$

   The segment is shorter than the arc, whose length is ~x~ because the radius is ~1~. So $IM^2\leqslant x^2$, that is, $2-2\cos x\leqslant x^2$, and $\cos x\geqslant1-\dfrac{x^2}{2}$.

   By question 1), $1-\dfrac{x^2}{2}<\dfrac{\sin x}{x}<1$. Multiply by ~x>0~: $x-\dfrac{x^3}{2}<\sin x<x$, so:

   $$0<x-\sin x<\dfrac{x^3}{2}$$

   For ~x=0.1~, $\dfrac{x^3}{2}=0.0005$: the error is **less than ~0.0005~**.

3.
   a. Since $\sin0=0$, the rate of change between ~0~ and ~h~ is $\dfrac{\sin h}{h}$. For ~h~ positive and close to ~0~, it lies between $1-\dfrac{h^2}{2}$ and ~1~: it approaches ~1~. Moreover $\dfrac{\sin(-h)}{-h}=\dfrac{-\sin h}{-h}=\dfrac{\sin h}{h}$: the result is the same for negative ~h~. **The sine function is differentiable at ~0~, with derivative ~1~**, and the equation of the tangent is ~y=x~.

   b. For ~h~ in $\left]0\,;\dfrac{\pi}{2}\right[$, $-\dfrac{h^2}{2}\leqslant\cos h-1\leqslant0$. Divide by ~h>0~:

      $$-\dfrac{h}{2}\leqslant\dfrac{\cos h-1}{h}\leqslant0$$

      So the quotient approaches ~0~. Since $\cos(-h)=\cos h$, replacing ~h~ with ~-h~ changes it into its opposite: it also approaches ~0~ for negative ~h~.

      Let ~a~ be a real number and $h\neq0$. With the assumed formula:

      $$\begin{align*} &\dfrac{\sin(a+h)-\sin a}{h} \\ &=\dfrac{\sin a\cos h+\cos a\sin h-\sin a}{h} \\ &=\sin a\times\dfrac{\cos h-1}{h}+\cos a\times\dfrac{\sin h}{h} \end{align*}$$

      When ~h~ approaches ~0~, this number approaches $\sin a\times0+\cos a\times1=\cos a$. **The derivative of the sine function is the cosine function.**

      At $\dfrac{\pi}{3}$, the gradient is $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ and the ~y~-coordinate is $\dfrac{\sqrt{3}}{2}$. An equation of the tangent is:

      $$y=\dfrac{1}{2}\left(x-\dfrac{\pi}{3}\right)+\dfrac{\sqrt{3}}{2}$$

4.
   a. The length of an arc is the product of the radius and the angle in radians, so the angle is about $\dfrac{\ell}{D}$ radians. For the Moon, $\dfrac{3474}{384400}\approx0.0090$ rad. Multiply by $\dfrac{180}{\pi}$: we see the Moon at an angle of about **$0.52^\circ$**.

   b. The angle of ~x~ degrees measures $t=\dfrac{\pi x}{180}$ radians, so $s(x)=\sin t$ and, for $x\neq0$:

      $$\dfrac{s(x)}{x}=\dfrac{\pi}{180}\times\dfrac{\sin t}{t}$$

      When ~x~ approaches ~0~, so does ~t~, so this quotient approaches **$\dfrac{\pi}{180}$**, not ~1~. In degrees, this factor would appear in the derivative of the sine. In radians, it disappears: the derivative is simply the cosine.
