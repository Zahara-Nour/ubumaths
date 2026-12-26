We replace the curve with its tangent, whose point of intersection with the ~x~-axis is easy to calculate. By starting again, we obtain a sequence that gets closer to $\sqrt[3]{2}$ very quickly.

1.
   a. For every ~x>0~, ~f'(x)=3x^2>0~, so ~f~ is **strictly increasing** on $]0\,;+\infty[$. Moreover, $f(\alpha)=\alpha^3-2=0$.
   b. ~f(1)=-1~ and ~f(2)=6~. So $f(1)<f(\alpha)<f(2)$. Since ~f~ is strictly increasing, **$1<\alpha<2$**.

2.
   a. ~f(2)=6~ and ~f'(2)=12~. The tangent has equation ~y=12(x-2)+6~, that is **~y=12x-18~**. It crosses the ~x~-axis when ~12x-18=0~, that is $x=\dfrac{3}{2}$: at the point **$\left(\dfrac{3}{2}\,;0\right)$**.
   b. ~f(a)=a^3-2~ and ~f'(a)=3a^2~, so the tangent has equation:

      $$\begin{align*} y &= f'(a)(x-a)+f(a) \\ &= 3a^2x-3a^3+a^3-2 \\ &= 3a^2x-2a^3-2 \end{align*}$$

   c. We solve ~3a^2 x-2a^3-2=0~. Since ~a>0~, we can divide by ~3a^2~: $x=\dfrac{2a^3+2}{3a^2}$. On the other hand:

      $$\begin{align*} a-\dfrac{f(a)}{f'(a)} &= a-\dfrac{a^3-2}{3a^2} \\ &= \dfrac{3a^3-a^3+2}{3a^2} \\ &= \dfrac{2a^3+2}{3a^2} \end{align*}$$

3.
   a. We calculate:

      $$\begin{align*} x_1 &= \dfrac{2\times8+2}{3\times4}=\dfrac{18}{12}=\dfrac{3}{2} \\ x_2 &= \dfrac{2\times\frac{27}{8}+2}{3\times\frac{9}{4}}=\dfrac{\frac{35}{4}}{\frac{27}{4}}=\dfrac{35}{27} \end{align*}$$

      For ~x_1~, we find the result of question 2) a) again, and $x_2\approx1.2963$.

   b. At each step of the loop, we replace ~x~ with the ~x~-coordinate of the next point of intersection.

      ```python
      def newton(n):
          x = 2
          for k in range(n):
              x = (2 * x**3 + 2) / (3 * x**2)
          return x
      ```

   c. `newton(3)`, `newton(4)` and `newton(5)` give $x_3\approx1.260932$, $x_4\approx1.259922$ and $x_5\approx1.259921$. We conjecture that the sequence is decreasing and that it **gets closer to $\alpha$ very quickly**: from ~x_4~ onwards, the first decimal places hardly change.

4.
   a. We expand the right-hand side:

      $$\begin{align*} (x-a)^2(x+2a) &= (x^2-2ax+a^2)(x+2a) \\ &= x^3+2ax^2-2ax^2 \\ &\ \ \ -4a^2x+a^2x+2a^3 \\ &= x^3-3a^2x+2a^3 \end{align*}$$

      The left-hand side is ~x^3-2-3a^2 x+2a^3+2=x^3-3a^2 x+2a^3~. The two sides are equal.

   b. For ~x>0~ and ~a>0~, we have ~(x-a)^2>=0~ and ~x+2a>0~: the difference is positive or zero. **The curve is above each of its tangents**, and touches each of them only at the point of contact.
   c. At the ~x~-coordinate ~x_{n+1}~, the tangent at the point with ~x~-coordinate ~x_n~ has ~y~-coordinate ~0~. The curve is above it, so ~f(x_{n+1})>=0~. Hence $f(x_{n+1})\geqslant f(\alpha)$ and, since ~f~ is strictly increasing, $x_{n+1}\geqslant\alpha$. Moreover, $x_0=2\geqslant\alpha$. So **$x_n\geqslant\alpha$ for every natural number ~n~**.
   d. From question 2) c) with ~a=x_n~, $x_{n+1}=x_n-\dfrac{f(x_n)}{f'(x_n)}$, so $x_{n+1}-x_n=-\dfrac{f(x_n)}{f'(x_n)}$. Now ~f'(x_n)>0~ and, since $x_n\geqslant\alpha$, ~f(x_n)>=0~. So ~x_{n+1}-x_n<=0~: the sequence ~(x_n)~ is **decreasing**.

5. With a calculator, $1.25992^3\approx1.999995$ and $1.25993^3\approx2.000043$. So $f(1.25992)<0<f(1.25993)$ and, since ~f~ is strictly increasing:

   $$1.25992<\alpha<1.25993$$

   Moreover, $x_4\geqslant\alpha>1.25992$ and $x_4<1.259922$. So $0\leqslant x_4-\alpha<0.000002$: in four steps, the error is already **less than ~0.000002~**.
