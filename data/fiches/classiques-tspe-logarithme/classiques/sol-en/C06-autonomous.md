To compare ~a^b~ and ~b^a~, we compare their logarithms $b\ln(a)$ and $a\ln(b)$, then divide by ~ab~: we get the numbers ~f(a)~ and ~f(b)~.

1. **Limit at ~0~.** As ~x~ tends to ~0~ with ~x>0~, $\dfrac{1}{x}$ tends to $+\infty$ and $\ln(x)$ tends to $-\infty$. By product, **~f(x)~ tends to $-\infty$**: the line with equation ~x=0~ is a vertical asymptote to the curve.

   **Limit at $+\infty$.** This is an indeterminate form of the type "$\dfrac{\infty}{\infty}$". By comparison of growth rates, **~f(x)~ tends to ~0~**: the line with equation ~y=0~ is a horizontal asymptote to the curve at $+\infty$.

   **Variations.** For every ~x>0~:

   $$f'(x)=\dfrac{\frac{1}{x}\times x-\ln(x)\times1}{x^2}=\dfrac{1-\ln(x)}{x^2}$$

   Since ~x^2>0~, ~f'(x)~ has the sign of $1-\ln(x)$. Now $\ln$ is strictly increasing and $\ln(\mathrm{e})=1$, so ~f'(x)>0~ if and only if $x<\mathrm{e}$.

   ```variation
   variable: x
   domain: 0, \mathrm{e}, +inf

   sign: f'(x)
     0: ||
     0,\mathrm{e}: +
     \mathrm{e}: z
     \mathrm{e},+inf: -

   variation: f(x)
     0: ||, right, -inf, bottom
     \mathrm{e}: \dfrac{1}{\mathrm{e}}, top
     +inf: 0, bottom
   ```

   **The function ~f~ is strictly increasing on $]0\,;\mathrm{e}]$, strictly decreasing on $[\mathrm{e}\,;+\infty[$.** Its maximum $\dfrac{1}{\mathrm{e}}$ is reached only at $\mathrm{e}$. Moreover, ~f(1)=0~.

   ```courbe
   x: 0 ; 10
   y: -1 ; 0.6
   grille: 1 ; 0.2
   f(x) = ln(x)/x   bleu   nom=\mathcal{C}_f
   taille: grande
   description: The curve of f, in blue, rises from minus infinity near the y-axis, meets the x-axis at 1, reaches its maximum at e, then slowly comes back down towards 0.
   ```

2. Let ~a>0~ and ~b>0~. The function $\ln$ is strictly increasing and both powers are strictly positive:

   $$\begin{align*} a^b>b^a &\iff b\ln(a)>a\ln(b) \\ &\iff \dfrac{\ln(a)}{a}>\dfrac{\ln(b)}{b} \end{align*}$$

   We divided by ~ab~, which is strictly positive. Thus $a^b>b^a$ if and only if ~f(a)>f(b)~.

   The maximum of ~f~ is reached only at $\mathrm{e}$ and $\pi\ne\mathrm{e}$, so $f(\mathrm{e})>f(\pi)$. **So $\mathrm{e}^{\pi}$ is greater than $\pi^{\mathrm{e}}$.** We check: $\mathrm{e}^{\pi}\approx23.14$ and $\pi^{\mathrm{e}}\approx22.46$.

3. In the same way, $a^b=b^a$ if and only if ~f(a)=f(b)~.

   If $a\geqslant\mathrm{e}$, then ~a~ and ~b~ are in $[\mathrm{e}\,;+\infty[$, where ~f~ is strictly decreasing. Since ~a<b~, ~f(a)>f(b)~: there is no solution. So $a<\mathrm{e}$, that is ~a=1~ or ~a=2~.

   **If ~a=1~**, then ~f(a)=0~, but ~b>1~, so ~f(b)>0~: there is no solution.

   **If ~a=2~**, then $b\geqslant3$, so ~b~ is in $[\mathrm{e}\,;+\infty[$. Now:

   $$f(4)=\dfrac{\ln(2^2)}{4}=\dfrac{2\ln(2)}{4}=\dfrac{\ln(2)}{2}=f(2)$$

   Since ~f~ is strictly decreasing on $[\mathrm{e}\,;+\infty[$, it takes this value there only once: ~b=4~.

   **The only pair is $(2\,;4)$**: $2^4=4^2=16$.
