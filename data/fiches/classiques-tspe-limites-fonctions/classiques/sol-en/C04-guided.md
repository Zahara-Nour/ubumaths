We bring each limit back to that of an exponential, by introducing a new variable. Near ~0~, the comparison of growth rates does the rest.

1.
   a. Let $X=-\dfrac{1}{x}$, so $u(x)=\mathrm{e}^X$.

      **With ~x>0~**: as ~x~ tends to ~0~, ~X~ tends to $-\infty$. But $\mathrm{e}^X$ tends to ~0~ as ~X~ tends to $-\infty$. By composition:

      $$\lim\limits_{x \to 0,\ x>0} u(x)=0$$

      **With ~x<0~**: as ~x~ tends to ~0~, ~X~ tends to $+\infty$. But $\mathrm{e}^X$ tends to $+\infty$ as ~X~ tends to $+\infty$. By composition:

      $$\lim\limits_{x \to 0,\ x<0} u(x)=+\infty$$

      **The line with equation ~x=0~ is a vertical asymptote to the curve of ~u~**, on the left-hand side only.
   b. As ~x~ tends to $+\infty$ or to $-\infty$, $X=-\dfrac{1}{x}$ tends to ~0~. But $\mathrm{e}^X$ tends to $\mathrm{e}^0=1$ as ~X~ tends to ~0~. By composition, **~u(x)~ tends to ~1~ at $+\infty$ and at $-\infty$**. The line with equation ~y=1~ is a horizontal asymptote to the curve of ~u~ at $+\infty$ and at $-\infty$.

2.
   a. Since ~0<a<b~ and the reciprocal function is strictly decreasing on $]0\,;+\infty[$, we have $\dfrac{1}{a}>\dfrac{1}{b}$, so $-\dfrac{1}{a}<-\dfrac{1}{b}$. The exponential function is strictly increasing, so ~f(a)<f(b)~. **The function ~f~ is strictly increasing on $]0\,;+\infty[$.**
   b. Let ~x>0~. An exponential is strictly positive, so ~f(x)>0~. Moreover, $-\dfrac{1}{x}<0$ and the exponential function is strictly increasing, so $f(x)<\mathrm{e}^0=1$. Hence **~0<f(x)<1~**.
   c. $f(0.1)=\mathrm{e}^{-10}\approx4.5\times10^{-5}$. Moreover, ~f~ is increasing on $]0\,;+\infty[$, so for every ~x~ in $]0\,;0.07]$:

      $$f(x)\leqslant f(0.07)\approx6.2\times10^{-7}$$

      So **$f(x)<10^{-6}$**. On a screen, the curve cannot be told apart from the ~x~-axis.

3.
   a. Since $x=\dfrac{1}{X}$, we have $x^n=\dfrac{1}{X^n}$ and $f(x)=\mathrm{e}^{-X}=\dfrac{1}{\mathrm{e}^X}$. So:

      $$\dfrac{f(x)}{x^n}=\dfrac{X^n}{\mathrm{e}^X}$$

      As ~x~ tends to ~0~ with ~x>0~, ~X~ tends to $+\infty$. By comparison of growth rates, $\dfrac{\mathrm{e}^X}{X^n}$ tends to $+\infty$, so its reciprocal tends to ~0~. By composition:

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{f(x)}{x^n}=0$$

      Written with ~x~, this was an indeterminate form of the type “$\dfrac{0}{0}$”.
   b. The open interval with endpoints ~-1~ and ~1~ contains the limit ~0~. By definition, it contains $\dfrac{f(x)}{x^n}$ for every ~x>0~ close enough to ~0~. For these real numbers, $\dfrac{f(x)}{x^n}<1$. We multiply by ~x^n~, which is strictly positive: **$f(x)<x^n$**.
   c. We use a calculator.

      For $x=\dfrac{1}{20}$, $f(x)=\mathrm{e}^{-20}\approx2.1\times10^{-9}$ and $x^{10}\approx9.8\times10^{-14}$: ~f(x)~ is **greater** than ~x^{10}~.

      For $x=\dfrac{1}{50}$, $f(x)=\mathrm{e}^{-50}\approx1.9\times10^{-22}$ and $x^{10}\approx1.0\times10^{-17}$: ~f(x)~ is **less** than ~x^{10}~.

      **This is not contradictory**: the result of question 3) b) holds for ~x~ “close enough to ~0~”. For ~n=10~, the number $\dfrac{1}{20}$ is not yet close enough.

      ```courbe
      x: -0.2 ; 0.6
      y: -0.02 ; 0.2
      grille: 0.1 ; 0.05
      z(x) = 0*sqrt(-x)   bleu
      f(x) = e^(-1/x)+0*sqrt(x)   bleu
      g(x) = x^2   rouge pointillé
      h(x) = x^3   vert pointillé
      description: The curve of f, in blue, coincides with the x-axis up to about 0.1. It stays below that of x², dotted in red, and goes below that of x³, dotted in green, to the left of about 0.22.
      ```

      In blue, the curve of ~f~; dotted, those of ~x^2~ (red, the highest to the right of the origin) and ~x^3~ (green). The curve of ~f~ crosses that of ~x^3~ near ~x=0.22~, then, moving towards ~0~, goes below it.

   d. If $n\leqslant9$, then $\dfrac{x^{10}}{x^n}=x^{10-n}$, with an exponent at least equal to ~1~: the quotient tends to ~0~. If ~n=10~, it is always ~1~. If $n\geqslant11$, it is equal to $\dfrac{1}{x^{n-10}}$ and tends to $+\infty$. **Only the integers from ~1~ to ~9~ are suitable.** For ~f~, on the other hand, all the integers are suitable: ~f~ is flatter at ~0~ than every power.

4. **With ~x>0~.** The rate of change is $\dfrac{f(x)-f(0)}{x-0}=\dfrac{f(x)}{x}$. By question 3) a) with ~n=1~, it tends to ~0~.

   **With ~x<0~.** We have ~f(x)=0~, so the rate of change is equal to ~0~: it also tends to ~0~.

   The rate of change has the same finite limit on both sides. So **~f~ is differentiable at ~0~ and ~f'(0)=0~**: the tangent to the curve at the origin is the ~x~-axis.

5.
   a. The numbers ~f(x)~ and ~f(1-x)~ are positive or zero. If ~x>0~, then ~f(x)>0~. If $x\leqslant0$, then $1-x\geqslant1$, so ~f(1-x)>0~. In both cases, ~f(x)+f(1-x)>0~: the denominator is never zero and **~s(x)~ exists for every real number ~x~**.

      If $x\leqslant0$, then ~f(x)=0~, so **~s(x)=0~**. If $x\geqslant1$, then $1-x\leqslant0$, so ~f(1-x)=0~ and $s(x)=\dfrac{f(x)}{f(x)}$, that is **~s(x)=1~**.
   b. When we replace ~x~ by ~1-x~, the number ~1-x~ becomes ~x~. So:

      $$s(1-x)=\dfrac{f(1-x)}{f(1-x)+f(x)}$$

      The two fractions have the same denominator. The sum of their numerators is this denominator, so **~s(x)+s(1-x)=1~**. For $x=\dfrac{1}{2}$, we obtain $2s\left(\dfrac{1}{2}\right)=1$, so $s\left(\dfrac{1}{2}\right)=\dfrac{1}{2}$.

      We then calculate:

      $$\begin{align*} s(0.2) &= \dfrac{\mathrm{e}^{-5}}{\mathrm{e}^{-5}+\mathrm{e}^{-1.25}}\approx0.023 \\ s(0.3) &= \dfrac{f(0.3)}{f(0.3)+f(0.7)}\approx0.130 \end{align*}$$

   c. Let ~x~ be a real number in $\left]0\,;\dfrac{1}{2}\right]$. Then ~f(x)>0~ and the denominator is strictly positive, so ~s(x)>0~. Moreover, $1-x\geqslant\dfrac{1}{2}$ and ~f~ is increasing on $]0\,;+\infty[$, so:

      $$f(x)+f(1-x)\geqslant f\left(\dfrac{1}{2}\right)=\mathrm{e}^{-2}$$

      We divide ~f(x)~, which is positive, by these two numbers: $s(x)\leqslant\dfrac{f(x)}{\mathrm{e}^{-2}}=\mathrm{e}^2f(x)$. So **$0<s(x)\leqslant\mathrm{e}^2f(x)$**.
   d. For every ~x~ in $\left]0\,;\dfrac{1}{2}\right]$, we divide by ~x^n~, which is strictly positive:

      $$0<\dfrac{s(x)}{x^n}\leqslant\mathrm{e}^2\times\dfrac{f(x)}{x^n}$$

      By question 3) a), the right-hand side tends to ~0~. By the squeeze theorem:

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{s(x)}{x^n}=0$$

      So at the start, the brightness stays smaller than every power of ~x~: the picture leaves black **without any jolt**. The equality ~1-s(x)=s(1-x)~ shows that the end mirrors the start: as ~x~ approaches ~1~, the gap ~1-s(x)~ from full light behaves like ~s~ near ~0~. **The end is as smooth as the beginning.**

      ```courbe
      x: -0.5 ; 1.5
      y: -0.2 ; 1.2
      grille: 0.5 ; 0.2
      f(x) = 0*sqrt(-x)   bleu
      s(x) = e^(-1/x)/(e^(-1/x)+e^(-1/(1-x)))+0*sqrt(x)*sqrt(1-x)   bleu
      g(x) = 1+0*sqrt(x-1)   bleu
      axes: x = time (s) ; y = brightness
      description: The curve of s is 0 up to x = 0, rises gently from 0 to 1 between 0 and 1 through the point (0.5 ; 0.5), then is 1.
      ```

      The curve of ~s~ is symmetrical about the point $(0.5\,;0.5)$.
