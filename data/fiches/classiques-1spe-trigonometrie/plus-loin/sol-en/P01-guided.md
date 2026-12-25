We trap $\sin x$ between two quantities by comparing areas, then a chord and an arc. The quotient $\dfrac{\sin x}{x}$ then approaches ~1~, and the derivative of the sine follows.

1. In radians, the calculator gives approximately ~0.958851~ for ~x=0.5~, ~0.998334~ for ~x=0.1~ and ~0.999983~ for ~x=0.01~. The quotient seems to approach **~1~**.

2.
   a. In the triangle $OIM$, the base $[OI]$ has length ~1~ and the height from $M$ is $MH=\sin x$. So the area is $\dfrac{1\times\sin x}{2}=\dfrac{\sin x}{2}$.

   b. The disc of radius ~1~ has area $\pi$. By proportionality, the area of the sector of angle ~x~ is $\pi\times\dfrac{x}{2\pi}=\dfrac{x}{2}$.

   c. The points $H$ and $M$ have the same ~x~-coordinate, and so do $I$ and $T$: the lines $(HM)$ and $(IT)$ are both perpendicular to $(OI)$, so they are parallel. By the intercept theorem in the triangle $OIT$:

      $$\dfrac{OH}{OI}=\dfrac{HM}{IT}\text{, that is }\dfrac{\cos x}{1}=\dfrac{\sin x}{IT}$$

      So $IT=\dfrac{\sin x}{\cos x}$. The triangle $OIT$ is right-angled at $I$: its area is $\dfrac{OI\times IT}{2}=\dfrac{\sin x}{2\cos x}$.

   d. The triangle $OIM$ is contained in the sector. All the points of the disc have an ~x~-coordinate less than or equal to ~1~, so the sector is contained in the triangle $OIT$. Hence:

      $$\dfrac{\sin x}{2}<\dfrac{x}{2}<\dfrac{\sin x}{2\cos x}$$

      Multiply by ~2~: $\sin x<x<\dfrac{\sin x}{\cos x}$. Since ~x>0~, the first inequality gives $\dfrac{\sin x}{x}<1$. Since $\cos x>0$, the second gives $x\cos x<\sin x$, so $\cos x<\dfrac{\sin x}{x}$. **The double inequality is proved.**

3.
   a. With $I(1\,;0)$ and $M(\cos x\,;\sin x)$:

      $$\begin{align*} IM^2 &= (\cos x-1)^2+\sin^2x \\ &= \cos^2x+\sin^2x-2\cos x+1 \\ &= 2-2\cos x \end{align*}$$

      The radius is ~1~, so the arc has length ~x~ and $IM\leqslant x$. Both numbers are positive, so $IM^2\leqslant x^2$, that is, $2-2\cos x\leqslant x^2$. We obtain $\cos x\geqslant1-\dfrac{x^2}{2}$.

   b. We have $1-\dfrac{x^2}{2}\leqslant\cos x<\dfrac{\sin x}{x}<1$, which gives the first double inequality. Multiply by ~x~, which is positive: $x-\dfrac{x^3}{2}<\sin x<x$. So:

      $$0<x-\sin x<\dfrac{x^3}{2}$$

      For ~x=0.1~, $\dfrac{x^3}{2}=0.0005$: replacing $\sin0.1$ with ~0.1~ gives an error of **less than ~0.0005~**.

   c. When ~x~ approaches ~0~, $1-\dfrac{x^2}{2}$ approaches ~1~. The quotient lies between this number and ~1~, so it approaches **~1~**. Since $\sin(-x)=-\sin x$:

      $$\dfrac{\sin(-x)}{-x}=\dfrac{-\sin x}{-x}=\dfrac{\sin x}{x}$$

      The quotient is the same for ~x~ and for ~-x~: it also approaches ~1~ when ~x~ is negative.

4.
   a. Since $\sin0=0$, the rate of change of the sine function between ~0~ and ~h~ is $\dfrac{\sin h-\sin0}{h}=\dfrac{\sin h}{h}$. By question 3) c), it approaches ~1~ when ~h~ approaches ~0~. **The sine function is differentiable at ~0~, with derivative ~1~.** The equation of the tangent is ~y=x~.

   b. For ~h~ in $\left]0\,;\dfrac{\pi}{2}\right[$, $1-\dfrac{h^2}{2}\leqslant\cos h\leqslant1$, so $-\dfrac{h^2}{2}\leqslant\cos h-1\leqslant0$. Divide by ~h>0~:

      $$-\dfrac{h}{2}\leqslant\dfrac{\cos h-1}{h}\leqslant0$$

      Since $\cos(-h)=\cos h$, replacing ~h~ with ~-h~ changes the quotient into its opposite, which lies between ~0~ and $\dfrac{h}{2}$. In both cases, the quotient approaches **~0~** when ~h~ approaches ~0~.

5.
   a. On one side, $\sin\left(\dfrac{\pi}{6}+\dfrac{\pi}{3}\right)=\sin\dfrac{\pi}{2}=1$. On the other:

      $$\begin{align*} &\sin\dfrac{\pi}{6}\cos\dfrac{\pi}{3}+\cos\dfrac{\pi}{6}\sin\dfrac{\pi}{3} \\ &=\dfrac{1}{2}\times\dfrac{1}{2}+\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{3}}{2} \\ &=\dfrac{1}{4}+\dfrac{3}{4}=1 \end{align*}$$

   b. Replace $\sin(a+h)$ with its expression and group the terms in $\sin a$:

      $$\begin{align*} &\dfrac{\sin(a+h)-\sin a}{h} \\ &=\dfrac{\sin a\cos h+\cos a\sin h-\sin a}{h} \\ &=\dfrac{\sin a\,(\cos h-1)+\cos a\sin h}{h} \\ &=\sin a\times\dfrac{\cos h-1}{h}+\cos a\times\dfrac{\sin h}{h} \end{align*}$$

   c. When ~h~ approaches ~0~, $\dfrac{\cos h-1}{h}$ approaches ~0~ and $\dfrac{\sin h}{h}$ approaches ~1~. So the rate of change approaches $\sin a\times0+\cos a\times1=\cos a$, for every real number ~a~. **The derivative of the sine function is the cosine function.**

      At the point with ~x~-coordinate $\dfrac{\pi}{3}$, the gradient of the tangent is $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ and the ~y~-coordinate of the point is $\sin\dfrac{\pi}{3}=\dfrac{\sqrt{3}}{2}$. An equation is:

      $$y=\dfrac{1}{2}\left(x-\dfrac{\pi}{3}\right)+\dfrac{\sqrt{3}}{2}$$

6.
   a. ~180~ degrees correspond to $\pi$ radians, so $1^\circ$ corresponds to $x=\dfrac{\pi}{180}\approx0.017453$. The gap between ~x~ and $\sin x$ is less than $\dfrac{x^3}{2}\approx0.0000027$. So $\sin1^\circ\approx0.01745$ to within ~10^{-5}~. The calculator displays $\sin1^\circ\approx0.017452$.

   b. To convert radians into degrees, multiply by $\dfrac{180}{\pi}$.

      - Object: $\dfrac{1}{60}\approx0.0167$ rad, that is, about **$0.95^\circ$**. One metre seen from sixty metres gives an angle of about one degree.
      - Moon: $\dfrac{3474}{384400}\approx0.0090$ rad, that is, about **$0.52^\circ$**.

   c. The angle of ~x~ degrees measures $t=\dfrac{\pi x}{180}$ radians, so $s(x)=\sin t$. For $x\neq0$, we have $x=\dfrac{180}{\pi}t$, so:

      $$\dfrac{s(x)}{x}=\dfrac{\pi}{180}\times\dfrac{\sin t}{t}$$

      When ~x~ approaches ~0~, so does ~t~, so this quotient approaches **$\dfrac{\pi}{180}$**, not ~1~. In degrees, the factor $\dfrac{\pi}{180}$ would appear in the derivative of the sine. In radians, it disappears: the derivative of the sine is simply the cosine.
