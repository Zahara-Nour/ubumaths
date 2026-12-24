The idea is to start from a very simple inequality, $\mathrm{e}^t>t$, and to obtain stronger and stronger inequalities from it, step by step.

1.
   a. We get:

      | $x$ | $x^{10}$ | $\mathrm{e}^x$ |
      | --- | --- | --- |
      | $2$ | $1.02\times10^3$ | $7.39$ |
      | $10$ | $10^{10}$ | $2.20\times10^4$ |
      | $35$ | $2.76\times10^{15}$ | $1.59\times10^{15}$ |
      | $36$ | $3.66\times10^{15}$ | $4.31\times10^{15}$ |
      | $50$ | $9.77\times10^{16}$ | $5.18\times10^{21}$ |

   b. At ~x=10~, $x^{10}$ is about ~450000~ times as large as $\mathrm{e}^x$: we would think that the power wins. But the exponential takes the lead between ~35~ and ~36~, and at ~50~ it is already about ~53000~ times as large. The table **suggests** that the exponential wins; it does not prove it.

2.
   a. $f'(x)=\mathrm{e}^x-1$. For ~x>=0~, $\mathrm{e}^x\geqslant\mathrm{e}^0=1$ because the exponential is increasing. So ~f'(x)>=0~: ~f~ is increasing on $[0\,;+\infty[$. Its minimum is $f(0)=\mathrm{e}^0-0=1$. Thus $\mathrm{e}^x-x\geqslant1>0$, so **$\mathrm{e}^x>x$**.

   b. $g'(x)=\mathrm{e}^x-x$, which is strictly positive by question a). So ~g~ is increasing on $[0\,;+\infty[$ and, for ~x>=0~, ~g(x)>=g(0)=1~. Thus ~g(x)>0~, that is **$\mathrm{e}^x>\dfrac{x^2}{2}$**.

   c. Let $k(x)=\mathrm{e}^x-\dfrac{x^3}{6}$. Then $k'(x)=\mathrm{e}^x-\dfrac{3x^2}{6}=\mathrm{e}^x-\dfrac{x^2}{2}$, which is strictly positive by question b). So $k$ is increasing on $[0\,;+\infty[$ and $k(x)\geqslant k(0)=1>0$. Thus **$\mathrm{e}^x>\dfrac{x^3}{6}$**.

      For ~x>0~, we divide both sides by ~x^2~, which is strictly positive:

      $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x^3}{6x^2}=\dfrac{x}{6}$$

   d. Let ~A>0~. If ~x>=6A~, then ~x/6>=A~. By question c):

      $$\dfrac{\mathrm{e}^x}{x^2}>\dfrac{x}{6}\geqslant A$$

      So the quotient exceeds ~A~ for all real numbers ~x>=6A~, and ~A~ is arbitrary: **$\dfrac{\mathrm{e}^x}{x^2}$ tends to $+\infty$** as ~x~ tends to $+\infty$. On the graph, the curve of this quotient is above the line with equation ~y=x/6~, which rises as high as we like.

      ```courbe
      x: 0 ; 6
      y: 0 ; 10
      grille: 1 ; 2
      q(x) = exp(x)/x^2 sur ]0 ; 6]   bleu   nom=C
      d(x) = x/6   orange   nom=d
      taille: moyenne
      description: Curve C of the quotient of exp(x) by the square of x, entirely above the line d with equation y = x/6.
      ```

3.
   a. For ~x>0~, the number $\dfrac{x}{n+1}$ is positive, so $\exp\left(\dfrac{x}{n+1}\right)>\dfrac{x}{n+1}$. Both sides are positive and the function $t\mapsto t^{n+1}$ is strictly increasing on $[0\,;+\infty[$, so the order is preserved:

      $$\left(\exp\left(\dfrac{x}{n+1}\right)\right)^{n+1}>\left(\dfrac{x}{n+1}\right)^{n+1}$$

      On the left, the exponent becomes $\dfrac{x}{n+1}\times(n+1)=x$. So:

      $$\mathrm{e}^x>\dfrac{x^{n+1}}{(n+1)^{n+1}}$$

   b. We divide by ~x^n~, which is strictly positive. Since $\dfrac{x^{n+1}}{x^n}=x$:

      $$\dfrac{\mathrm{e}^x}{x^n}>\dfrac{x}{(n+1)^{n+1}}$$

      If $x\geqslant(n+1)^{n+1}A$, the right-hand side is greater than or equal to ~A~, so $\dfrac{\mathrm{e}^x}{x^n}>A$. The number ~A~ is arbitrary: for every integer ~n>=1~, **$\dfrac{\mathrm{e}^x}{x^n}$ tends to $+\infty$**. The exponential beats every power.

   c. We have $x^n\,\mathrm{e}^{-x}=\dfrac{x^n}{\mathrm{e}^x}$: it is the reciprocal of $\dfrac{\mathrm{e}^x}{x^n}$, and it is strictly positive. The reciprocal function is strictly decreasing on $]0\,;+\infty[$, so the order in inequality b) is reversed:

      $$0<x^n\,\mathrm{e}^{-x}<\dfrac{(n+1)^{n+1}}{x}$$

      The integer ~n~ is fixed, so $(n+1)^{n+1}$ is too. When ~x~ becomes very large, the quotient on the right is as close to ~0~ as we like: **$x^n\,\mathrm{e}^{-x}$ gets closer and closer to ~0~**.

4.
   a. With ~n=10~, question 3) b) gives $\dfrac{\mathrm{e}^x}{x^{10}}>\dfrac{x}{11^{11}}$. The right-hand side is greater than or equal to ~1~ as soon as $x\geqslant11^{11}$. So the inequality is guaranteed **from $11^{11}=285311670611$ onwards**, about $2.85\times10^{11}$.

   b. We differentiate the quotient:

      $$\begin{align*} h'(x) &= \dfrac{\mathrm{e}^x\times x^{10}-\mathrm{e}^x\times10x^9}{(x^{10})^2} \\ &= \dfrac{x^9(x-10)\,\mathrm{e}^x}{x^{20}} \\ &= \dfrac{(x-10)\,\mathrm{e}^x}{x^{11}} \end{align*}$$

      For ~x>10~, ~h'(x)>0~: ~h~ is strictly increasing on $[10\,;+\infty[$. So, if ~x>=36~:

      $$h(x)\geqslant h(36)=\dfrac{\mathrm{e}^{36}}{36^{10}}\approx1.18$$

      Thus ~h(x)>1~, that is **$\mathrm{e}^x>x^{10}$ as soon as ~x>=36~**.

      Question a) guaranteed the inequality only from $2.85\times10^{11}$ onwards. This is not a mistake: ~x>=11^{11}~ is **sufficient**, but it is not necessary. A guaranteed value is not always the best one.
