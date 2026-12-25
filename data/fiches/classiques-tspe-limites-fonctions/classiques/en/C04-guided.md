Near ~0~, ~x^2~ is very small, ~x^3~ is even smaller, and so on. Can a function be smaller than all the powers of ~x~ at once?

1. For every non-zero real number ~x~, let $u(x)=\exp\left(-\dfrac{1}{x}\right)$.
   a. Determine the limit of ~u(x)~ as ~x~ tends to ~0~, first with ~x>0~, then with ~x<0~. Interpret the second one graphically.
   b. Determine the limits of ~u~ at $+\infty$ and at $-\infty$. Interpret them graphically.
2. We define a function ~f~ on $\mathbb{R}$: $f(x)=\exp\left(-\dfrac{1}{x}\right)$ if ~x>0~, and ~f(x)=0~ if $x\leqslant0$.
   a. Let ~a~ and ~b~ be two real numbers such that ~0<a<b~. Compare ~f(a)~ and ~f(b)~. Deduce whether ~f~ is increasing or decreasing on $]0\,;+\infty[$.
   b. Show that, for every real number ~x>0~, ~0<f(x)<1~.
   c. Calculate ~f(0.1)~, then check that $f(x)<10^{-6}$ for every ~x~ in $]0\,;0.07]$.
3. Against the powers. Let ~n~ be an integer, $n\geqslant1$.
   a. For ~x>0~, let $X=\dfrac{1}{x}$. Write $\dfrac{f(x)}{x^n}$ in terms of ~X~, then determine its limit as ~x~ tends to ~0~ with ~x>0~.
   b. Deduce that $f(x)<x^n$ for every ~x>0~ close enough to ~0~.
   c. Take ~n=10~. Compare ~f(x)~ and ~x^{10}~ for $x=\dfrac{1}{20}$, then for $x=\dfrac{1}{50}$. Is this contradictory?
   d. For which integers $n\geqslant1$ does the quotient $\dfrac{x^{10}}{x^n}$ tend to ~0~ as ~x~ tends to ~0~ with ~x>0~? What is the difference with ~f~?
4. Study the limit, as ~x~ tends to ~0~, of the rate of change of ~f~ between ~0~ and ~x~: first with ~x>0~, then with ~x<0~. Conclude about whether ~f~ is differentiable at ~0~, and about the tangent to the curve.
5. A perfectly smooth fade-in. At the start of a film, the picture goes from black (brightness ~0~) to full light (brightness ~1~). At time ~x~, in seconds, the brightness is:

   $$s(x)=\dfrac{f(x)}{f(x)+f(1-x)}$$

   a. Show that ~s(x)~ exists for every real number ~x~. Calculate ~s(x)~ for $x\leqslant0$, then for $x\geqslant1$.
   b. Show that ~s(x)+s(1-x)=1~ for every real number ~x~. Deduce $s\left(\dfrac{1}{2}\right)$. Calculate ~s(0.2)~ and ~s(0.3)~ to the nearest ~0.001~.
   c. Show that, for every ~x~ in $\left]0\,;\dfrac{1}{2}\right]$, $0<s(x)\leqslant\mathrm{e}^2f(x)$.
   d. Let ~n~ be an integer, $n\geqslant1$. Determine the limit of $\dfrac{s(x)}{x^n}$ as ~x~ tends to ~0~ with ~x>0~. Explain why the fade-in starts and ends without a jolt.
