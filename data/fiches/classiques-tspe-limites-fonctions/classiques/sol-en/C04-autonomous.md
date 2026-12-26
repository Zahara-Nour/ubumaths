We bring each limit back to that of an exponential, by introducing a new variable. Near ~0~, the comparison of growth rates does the rest.

1. Let $X=-\dfrac{1}{x}$, so $u(x)=\mathrm{e}^X$. We use composition of limits.

   **At $+\infty$ and at $-\infty$**: ~X~ tends to ~0~, and $\mathrm{e}^X$ tends to $\mathrm{e}^0=1$ as ~X~ tends to ~0~. So **~u(x)~ tends to ~1~**.

   **At ~0~, with ~x>0~**: ~X~ tends to $-\infty$, and $\mathrm{e}^X$ tends to ~0~ as ~X~ tends to $-\infty$. So:

   $$\lim\limits_{x \to 0,\ x>0} u(x)=0$$

   **At ~0~, with ~x<0~**: ~X~ tends to $+\infty$, and $\mathrm{e}^X$ tends to $+\infty$ as ~X~ tends to $+\infty$. So:

   $$\lim\limits_{x \to 0,\ x<0} u(x)=+\infty$$

   **The curve of ~u~ has two asymptotes**: the line with equation ~y=1~, horizontal, at $+\infty$ and at $-\infty$; the line with equation ~x=0~, vertical, on the left-hand side only.

2.
   a. For ~x>0~, let $X=\dfrac{1}{x}$. Then $x^n=\dfrac{1}{X^n}$ and $f(x)=\mathrm{e}^{-X}=\dfrac{1}{\mathrm{e}^X}$. So:

      $$\dfrac{f(x)}{x^n}=\dfrac{X^n}{\mathrm{e}^X}$$

      As ~x~ tends to ~0~ with ~x>0~, ~X~ tends to $+\infty$. By comparison of growth rates, $\dfrac{\mathrm{e}^X}{X^n}$ tends to $+\infty$, so its reciprocal tends to ~0~. By composition:

      $$\lim\limits_{x \to 0,\ x>0} \dfrac{f(x)}{x^n}=0$$

      Written with ~x~, this was an indeterminate form of the type “$\dfrac{0}{0}$”.

      The open interval with endpoints ~-1~ and ~1~ contains this limit ~0~. By definition, it contains $\dfrac{f(x)}{x^n}$ for every ~x>0~ close enough to ~0~. For these real numbers, $\dfrac{f(x)}{x^n}<1$. We multiply by ~x^n~, which is strictly positive: **$f(x)<x^n$**. Near ~0~, ~f~ ends up going below every power.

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

   b. **With ~x>0~**: the rate of change of ~f~ between ~0~ and ~x~ is $\dfrac{f(x)-f(0)}{x-0}=\dfrac{f(x)}{x}$. By question 2) a) with ~n=1~, it tends to ~0~.

      **With ~x<0~**: ~f(x)=0~, so the rate of change is equal to ~0~. It also tends to ~0~.

      The rate of change has the same finite limit on both sides. So **~f~ is differentiable at ~0~ and ~f'(0)=0~**: the tangent to the curve at the origin is the ~x~-axis.

3.
   a. The numbers ~f(x)~ and ~f(1-x)~ are positive or zero, because an exponential is strictly positive. If ~x>0~, then ~f(x)>0~. If $x\leqslant0$, then $1-x\geqslant1$, so ~f(1-x)>0~. In both cases, the denominator is strictly positive: **~s(x)~ exists for every real number ~x~**.

      If $x\leqslant0$, then ~f(x)=0~, so **~s(x)=0~**. If $x\geqslant1$, then $1-x\leqslant0$, so ~f(1-x)=0~ and **~s(x)=1~**.

      When we replace ~x~ by ~1-x~, the number ~1-x~ becomes ~x~. So:

      $$s(1-x)=\dfrac{f(1-x)}{f(1-x)+f(x)}$$

      The two fractions have the same denominator, and the sum of their numerators is this denominator. So **~s(x)+s(1-x)=1~**.
   b. We find a lower bound for the denominator. Let ~x~ be a real number in $\left]0\,;\dfrac{1}{2}\right]$. Then $1-x\geqslant\dfrac{1}{2}>0$. The reciprocal function is decreasing on $]0\,;+\infty[$, so $\dfrac{1}{1-x}\leqslant2$, hence $-\dfrac{1}{1-x}\geqslant-2$. The exponential function is increasing, so $f(1-x)\geqslant\mathrm{e}^{-2}$. Hence:

      $$f(x)+f(1-x)\geqslant\mathrm{e}^{-2}$$

      We deduce $0<s(x)\leqslant\dfrac{f(x)}{\mathrm{e}^{-2}}=\mathrm{e}^2f(x)$. We divide by ~x^n~, which is strictly positive:

      $$0<\dfrac{s(x)}{x^n}\leqslant\mathrm{e}^2\times\dfrac{f(x)}{x^n}$$

      By question 2) a), the right-hand side tends to ~0~. By the squeeze theorem:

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
