An exponential is always strictly positive: the sign of ~f'~, then that of ~f''~, depends only on the factor in front of it.

1.
   a. With ~u(x)=3x~, we have ~u'(x)=3~. The rule gives the derivative $x\mapsto3\,\mathrm{e}^{3x}$. This is indeed the formula seen in class, $x\mapsto a\,\mathrm{e}^{ax}$, with ~a=3~.

   b. With the rule: ~u(x)=2x+1~ and ~u'(x)=2~, so the derivative is $x\mapsto2\,\mathrm{e}^{2x+1}$.

      With the other form: $\mathrm{e}$ is a number, and the derivative of $x\mapsto\mathrm{e}^{2x}$ is $x\mapsto2\,\mathrm{e}^{2x}$. So the derivative of $x\mapsto\mathrm{e}\times\mathrm{e}^{2x}$ is:

      $$x\mapsto\mathrm{e}\times2\,\mathrm{e}^{2x}=2\,\mathrm{e}^{2x+1}$$

      The two results are equal.

   c. With ~u(x)=x^2~, we have ~u'(x)=2x~. The derivative is **$x\mapsto2x\,\mathrm{e}^{x^2}$**.

2.
   a. For every real number ~x~, ~(-x)^2=x^2~, so $f(-x)=\mathrm{e}^{-x^2/2}=f(x)$. The function ~f~ is **even**: its curve is symmetrical about the ~y~-axis.

   b. Let $u(x)=-\dfrac{x^2}{2}$. Then $u'(x)=-\dfrac{2x}{2}=-x$. The rule gives:

      $$f'(x)=-x\,\mathrm{e}^{-x^2/2}=-x\,f(x)$$

   c. Since ~f(x)>0~, the number ~f'(x)~ has the same sign as ~-x~:

      ```variation
      variable: x
      domain: -inf, 0, +inf

      sign: f'(x)
        -inf,0: +
        0: z
        0,+inf: -
      ```

      So ~f~ is strictly increasing on $]-\infty\,;0]$ and strictly decreasing on $[0\,;+\infty[$. Its **maximum is ~f(0)=1~**, reached at ~0~.

   d. An exponential is strictly positive, so ~f(x)>0~ for every real number ~x~: the curve is above the ~x~-axis.

      $$\begin{align*} f(3) &= \mathrm{e}^{-4.5}\approx0.011 \\ f(5) &= \mathrm{e}^{-12.5}\approx0.0000037 \end{align*}$$

      As ~x~ moves away from ~0~, in either direction, ~f(x)~ seems to get closer and closer to ~0~, very quickly.

3.
   a. We differentiate the product of ~v(x)=-x~ and ~f(x)~, with ~v'(x)=-1~:

      $$\begin{align*} f''(x) &= -1\times f(x)+(-x)\times f'(x) \\ &= -f(x)+(-x)\times(-x\,f(x)) \\ &= -f(x)+x^2f(x) \\ &= (x^2-1)\,f(x) \end{align*}$$

   b. Since ~f(x)>0~, ~f''(x)~ has the same sign as ~x^2-1=(x-1)(x+1)~: positive outside the roots ~-1~ and ~1~, negative between them.

      ```variation
      variable: x
      domain: -inf, -1, 1, +inf

      sign: f''(x)
        -inf,-1: +
        -1: z
        -1,1: -
        1: z
        1,+inf: +
      ```

      So ~f'~ is increasing on $]-\infty\,;-1]$, decreasing on $[-1\,;1]$ and increasing on $[1\,;+\infty[$.

   c. The second derivative is zero only at ~-1~ and at ~1~, and it changes sign at each of them. So the curve has **exactly two points of inflection**. Since $f(1)=f(-1)=\mathrm{e}^{-1/2}\approx0.607$, they are $I(-1\,;\mathrm{e}^{-1/2})$ and $J(1\,;\mathrm{e}^{-1/2})$.

   d. We have $f(1)=\mathrm{e}^{-1/2}$ and $f'(1)=-1\times f(1)=-\mathrm{e}^{-1/2}$. The tangent has equation:

      $$\begin{align*} y &= f(1)+f'(1)(x-1) \\ &= \mathrm{e}^{-1/2}-\mathrm{e}^{-1/2}(x-1) \\ &= \mathrm{e}^{-1/2}(2-x) \end{align*}$$

      The number $\mathrm{e}^{-1/2}$ is not zero, so ~y=0~ is equivalent to ~x=2~: the tangent crosses the ~x~-axis **at the point $(2\,;0)$**. By symmetry, the tangent at ~I~ crosses it at $(-2\,;0)$.

      ```courbe
      x: -4 ; 4
      y: -0.2 ; 1.2
      grille: 1 ; 0.2
      f(x) = exp(-x^2/2)   bleu   nom=C_f
      points: I(-1 ; f(-1)), J(1 ; f(1))
      tangente: f ; -1
      tangente: f ; 1
      taille: grande
      description: Bell curve of f, with maximum 1 at 0, its two points of inflection I and J and the tangents at these points, which cross the x-axis at -2 and at 2.
      ```

4.
   a. Let $u(x)=-\dfrac{(x-170)^2}{98}$. Since ~(x-170)^2=x^2-340x+28900~, its derivative is ~2x-340=2(x-170)~. So:

      $$u'(x)=-\dfrac{2(x-170)}{98}=-\dfrac{x-170}{49}$$

      The rule gives $g'(x)=-\dfrac{x-170}{49}\,g(x)$. Since ~g(x)>0~, ~g'(x)~ is positive before ~170~ and negative after: ~g~ is increasing, then decreasing, and its maximum is reached at ~170~. The most common height is **~170~ cm**.

   b. We differentiate the product of $v(x)=-\dfrac{x-170}{49}$ and ~g(x)~, with $v'(x)=-\dfrac{1}{49}$:

      $$\begin{align*} g''(x) &= -\dfrac{1}{49}\,g(x)-\dfrac{x-170}{49}\,g'(x) \\ &= -\dfrac{1}{49}\,g(x)+\dfrac{(x-170)^2}{49^2}\,g(x) \\ &= \dfrac{(x-170)^2-49}{2401}\,g(x) \end{align*}$$

      because ~49^2=2401~. The sign is that of:

      $$(x-170)^2-7^2=(x-177)(x-163)$$

      This quadratic is zero and changes sign at ~163~ and at ~177~, and nowhere else: the ~x~-coordinates of the points of inflection are **~163~ and ~177~**.

   c. ~177-170=7~ and ~170-163=7~: the standard deviation is **~7~ cm**. The smaller it is, the more tightly the bell is gathered around ~170~.
