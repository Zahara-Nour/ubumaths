A tangent line stays very close to the graph near the point of contact: the error made is of the order of the **square** of the distance to this point. It is this square that doubles the number of correct decimals.

1. The tangent line at the point with ~x~-coordinate ~x_n~ has equation:

   $$y=f(x_n)+f'(x_n)(x-x_n)$$

   It crosses the ~x~-axis at the point with ~x~-coordinate ~x_{n+1}~, where ~y=0~:

   $$\begin{align*} f(x_n)+f'(x_n)(x_{n+1}-x_n) &= 0 \\ f'(x_n)(x_{n+1}-x_n) &= -f(x_n) \end{align*}$$

   Since $f'(x_n)\neq0$, we can divide by ~f'(x_n)~:

   $$x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$$

2.
   a. The function $x\mapsto x^2-2$ has derivative $x\mapsto2x$. The formula from question 1) gives:

      $$\begin{align*} x_{n+1} &= x_n-\dfrac{x_n^2-2}{2x_n} \\ &= \dfrac{2x_n^2-x_n^2+2}{2x_n} \\ &= \dfrac{x_n^2+2}{2x_n} \\ &= \dfrac{1}{2}\left(x_n+\dfrac{2}{x_n}\right) \end{align*}$$

      We never divide by ~0~: ~x_0=2~ is strictly positive and, if ~x_n~ is strictly positive, this formula shows that ~x_{n+1}~ is too.

   b. From ~n=2~ onwards, the exponents are ~-3~, ~-6~, ~-12~, ~-25~ and ~-49~. **The number of correct decimals roughly doubles at each step**: about ~3~, ~6~, ~12~, ~25~, then ~49~.

3.
   a. The tangent line has equation ~y=f(a)+f'(a)(x-a)~ and passes through the point of the ~x~-axis with ~x~-coordinate ~c~:

      $$f(a)+f'(a)(c-a)=0$$

      So **~f(a)=f'(a)(a-c)~**. The number ~c~ does exist, because $f'(a)\geqslant r>0$: the tangent line is not parallel to the ~x~-axis.

   b. **Let us prove that $\alpha\leqslant c$.** The function ~f~ is twice differentiable and $f''(x)\geqslant0$: ~f~ is convex and its graph lies above its tangent line at the point with ~x~-coordinate ~a~. At the ~x~-coordinate $\alpha$:

      $$f(\alpha)\geqslant f(a)+f'(a)(\alpha-a)$$

      Now $f(\alpha)=0$ and ~f(a)=f'(a)(a-c)~, so:

      $$\begin{align*} 0 &\geqslant f'(a)(a-c)+f'(a)(\alpha-a) \\ 0 &\geqslant f'(a)(\alpha-c) \end{align*}$$

      Since ~f'(a)>0~, we obtain $\alpha-c\leqslant0$, that is **$\alpha\leqslant c$**.

      **Let us prove that $c\leqslant a$.** The derivative ~f'~ is strictly positive, so ~f~ is strictly increasing on $[\alpha\,;b]$. Since $a\geqslant\alpha$, we have $f(a)\geqslant f(\alpha)=0$. So $f'(a)(a-c)\geqslant0$ with ~f'(a)>0~, hence $a-c\geqslant0$: **$c\leqslant a$**.

   c. The numbers ~a~, ~f(a)~, ~f'(a)~ and ~M~ are fixed: only ~x~ varies. We have:

      $$\begin{align*} g(a) &= f(a)-f(a)-0-0=0 \\ g'(x) &= f'(x)-f'(a)-M(x-a) \\ g'(a) &= f'(a)-f'(a)-0=0 \\ g''(x) &= f''(x)-M \end{align*}$$

      Since $f''(x)\leqslant M$, we have $g''(x)\leqslant0$ on $[\alpha\,;b]$: **~g~ is concave**. So its graph lies below all its tangent lines. Since ~g(a)=0~ and ~g'(a)=0~, the tangent line at the point with ~x~-coordinate ~a~ has equation ~y=0~. So **$g(x)\leqslant0$ for every ~x~ in $[\alpha\,;b]$**.

   d. We take $x=\alpha$, with $f(\alpha)=0$ and ~f(a)=f'(a)(a-c)~:

      $$\begin{align*} g(\alpha) &= -f(a)-f'(a)(\alpha-a)-\dfrac{M}{2}(\alpha-a)^2 \\ &= -f'(a)(a-c+\alpha-a)-\dfrac{M}{2}(\alpha-a)^2 \\ &= f'(a)(c-\alpha)-\dfrac{M}{2}(a-\alpha)^2 \end{align*}$$

      Now $g(\alpha)\leqslant0$, so:

      $$f'(a)(c-\alpha)\leqslant\dfrac{M}{2}(a-\alpha)^2$$

   e. By question 3) b), $c-\alpha\geqslant0$. Since $r\leqslant f'(a)$:

      $$r(c-\alpha)\leqslant f'(a)(c-\alpha)\leqslant\dfrac{M}{2}(a-\alpha)^2$$

      We divide by ~r>0~:

      $$0\leqslant c-\alpha\leqslant K(a-\alpha)^2$$

   f. We have $0\leqslant a-\alpha\leqslant10^{-p}$. The square function is increasing on $[0\,;+\infty[$, so $(a-\alpha)^2\leqslant10^{-2p}$. Since $K\leqslant1$:

      $$0\leqslant c-\alpha\leqslant10^{-2p}$$

      A gap of at most $10^{-p}$ becomes a gap of at most $10^{-2p}$: **in a single step, the number of correct decimals doubles**, roughly. This is what the title says.

4.
   a. The function ~h~ is differentiable on $\mathbb{R}$ and ~h'(x)=e^x+1>0~: ~h~ is continuous and strictly increasing on $[0\,;1]$. Moreover ~h(0)=-2<0~ and $h(1)=e-2\approx0.72>0$. By the intermediate value theorem, applied to a continuous and strictly monotonic function, **the equation ~h(x)=0~ has a unique solution $\alpha$ in $[0\,;1]$**.

      A calculator gives $h(0.7)\approx-0.29$, so $h(0.7)<h(\alpha)<h(1)$. Since ~h~ is strictly increasing, **$0.7<\alpha<1$**.

   b. We have ~h'(x)=e^x+1~ and ~h''(x)=e^x~. For every ~x~ in $[\alpha\,;1]$, we have $0\leqslant x\leqslant1$, so $1\leqslant e^x\leqslant e$. Hence **$h'(x)\geqslant2$** and **$0\leqslant h''(x)\leqslant e$**.

      The conditions of question 3) are satisfied by ~h~ on $[\alpha\,;1]$, with ~r=2~ and ~M=e~. We can take:

      $$K=\dfrac{e}{4}\approx0.68<1$$

   c. For every natural number ~n~, let ~P(n)~ be the statement "$\alpha\leqslant x_n\leqslant1$".

      **Base case.** ~x_0=1~ and $\alpha<1$: ~P(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~P(n)~ is true. We can apply question 3) to ~h~ on $[\alpha\,;1]$ with ~a=x_n~; then ~c=x_{n+1}~. Question 3) b) gives $\alpha\leqslant x_{n+1}\leqslant x_n$. Since $x_n\leqslant1$, we have $\alpha\leqslant x_{n+1}\leqslant1$: ~P(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and the inductive step holds: **$\alpha\leqslant x_n\leqslant1$ for every natural number ~n~**.

      So we can apply question 3) e) with ~a=x_n~ and ~c=x_{n+1}~, for every ~n~:

      $$0\leqslant d_{n+1}\leqslant K\times d_n^2$$

      Since ~K<1~ and $d_n^2\geqslant0$, we obtain **$0\leqslant d_{n+1}\leqslant d_n^2$**.

   d. For every natural number ~n~, let ~Q(n)~ be the statement "$d_n\leqslant0.3^{2^n}$".

      **Base case.** $d_0=1-\alpha$ and $\alpha>0.7$, so ~d_0<0.3~. Now $0.3^{2^0}=0.3$: ~Q(0)~ is true.

      **Inductive step.** Let ~n~ be a natural number such that ~Q(n)~ is true. We have $0\leqslant d_n\leqslant0.3^{2^n}$. The square function is increasing on $[0\,;+\infty[$, so, using question 4) c):

      $$\begin{align*} d_{n+1} &\leqslant d_n^2 \\ d_{n+1} &\leqslant \left(0.3^{2^n}\right)^2 \\ d_{n+1} &\leqslant 0.3^{2\times2^n} \end{align*}$$

      Since $2\times2^n=2^{n+1}$, ~Q(n+1)~ is true.

      **Conclusion.** The statement is true for ~n=0~ and the inductive step holds: **$d_n\leqslant0.3^{2^n}$ for every natural number ~n~**.

   e. Since ~2^4=16~ and ~2^5=32~:

      - $d_4\leqslant0.3^{16}$, so **$d_4<4.4\times10^{-9}$**;
      - $d_5\leqslant0.3^{32}$, so **$d_5<1.9\times10^{-17}$**.

   f. The gradient of the tangent line at the point with ~x~-coordinate ~x~ is ~h'(x)=e^x+1~.

      ```python
      from decimal import Decimal, getcontext
      getcontext().prec = 30

      def newton(n):
          x = Decimal(1)
          for k in range(n):
              h = x.exp() + x - 3
              pente = x.exp() + 1
              x = x - h / pente
          return x
      ```

      The call `newton(5)` gives:

      $$x_5\approx0.79205996843067700142$$

      Since $0\leqslant x_5-\alpha<1.9\times10^{-17}$:

      $$\alpha\approx0.7920599684306770$$

      The error is less than $2\times10^{-17}$: **five steps are enough to obtain about ~16~ correct decimals**.

   g. The starting interval has length ~1~. After ~n~ steps, the length is $\dfrac{1}{2^n}$. A calculator gives:

      $$\dfrac{1}{2^{55}}\approx2.8\times10^{-17}$$

      $$\dfrac{1}{2^{56}}\approx1.4\times10^{-17}$$

      The sequence with general term $\dfrac{1}{2^n}$ is decreasing: **~56~ bisection steps are needed**, against ~5~ steps of Newton's method. Bisection divides the length by ~2~ at each step; Newton's method squares the gap, up to a factor ~K~.

5.
   a. The square function has derivative $x\mapsto2x$. As long as $x_n\neq0$:

      $$x_{n+1}=x_n-\dfrac{x_n^2}{2x_n}=\dfrac{x_n}{2}$$

      Since ~x_0=1~ is not zero, no term is zero. The sequence ~(x_n)~ is geometric with common ratio $\dfrac{1}{2}$ and first term ~1~, so **$x_n=\dfrac{1}{2^n}$**.

   b. Here $\alpha=0$, so $d_n=x_n=\dfrac{1}{2^n}$. **The gap is only divided by ~2~ at each step**, as with bisection. **The number of correct decimals does not double**: it takes more than three steps to divide the gap by ~10~, and so to gain one decimal.

   c. The derivative of the square function is zero at $\alpha=0$. **So there is no number ~r>0~ such that $f'(x)\geqslant r$ for every ~x~ in $[0\,;1]$.** The other conditions are satisfied, with ~M=2~: it is indeed the zero gradient at $\alpha$ that slows the method down.
