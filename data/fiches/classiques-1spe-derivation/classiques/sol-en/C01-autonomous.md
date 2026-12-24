We replace the curve with its tangent, whose point of intersection with the ~x~-axis is easy to calculate, then we start again.

1. For every ~x>0~, ~f'(x)=3x^2>0~: ~f~ is **strictly increasing** on $]0\,;+\infty[$. Moreover, ~f(1)=-1~, $f(\alpha)=0$ and ~f(2)=6~, so $f(1)<f(\alpha)<f(2)$. Since ~f~ is strictly increasing, **$1<\alpha<2$**.

   At the point with ~x~-coordinate ~a~, the tangent has equation:

   $$\begin{align*} y &= f'(a)(x-a)+f(a) \\ &= 3a^2(x-a)+a^3-2 \\ &= 3a^2x-2a^3-2 \end{align*}$$

   It crosses the ~x~-axis when ~3a^2 x=2a^3+2~. Since ~3a^2>0~, we obtain $x=\dfrac{2a^3+2}{3a^2}$.

2. From question 1), ~x_0=2~ and $x_{n+1}=\dfrac{2x_n^3+2}{3x_n^2}$.

   ```python
   def newton(n):
       x = 2
       for k in range(n):
           x = (2 * x**3 + 2) / (3 * x**2)
       return x
   ```

   We obtain:

   | $n$ | $x_n\approx$ |
   | --- | --- |
   | $1$ | $1.5$ |
   | $2$ | $1.296296$ |
   | $3$ | $1.260932$ |
   | $4$ | $1.259922$ |
   | $5$ | $1.259921$ |

   We conjecture that the sequence is decreasing and that it **gets closer to $\alpha$ very quickly**.

3. We expand:

   $$\begin{align*} (x-a)^2(x+2a) &= (x^2-2ax+a^2)(x+2a) \\ &= x^3-3a^2x+2a^3 \end{align*}$$

   Now ~f(x)-(3a^2 x-2a^3-2)=x^3-3a^2 x+2a^3~. The difference between the curve and the tangent is therefore ~(x-a)^2 (x+2a)~, which is positive or zero for ~x>0~ and ~a>0~: **the curve is above each of its tangents**.

   At the point with ~x~-coordinate ~x_{n+1}~, the tangent has ~y~-coordinate ~0~ and the curve is above it: ~f(x_{n+1})>=0~, that is $f(x_{n+1})\geqslant f(\alpha)$. Since ~f~ is strictly increasing, $x_{n+1}\geqslant\alpha$. Moreover, $x_0=2\geqslant\alpha$. So **$x_n\geqslant\alpha$ for every ~n~**.

   Finally, we calculate:

   $$\begin{align*} x_{n+1}-x_n &= \dfrac{2x_n^3+2-3x_n^3}{3x_n^2} \\ &= -\dfrac{x_n^3-2}{3x_n^2} \\ &= -\dfrac{f(x_n)}{3x_n^2} \end{align*}$$

   Since $x_n\geqslant\alpha$, we have ~f(x_n)>=0~, so ~x_{n+1}-x_n<=0~: the sequence ~(x_n)~ is **decreasing**.

4. We have $x_4\approx1.259922$: we try ~1.25992~ and ~1.25993~. With a calculator, $1.25992^3\approx1.999995$ and $1.25993^3\approx2.000043$. So $f(1.25992)<0<f(1.25993)$ and, since ~f~ is strictly increasing, **$1.25992<\alpha<1.25993$**.
