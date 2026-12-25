We calculate the first few derivatives to guess each formula, then we prove it by induction: going from rank ~n~ to rank ~n+1~ means differentiating once more.

1. We differentiate a product each time: ~f'(x)=e^x+x e^x=(x+1)e^x~, then ~f''(x)=(x+2)e^x~, then $f^{(3)}(x)=(x+3)e^x$. We conjecture that $f^{(n)}(x)=(x+n)e^x$. For every natural number ~n~, let $P(n)$ be the statement: “for every real number ~x~, $f^{(n)}(x)=(x+n)e^x$”.

   **Base case.** $f^{(0)}(x)=f(x)=(x+0)e^x$: $P(0)$ is true.

   **Inductive step.** Let ~n~ be a natural number such that $P(n)$ is true. We differentiate $f^{(n)}(x)=(x+n)e^x$:

   $$f^{(n+1)}(x)=1\times e^x+(x+n)e^x=(x+n+1)e^x$$

   So $P(n+1)$ is true.

   **Conclusion.** By induction, **for every natural number ~n~ and every real number ~x~, $f^{(n)}(x)=(x+n)e^x$**.

   **The lowest point.** The derivative of $f^{(n)}$ is $f^{(n+1)}$, and $f^{(n+1)}(x)=(x+n+1)e^x$ has the sign of ~x+n+1~. So $f^{(n)}$ is strictly decreasing on $]-\infty\,;-(n+1)]$, then strictly increasing on $[-(n+1)\,;+\infty[$. Its minimum is reached only at ~-(n+1)~ and is equal to:

   $$(-(n+1)+n)e^{-(n+1)}=-e^{-(n+1)}$$

   The unique lowest point is $M_n\left(-(n+1)\,;-e^{-(n+1)}\right)$. Its ~y~-coordinate is $-e^x$, where ~x~ is its ~x~-coordinate. **All the points $M_n$ lie on the curve with equation $y=-e^x$.**

2. We differentiate a product each time:

   $$\begin{align*} k'(x) &= 2xe^x+x^2e^x=(x^2+2x)e^x \\ k''(x) &= (x^2+4x+2)e^x \\ k^{(3)}(x) &= (x^2+6x+6)e^x \\ k^{(4)}(x) &= (x^2+8x+12)e^x \end{align*}$$

   The coefficient of ~x~ is ~2n~. The constants ~0~, ~2~, ~6~, ~12~ are ~1*0~, ~2*1~, ~3*2~, ~4*3~, so ~n(n-1)~. Let $Q(n)$ be the statement: “for every real number ~x~, $k^{(n)}(x)=\left(x^2+2nx+n(n-1)\right)e^x$”.

   **Base case.** For ~n=0~, the formula gives $x^2e^x=k(x)$: $Q(0)$ is true.

   **Inductive step.** Let ~n~ be a natural number such that $Q(n)$ is true. We differentiate $k^{(n)}$:

   $$k^{(n+1)}(x)=\left(2x+2n+x^2+2nx+n(n-1)\right)e^x$$

   In the bracket, the coefficient of ~x~ is ~2n+2=2(n+1)~, and the constant is ~2n+n(n-1)=n^2+n=(n+1)n~. So:

   $$k^{(n+1)}(x)=\left(x^2+2(n+1)x+(n+1)n\right)e^x$$

   This is the formula at rank ~n+1~: $Q(n+1)$ is true.

   **Conclusion.** By induction, **for every natural number ~n~ and every real number ~x~, $k^{(n)}(x)=\left(x^2+2nx+n(n-1)\right)e^x$**.

   **The points on the axis.** Let ~n>=1~. Since ~e^x>0~, $k^{(n)}(x)=0$ if and only if ~x^2+2n x+n(n-1)=0~. The discriminant is:

   $$(2n)^2-4n(n-1)=4n^2-4n^2+4n=4n$$

   It is strictly positive: the equation has two distinct solutions. Since $\sqrt{4n}=2\sqrt{n}$, they are $\dfrac{-2n-2\sqrt{n}}{2}$ and $\dfrac{-2n+2\sqrt{n}}{2}$. **The curve of $k^{(n)}$ crosses the ~x~-axis at exactly two points, with ~x~-coordinates $-n-\sqrt{n}$ and $-n+\sqrt{n}$.**

3.
   a. We find $g'(x)=-\dfrac{1}{x^2}$, $g''(x)=\dfrac{2}{x^3}$ and $g^{(3)}(x)=-\dfrac{6}{x^4}$. The sign changes each time, and ~1~, ~2~, ~6~ are the factorials of ~1~, ~2~, ~3~. Let $R(n)$ be the statement: “$g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$ for every ~x>0~”.

      **Base case.** $\dfrac{(-1)^0\times0!}{x^1}=\dfrac{1}{x}=g^{(0)}(x)$: $R(0)$ is true.

      **Inductive step.** Let ~n~ be a natural number such that $R(n)$ is true. The reciprocal of $x^{n+1}$ has derivative $-\dfrac{(n+1)x^n}{x^{2n+2}}=-\dfrac{n+1}{x^{n+2}}$. So:

      $$\begin{align*} g^{(n+1)}(x) &= (-1)^n\,n!\times\left(-\dfrac{n+1}{x^{n+2}}\right) \\ &= \dfrac{(-1)^{n+1}\,(n+1)!}{x^{n+2}} \end{align*}$$

      So $R(n+1)$ is true.

      **Conclusion.** By induction, **for every natural number ~n~ and every ~x>0~, $g^{(n)}(x)=\dfrac{(-1)^n\,n!}{x^{n+1}}$**.

   b. For ~x>0~:

      $$\dfrac{1}{x}-\dfrac{1}{x+1}=\dfrac{x+1-x}{x(x+1)}=h(x)$$

      Thus ~h(x)=g(x)-g(x+1)~. The function $x\mapsto x+1$ has derivative ~1~: by composition, each time we differentiate $x\mapsto g^{(n)}(x+1)$, we obtain $x\mapsto g^{(n+1)}(x+1)$. So the ~n~th derivative of $x\mapsto g(x+1)$ is $x\mapsto g^{(n)}(x+1)$. Thus $h^{(n)}(x)=g^{(n)}(x)-g^{(n)}(x+1)$. **For every natural number ~n~ and every ~x>0~:**

      $$h^{(n)}(x)=(-1)^n\,n!\left(\dfrac{1}{x^{n+1}}-\dfrac{1}{(x+1)^{n+1}}\right)$$

      Since ~0<x<x+1~, we have $\dfrac{1}{x^{n+1}}>\dfrac{1}{(x+1)^{n+1}}$: the bracket is strictly positive. So $h^{(n)}(x)$ has the sign of $(-1)^n$.

      The second derivative of $h^{(n)}$ is $h^{(n+2)}$, which has the sign of $(-1)^{n+2}$, that is of $(-1)^n$. If ~n~ is even, it is strictly positive and $h^{(n)}$ is convex. If ~n~ is odd, it is strictly negative and $h^{(n)}$ is not convex: it is concave. **The function $h^{(n)}$ is convex if and only if ~n~ is even.**
