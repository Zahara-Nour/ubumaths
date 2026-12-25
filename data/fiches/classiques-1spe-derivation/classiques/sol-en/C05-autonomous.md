We look for the point where the gradient of the tangent is smallest, then we look at the curve from this point: the symmetry appears in the calculations.

1. ~f'(x)=3x^2-6x=3x(x-2)~. This is a quadratic expression with roots ~0~ and ~2~, and ~3>0~: it is negative between the roots and positive outside them. Moreover, ~f(0)=1~ and ~f(2)=-3~.

   ```variation
   variable: x
   domain: -inf, 0, 2, +inf

   sign: f'(x)
     -inf,0: +
     0: z
     0,2: -
     2: z
     2,+inf: +

   variation: f(x)
     0: 1, top
     2: -3, bottom
   ```

   ~f~ has a **local maximum ~1~ at ~0~** and a **local minimum ~-3~ at ~2~**.

2. The gradient of the tangent at the point with ~x~-coordinate ~x~ is ~f'(x)=3x^2-6x~. This is a quadratic expression with ~3>0~: it is smallest at $-\dfrac{-6}{2\times3}=1$. Since ~f(1)=-1~, we have **$\Omega(1\,;-1)$**.

   For every real number ~h~:

   $$\begin{align*} f(1+h) &= (1+h)^3-3(1+h)^2+1 \\ &= 1+3h+3h^2+h^3 \\ &\ \ \ -3-6h-3h^2+1 \\ &= h^3-3h-1 \end{align*}$$

   Replacing ~h~ with ~-h~, ~f(1-h)=-h^3+3h-1~. So ~f(1+h)+f(1-h)=-2~.

   Let ~M~ and ~N~ be the points of the curve with ~x~-coordinates ~1+h~ and ~1-h~. The midpoint of $[MN]$ has ~x~-coordinate ~1~ and ~y~-coordinate $\dfrac{-2}{2}=-1$: it is $\Omega$. The image of ~M~ under the point reflection in $\Omega$ is therefore ~N~, which is on the curve. Every point of the curve has an ~x~-coordinate of the form ~1+h~: **$\Omega$ is a centre of symmetry of the curve**.

3. ~f'(1)=-3~, so the tangent at $\Omega$ has equation ~y=-3(x-1)-1~, that is **~y=-3x+2~**. We expand:

   $$\begin{align*} (x-1)^3 &= (x-1)(x^2-2x+1) \\ &= x^3-3x^2+3x-1 \end{align*}$$

   Now ~f(x)-(-3x+2)=x^3-3x^2+3x-1~. The difference is therefore equal to ~(x-1)^3~, which has the same sign as ~x-1~. The curve is **below its tangent on $]-\infty\,;1[$ and above it on $]1\,;+\infty[$**: it crosses its tangent at $\Omega$.

4. We expand ~u(x_0+h)~ and arrange the terms by powers of ~h~:

   $$\begin{align*} u(x_0+h) &= a(x_0^3+3x_0^2h+3x_0h^2+h^3) \\ &\ \ \ +b(x_0^2+2x_0h+h^2) \\ &\ \ \ +c(x_0+h)+d \\ &= ah^3+(3ax_0+b)h^2 \\ &\ \ \ +(3ax_0^2+2bx_0+c)h \\ &\ \ \ +ax_0^3+bx_0^2+cx_0+d \end{align*}$$

   Since $x_0=-\dfrac{b}{3a}$, we have $3ax_0+b=0$: the term in ~h^2~ disappears. Moreover, ~u'(x)=3ax^2+2bx+c~, so the coefficient of ~h~ is ~u'(x_0)~. Hence ~u(x_0+h)=ah^3+u'(x_0)h+u(x_0)~.

   Replacing ~h~ with ~-h~ and adding, ~u(x_0+h)+u(x_0-h)=2u(x_0)~. The point with coordinates $(x_0\,;u(x_0))$ is therefore the midpoint of the points of the curve with ~x~-coordinates ~x_0+h~ and ~x_0-h~, for every real number ~h~. **The curve of every cubic function has a centre of symmetry: its point with ~x~-coordinate $-\dfrac{b}{3a}$.**
