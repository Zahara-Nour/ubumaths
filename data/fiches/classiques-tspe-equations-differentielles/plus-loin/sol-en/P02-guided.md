We replace the unknown ~y~ with the unknown ~C~. The equation for ~C~ contains only $C'$: we just have to find antiderivatives.

1.
   a. The function ~C~ is the product of ~y~ and $x\mapsto e^{-ax}$, both differentiable on ~I~: it is **differentiable on ~I~**. Moreover, for every ~x~ in ~I~:

      $$\begin{align*} C(x)e^{ax} &= y(x)e^{-ax}e^{ax} \\ &= y(x)e^0 \\ &= y(x) \end{align*}$$

   b. Differentiate the product $y(x)=C(x)e^{ax}$:

      $$\begin{align*} y'(x) &= C'(x)e^{ax}+C(x)\times ae^{ax} \\ &= C'(x)e^{ax}+ay(x) \end{align*}$$

      So **$y'(x)-ay(x)=C'(x)e^{ax}$**.

   c. The function ~y~ is a solution if, and only if, $y'(x)-ay(x)=f(x)$ for every ~x~ in ~I~, that is, by question b):

      $$C'(x)e^{ax}=f(x)$$

      Since $e^{-ax}$ is never zero, multiplying by $e^{-ax}$ gives an equivalent equality: **$C'(x)=f(x)e^{-ax}$**.

2.
   a. Here ~a=2~ and $f(x)=e^{3x}$, so:

      $$C'(x)=e^{3x}e^{-2x}=e^x$$

      The antiderivatives of the exponential function on $\mathbb{R}$ are the functions $C(x)=e^x+K$, where ~K~ is a real number. Go back to ~y~:

      $$y(x)=(e^x+K)e^{2x}=e^{3x}+Ke^{2x}$$

      **The solutions are the functions $x\mapsto e^{3x}+Ke^{2x}$, where ~K~ is a real number.**

   b. Let $g(x)=\lambda e^{2x}$. Then $g'(x)=2\lambda e^{2x}=2g(x)$, so $g'(x)-2g(x)=0$. To be a solution, this difference would have to be equal to $e^{2x}$, which is never zero. **No function of this form is a solution.**

   c. Here ~a=2~ and $f(x)=e^{2x}$, so:

      $$C'(x)=e^{2x}e^{-2x}=1$$

      The possible functions are $C(x)=x+K$, where ~K~ is a real number. **The solutions are the functions $x\mapsto(x+K)e^{2x}$, where ~K~ is a real number.** The method produced the factor ~x~, which was missing from the previous attempt.

3.
   a. Here ~a=-1~, so $e^{-ax}=e^x$ and:

      $$C'(x)=\dfrac{1}{1+e^x}\times e^x=\dfrac{e^x}{1+e^x}$$

      With $u(x)=1+e^x$, we have $u'(x)=e^x$ and ~u(x)>0~: we recognise the form $\dfrac{u'}{u}$, which has $\ln(u)$ as an antiderivative. So $C(x)=\ln(1+e^x)+K$, where ~K~ is a real number.

      **The solutions are the functions $x\mapsto e^{-x}\left(\ln(1+e^x)+K\right)$, where ~K~ is a real number.**

   b. For every real number ~x~, we have $1+e^x=e^x(e^{-x}+1)$. Both factors are strictly positive, so:

      $$\begin{align*} \ln(1+e^x) &= \ln(e^x)+\ln(1+e^{-x}) \\ &= x+\ln(1+e^{-x}) \end{align*}$$

   c. The product $e^{-x}\times\ln(1+e^x)$ is an indeterminate form "$0\times\infty$" at $+\infty$. Use question b):

      $$y(x)=\dfrac{x}{e^x}+e^{-x}\ln(1+e^{-x})+Ke^{-x}$$

      At $+\infty$:

      - $\dfrac{e^x}{x}$ tends to $+\infty$ (by the standard comparison of growth rates), so its reciprocal $\dfrac{x}{e^x}$ tends to ~0~;
      - $e^{-x}$ tends to ~0~, so $1+e^{-x}$ tends to ~1~, and $\ln(1+e^{-x})$ tends to $\ln(1)=0$, because the function $\ln$ is continuous at ~1~; the second term tends to ~0~;
      - $Ke^{-x}$ tends to ~0~, whatever the value of ~K~.

      **So all the solutions have limit ~0~ at $+\infty$.**

4.
   a. Here ~a=-2~ and $f(t)=6e^{-t}$. Write $q(t)=C(t)e^{-2t}$, and:

      $$C'(t)=6e^{-t}e^{2t}=6e^t$$

      So $C(t)=6e^t+K$, where ~K~ is a real number, and $q(t)=6e^{-t}+Ke^{-2t}$. The condition $q(0)=0$ gives ~6+K=0~, so ~K=-6~:

      $$\mathbf{q(t)=6(e^{-t}-e^{-2t})}$$

   b. For every $t\geqslant0$:

      $$\begin{align*} q'(t) &= 6(-e^{-t}+2e^{-2t}) \\ &= 6e^{-t}(2e^{-t}-1) \end{align*}$$

      Since $6e^{-t}>0$, $q'(t)$ has the sign of $2e^{-t}-1$. Now $2e^{-t}-1>0$ is equivalent to $e^{-t}>\dfrac{1}{2}$, then to $-t>-\ln(2)$, so to $t<\ln(2)$.

      The function ~q~ is **strictly increasing on $[0\,;\ln(2)]$, then strictly decreasing on $[\ln(2)\,;+\infty[$**. The quantity is greatest at time **$\ln(2)\approx0.69$ h**, that is, after about ~42~ minutes. At this time, $e^{-t}=\dfrac{1}{2}$, so $e^{-2t}=\left(e^{-t}\right)^2=\dfrac{1}{4}$:

      $$q(\ln(2))=6\left(\dfrac{1}{2}-\dfrac{1}{4}\right)=1.5$$

      The maximum quantity is **~1.5~ mg**.

   c. Here ~a=-1~. Write $q(t)=C(t)e^{-t}$, and:

      $$C'(t)=6e^{-t}e^t=6$$

      So $C(t)=6t+K$ and $q(t)=(6t+K)e^{-t}$. The condition $q(0)=0$ gives ~K=0~:

      $$\mathbf{q(t)=6te^{-t}}$$

      For every $t\geqslant0$:

      $$q'(t)=6e^{-t}-6te^{-t}=6(1-t)e^{-t}$$

      Since $6e^{-t}>0$, $q'(t)$ has the sign of ~1-t~. The function ~q~ is **strictly increasing on $[0\,;1]$, then strictly decreasing on $[1\,;+\infty[$**. The quantity is greatest at time **~1~ h** and is equal to **$\dfrac{6}{e}\approx2.2$ mg**.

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

5.
   a. Let $g(x)=\dfrac{K}{x}$ for ~x>0~. Then:

      $$g'(x)=-\dfrac{K}{x^2}=-\dfrac{1}{x}\times\dfrac{K}{x}=-\dfrac{1}{x}\,g(x)$$

      **The function ~g~ is indeed a solution of $y'=-\dfrac{1}{x}\,y$.**

   b. The function $C(x)=x\,y(x)$ is differentiable on $]0\,;+\infty[$, as a product, and:

      $$C'(x)=y(x)+x\,y'(x)$$

      The function ~y~ is a solution if, and only if, $y'(x)+\dfrac{1}{x}\,y(x)=4x^2$ for every ~x>0~. Multiply by ~x~, which is not zero, to get an equivalent equality:

      $$x\,y'(x)+y(x)=4x^3$$

      that is, **$C'(x)=4x^3$**. The antiderivatives on $]0\,;+\infty[$ are $C(x)=x^4+K$, where ~K~ is a real number. Dividing by ~x~, **the solutions are the functions $x\mapsto x^3+\dfrac{K}{x}$, where ~K~ is a real number**.

   c. As ~x~ tends to ~0~ through positive values, $x^3$ tends to ~0~.

      - If ~K>0~, $\dfrac{K}{x}$ tends to $+\infty$, so the solution does too.
      - If ~K<0~, $\dfrac{K}{x}$ tends to $-\infty$, so the solution does too.
      - If ~K=0~, the solution is $x\mapsto x^3$, which tends to ~0~. **It is the only solution with a finite limit at ~0~.**
