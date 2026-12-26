The idea is to start from a very simple inequality, $\mathrm{e}^t>t$, and to obtain stronger and stronger inequalities from it.

1. We get:

   | $x$ | $x^{10}$ | $\mathrm{e}^x$ |
   | --- | --- | --- |
   | $10$ | $10^{10}$ | $2.20\times10^4$ |
   | $35$ | $2.76\times10^{15}$ | $1.59\times10^{15}$ |
   | $36$ | $3.66\times10^{15}$ | $4.31\times10^{15}$ |

   The power is far ahead at ~10~, still ahead at ~35~, but the exponential has taken the lead at ~36~. We conjecture that it stays there, and that it eventually beats every power.

2. We study three differences on $[0\,;+\infty[$.

   **First inequality.** Let $f(x)=\mathrm{e}^x-x$. For ~x>=0~, $f'(x)=\mathrm{e}^x-1\geqslant0$, so ~f~ is increasing and ~f(x)>=f(0)=1~. Thus ~f(x)>0~: $\mathrm{e}^x>x$.

   **Second inequality.** Let $g(x)=\mathrm{e}^x-\dfrac{x^2}{2}$. Then $g'(x)=\mathrm{e}^x-x>0$ by the first inequality, so ~g~ is increasing and ~g(x)>=g(0)=1~. Thus $\mathrm{e}^x>\dfrac{x^2}{2}$.

   **Third inequality.** Let $k(x)=\mathrm{e}^x-\dfrac{x^3}{6}$. Then $k'(x)=\mathrm{e}^x-\dfrac{x^2}{2}>0$ by the second inequality, so $k$ is increasing and $k(x)\geqslant k(0)=1$. Thus $\mathrm{e}^x>\dfrac{x^3}{6}$.

   For ~x>0~, we divide the third inequality by ~x^2~, which is strictly positive:

   $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x}{6}$$

   Let ~A>0~. If **~x>=6A~**, then ~x/6>=A~, so the quotient exceeds ~A~. The number ~A~ is arbitrary: **$\dfrac{\mathrm{e}^x}{x^2}$ tends to $+\infty$**.

3. Let ~x>0~. We have $\exp\left(\dfrac{x}{n+1}\right)>\dfrac{x}{n+1}$. Both sides are positive and $t\mapsto t^{n+1}$ is strictly increasing on $[0\,;+\infty[$: we can raise to the power ~n+1~ without changing the order. Since $\dfrac{x}{n+1}\times(n+1)=x$:

   $$\mathrm{e}^x>\dfrac{x^{n+1}}{(n+1)^{n+1}}$$

   We divide by ~x^n~, which is strictly positive:

   $$\dfrac{\mathrm{e}^x}{x^n}>\dfrac{x}{(n+1)^{n+1}}$$

   Let ~A>0~. As soon as $x\geqslant(n+1)^{n+1}A$, the quotient on the left exceeds ~A~. So, for every integer ~n>=1~, **$\dfrac{\mathrm{e}^x}{x^n}$ tends to $+\infty$**.

   The number $x^n\,\mathrm{e}^{-x}$ is the reciprocal of $\dfrac{\mathrm{e}^x}{x^n}$. Taking reciprocals reverses the order:

   $$0<x^n\,\mathrm{e}^{-x}<\dfrac{(n+1)^{n+1}}{x}$$

   The integer ~n~ is fixed: when ~x~ becomes very large, the right-hand side is as close to ~0~ as we like. So **$x^n\,\mathrm{e}^{-x}$ gets closer and closer to ~0~**.

4. With ~n=10~, we have $\dfrac{\mathrm{e}^x}{x^{10}}>\dfrac{x}{11^{11}}$. The right-hand side is greater than or equal to ~1~ as soon as $x\geqslant11^{11}$: the inequality is guaranteed **from $11^{11}\approx2.85\times10^{11}$ onwards**.

   Let $h(x)=\dfrac{\mathrm{e}^x}{x^{10}}$ for ~x>0~. We differentiate the quotient:

   $$\begin{align*} h'(x) &= \dfrac{\mathrm{e}^x\times x^{10}-\mathrm{e}^x\times10x^9}{x^{20}} \\ &= \dfrac{(x-10)\,\mathrm{e}^x}{x^{11}} \end{align*}$$

   For ~x>10~, ~h'(x)>0~: ~h~ is strictly increasing on $[10\,;+\infty[$. So, if ~x>=36~:

   $$h(x)\geqslant h(36)=\dfrac{\mathrm{e}^{36}}{36^{10}}\approx1.18$$

   Thus ~h(x)>1~: **$\mathrm{e}^x>x^{10}$ as soon as ~x>=36~**.

   The value $11^{11}$ is **sufficient**, but it is not necessary. The proof in question 3) works for every power at once; in exchange, the value it guarantees is far from being the best one.
