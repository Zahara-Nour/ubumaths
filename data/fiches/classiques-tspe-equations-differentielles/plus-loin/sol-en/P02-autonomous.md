We replace the unknown ~y~ with the unknown ~C~. The equation for ~C~ contains only $C'$: we just have to find antiderivatives.

1. Let ~y~ be a function differentiable on ~I~ and $C(x)=y(x)e^{-ax}$. The function ~C~ is differentiable on ~I~, as a product of differentiable functions, and $C(x)e^{ax}=y(x)e^{-ax}e^{ax}=y(x)$. Differentiate this product:

   $$\begin{align*} y'(x) &= C'(x)e^{ax}+C(x)\times ae^{ax} \\ &= C'(x)e^{ax}+ay(x) \end{align*}$$

   So $y'(x)-ay(x)=C'(x)e^{ax}$. The function ~y~ is a solution if, and only if, $y'(x)-ay(x)=f(x)$ for every ~x~ in ~I~, that is:

   $$C'(x)e^{ax}=f(x)$$

   Since $e^{-ax}$ is never zero, multiplying by $e^{-ax}$ gives an equivalent equality: **$C'(x)=f(x)e^{-ax}$**.

2. **The attempt.** Let $g(x)=\lambda e^{2x}$. Then $g'(x)=2\lambda e^{2x}=2g(x)$, so $g'(x)-2g(x)=0$. To be a solution, this difference would have to be equal to $e^{2x}$, which is never zero. **No function of this form is a solution.**

   **Solving the equation.** Here ~a=2~ and $f(x)=e^{2x}$, so:

   $$C'(x)=e^{2x}e^{-2x}=1$$

   The possible functions are $C(x)=x+K$, where ~K~ is a real number. **The solutions are the functions $x\mapsto(x+K)e^{2x}$, where ~K~ is a real number.**

3. **Solving the equation.** Here ~a=-1~, so $e^{-ax}=e^x$ and:

   $$C'(x)=\dfrac{1}{1+e^x}\times e^x=\dfrac{e^x}{1+e^x}$$

   With $u(x)=1+e^x$, we have $u'(x)=e^x$ and ~u(x)>0~: we recognise the form $\dfrac{u'}{u}$, which has $\ln(u)$ as an antiderivative. So $C(x)=\ln(1+e^x)+K$, where ~K~ is a real number. **The solutions are the functions $x\mapsto e^{-x}\left(\ln(1+e^x)+K\right)$, where ~K~ is a real number.**

   **The limit.** The product $e^{-x}\times\ln(1+e^x)$ is an indeterminate form "$0\times\infty$" at $+\infty$. Write $1+e^x=e^x(e^{-x}+1)$, a product of two strictly positive factors:

   $$\begin{align*} \ln(1+e^x) &= \ln(e^x)+\ln(1+e^{-x}) \\ &= x+\ln(1+e^{-x}) \end{align*}$$

   So a solution ~y~ can be written:

   $$y(x)=\dfrac{x}{e^x}+e^{-x}\ln(1+e^{-x})+Ke^{-x}$$

   At $+\infty$:

   - $\dfrac{e^x}{x}$ tends to $+\infty$ (by the standard comparison of growth rates), so its reciprocal $\dfrac{x}{e^x}$ tends to ~0~;
   - $e^{-x}$ tends to ~0~, so $1+e^{-x}$ tends to ~1~, and $\ln(1+e^{-x})$ tends to $\ln(1)=0$, because the function $\ln$ is continuous at ~1~; the second term tends to ~0~;
   - $Ke^{-x}$ tends to ~0~, whatever the value of ~K~.

   **So all the solutions have limit ~0~ at $+\infty$.**

4.
   a. **The expression for ~q~.** Here ~a=-2~ and $f(t)=6e^{-t}$. Write $q(t)=C(t)e^{-2t}$, and:

      $$C'(t)=6e^{-t}e^{2t}=6e^t$$

      So $C(t)=6e^t+K$, where ~K~ is a real number, and $q(t)=6e^{-t}+Ke^{-2t}$. The condition $q(0)=0$ gives ~6+K=0~, so ~K=-6~:

      $$q(t)=6(e^{-t}-e^{-2t})$$

      **The maximum.** For every $t\geqslant0$:

      $$\begin{align*} q'(t) &= 6(-e^{-t}+2e^{-2t}) \\ &= 6e^{-t}(2e^{-t}-1) \end{align*}$$

      Since $6e^{-t}>0$, $q'(t)$ has the sign of $2e^{-t}-1$. Now $2e^{-t}-1>0$ is equivalent to $e^{-t}>\dfrac{1}{2}$, then to $-t>-\ln(2)$, so to $t<\ln(2)$. The function ~q~ is strictly increasing on $[0\,;\ln(2)]$, then strictly decreasing on $[\ln(2)\,;+\infty[$.

      At time $\ln(2)$, we have $e^{-t}=\dfrac{1}{2}$ and $e^{-2t}=\dfrac{1}{4}$:

      $$q(\ln(2))=6\left(\dfrac{1}{2}-\dfrac{1}{4}\right)=1.5$$

      The quantity is greatest at time **$\ln(2)\approx0.69$ h**, that is, after about ~42~ minutes, and is then **~1.5~ mg**.

   b. **The expression for ~q~.** Here ~a=-1~. Write $q(t)=C(t)e^{-t}$, and:

      $$C'(t)=6e^{-t}e^t=6$$

      So $C(t)=6t+K$ and $q(t)=(6t+K)e^{-t}$. The condition $q(0)=0$ gives ~K=0~, so $q(t)=6te^{-t}$.

      **The maximum.** For every $t\geqslant0$:

      $$q'(t)=6e^{-t}-6te^{-t}=6(1-t)e^{-t}$$

      Since $6e^{-t}>0$, $q'(t)$ has the sign of ~1-t~. The function ~q~ is strictly increasing on $[0\,;1]$, then strictly decreasing on $[1\,;+\infty[$. The quantity is greatest at time **~1~ h** and is equal to **$\dfrac{6}{e}\approx2.2$ mg**.

      **Comparison.** When elimination is slower, the maximum is higher and it is reached later.

      ```courbe
      x: 0 ; 8
      y: 0 ; 2.5
      grille: 1 ; 0.5
      f(x) = 6*(exp(-x)-exp(-2*x))   bleu
      g(x) = 6*x*exp(-x)   orange
      points: A(0.6931 ; 1.5), B(1 ; 2.2073)
      axes: x = t (h) ; y = q (mg)
      taille: grande
      description: Two curves start from the origin, go up, then come back down towards 0. The blue curve, for the first person, has its maximum at the point A, at 0.69 h, equal to 1.5 mg. The orange curve, for the second person, has its maximum at the point B, at 1 h, equal to about 2.2 mg.
      ```

      In blue, the first person; in orange, the second.
