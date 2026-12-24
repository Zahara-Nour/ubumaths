We look for the point where the gradient of the tangent is smallest, then we look at the curve from this point: the symmetry appears in the calculations.

1.
   a. ~f'(x)=3x^2-6x=3x(x-2)~. This is a quadratic expression with roots ~0~ and ~2~, and the coefficient of ~x^2~ is ~3>0~: it is negative between the roots and positive outside them.
   b. ~f(0)=1~ and ~f(2)=8-12+1=-3~.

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

2.
   a. ~f'(x)=3x^2-6x~ is a quadratic expression with ~3>0~: it is smallest at $-\dfrac{-6}{2\times3}=1$. **The gradient is smallest for ~x=1~**, and it is ~f'(1)=-3~.
   b. ~f(1)=1-3+1=-1~, so **$\Omega(1\,;-1)$**. The tangent has equation ~y=-3(x-1)-1~, that is **~y=-3x+2~**.

3.
   a. We know that ~(1+h)^3=1+3h+3h^2+h^3~, so:

      $$\begin{align*} f(1+h) &= (1+h)^3-3(1+h)^2+1 \\ &= 1+3h+3h^2+h^3 \\ &\ \ \ -3-6h-3h^2+1 \\ &= h^3-3h-1 \end{align*}$$

   b. We replace ~h~ with ~-h~: ~f(1-h)=-h^3+3h-1~. When we add, ~h^3~ and ~-3h~ cancel with their opposites: **~f(1+h)+f(1-h)=-2~**.
   c. The midpoint of $[MN]$ has ~x~-coordinate $\dfrac{(1+h)+(1-h)}{2}=1$ and ~y~-coordinate $\dfrac{f(1+h)+f(1-h)}{2}=\dfrac{-2}{2}=-1$: it is $\Omega$. The image of ~M~ under the point reflection in $\Omega$ is therefore ~N~, which is on the curve. Every point of the curve has an ~x~-coordinate of the form ~1+h~, so this is true for each of its points: **$\Omega$ is a centre of symmetry of the curve**.
   d. ~g(h)=h^3-3h-1-(-1)=h^3-3h~. The function ~g~ is defined on $\mathbb{R}$ and, for every real number ~h~, ~g(-h)=-h^3+3h=-g(h)~: **~g~ is odd**. So its curve is symmetric about the origin. Now the number ~g(h)~ measures the difference in ~y~-coordinate between ~M~ and $\Omega$, and ~h~ their difference in ~x~-coordinate: the curve of ~g~ is that of ~f~ seen from $\Omega$. This is the symmetry of question 3) c) again.

4.
   a. We calculate the two sides separately:

      $$\begin{align*} f(x)-(-3x+2) &= x^3-3x^2+1+3x-2 \\ &= x^3-3x^2+3x-1 \end{align*}$$

      $$\begin{align*} (x-1)^3 &= (x-1)(x^2-2x+1) \\ &= x^3-3x^2+3x-1 \end{align*}$$

      They are equal.

   b. ~(x-1)^3~ has the same sign as ~x-1~. So the curve is **below its tangent on $]-\infty\,;1[$ and above it on $]1\,;+\infty[$**. Usually, near the point of contact, a curve stays on one side of its tangent; here, **it crosses the tangent** at $\Omega$.

5.
   a. ~u'(x)=3ax^2+2bx+c~. This is a quadratic expression, because ~a~ is not zero. It has an extremum at $-\dfrac{2b}{2\times3a}=-\dfrac{b}{3a}$, that is at ~x_0~.
   b. We expand ~u(x_0+h)~ and arrange the terms by powers of ~h~:

      $$\begin{align*} u(x_0+h) &= a(x_0^3+3x_0^2h+3x_0h^2+h^3) \\ &\ \ \ +b(x_0^2+2x_0h+h^2) \\ &\ \ \ +c(x_0+h)+d \\ &= ah^3+(3ax_0+b)h^2 \\ &\ \ \ +(3ax_0^2+2bx_0+c)h \\ &\ \ \ +ax_0^3+bx_0^2+cx_0+d \end{align*}$$

      Now $3ax_0=-b$, so the coefficient of ~h^2~ is zero. That of ~h~ is ~u'(x_0)~ and the constant term is ~u(x_0)~. Hence ~u(x_0+h)=ah^3+u'(x_0)h+u(x_0)~.

   c. Replacing ~h~ with ~-h~, we obtain ~u(x_0-h)=-ah^3-u'(x_0)h+u(x_0)~. Adding, ~u(x_0+h)+u(x_0-h)=2u(x_0)~. The point with coordinates $(x_0\,;u(x_0))$ is therefore the midpoint of the points of the curve with ~x~-coordinates ~x_0+h~ and ~x_0-h~, for every real number ~h~. **The curve of every cubic function has a centre of symmetry: its point with ~x~-coordinate $-\dfrac{b}{3a}$.**
