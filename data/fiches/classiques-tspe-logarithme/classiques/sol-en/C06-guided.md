We take the logarithm of the powers to be compared: everything then comes down to the variations of the function ~f~.

1.
   a. **At ~0~.** We write $f(x)=\dfrac{1}{x}\times\ln(x)$. As ~x~ tends to ~0~ with ~x>0~, $\dfrac{1}{x}$ tends to $+\infty$ and $\ln(x)$ tends to $-\infty$. By product:

      $$\lim\limits_{x \to 0,\ x>0} f(x)=-\infty$$

      **The line with equation ~x=0~ is a vertical asymptote to the curve of ~f~.**

      **At $+\infty$.** This is an indeterminate form of the type "$\dfrac{\infty}{\infty}$". By comparison of growth rates:

      $$\lim\limits_{x \to +\infty} f(x)=0$$

      **The line with equation ~y=0~ is a horizontal asymptote to the curve of ~f~ at $+\infty$.**
   b. We differentiate a quotient of two functions differentiable on $]0\,;+\infty[$:

      $$f'(x)=\dfrac{\frac{1}{x}\times x-\ln(x)\times1}{x^2}=\dfrac{1-\ln(x)}{x^2}$$

      Since ~x^2>0~, ~f'(x)~ has the sign of $1-\ln(x)$. The function $\ln$ is strictly increasing and $\ln(\mathrm{e})=1$, so $1-\ln(x)>0$ if and only if $x<\mathrm{e}$.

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

      **The function ~f~ is strictly increasing on $]0\,;\mathrm{e}]$, strictly decreasing on $[\mathrm{e}\,;+\infty[$.** Its maximum is $f(\mathrm{e})=\dfrac{1}{\mathrm{e}}$, reached only at $\mathrm{e}$.

2.
   a. The function $\ln$ is strictly increasing and both powers are strictly positive:

      $$\begin{align*} a^b>b^a &\iff b\ln(a)>a\ln(b) \\ &\iff \dfrac{\ln(a)}{a}>\dfrac{\ln(b)}{b} \end{align*}$$

      We divided by ~ab~, which is strictly positive. **This is indeed ~f(a)>f(b)~.** Similarly, $a^b=b^a$ if and only if ~f(a)=f(b)~.
   b. We take $a=\mathrm{e}$ and $b=\pi$. The maximum of ~f~ is reached only at $\mathrm{e}$, and $\pi\ne\mathrm{e}$, so $f(\mathrm{e})>f(\pi)$. **Thus $\mathrm{e}^{\pi}>\pi^{\mathrm{e}}$.** The calculator confirms this: $\mathrm{e}^{\pi}\approx23.14$ and $\pi^{\mathrm{e}}\approx22.46$.
   c. Let ~x>0~ be different from $\mathrm{e}$. The reasoning is the same: $f(\mathrm{e})>f(x)$. From question 2) a), with $a=\mathrm{e}$ and ~b=x~, **$\mathrm{e}^x>x^{\mathrm{e}}$**.
   d. We have $\mathrm{e}<2026<2027$ and ~f~ is strictly decreasing on $[\mathrm{e}\,;+\infty[$, so ~f(2026)>f(2027)~. **Thus $2026^{2027}>2027^{2026}$**: from $\mathrm{e}$ onwards, the smaller number, with the greater exponent, wins.

3.
   a. From question 2) a), $a^b=b^a$ is equivalent to **~f(a)=f(b)~**. Suppose $a\geqslant\mathrm{e}$. Then ~a~ and ~b~ are in $[\mathrm{e}\,;+\infty[$, where ~f~ is strictly decreasing. Since ~a<b~, we would have ~f(a)>f(b)~: this is a contradiction. So $a<\mathrm{e}$. Now $\mathrm{e}\approx2.72$: **~a=1~ or ~a=2~**.
   b. If ~a=1~, then ~f(a)=0~. But ~b>1~, so $\ln(b)>0$ and ~f(b)>0~. The equality ~f(a)=f(b)~ is false: **~a=1~ is impossible**.
   c. We calculate:

      $$f(4)=\dfrac{\ln(2^2)}{4}=\dfrac{2\ln(2)}{4}=\dfrac{\ln(2)}{2}=f(2)$$

      If ~a=2~, then $b\geqslant3$, so ~b~ is in $[\mathrm{e}\,;+\infty[$. The function ~f~ is strictly decreasing there: it takes the value ~f(2)~ only once, at ~4~. So ~b=4~.

      **The only solution is ~a=2~, ~b=4~.** Indeed, $2^4=4^2=16$.

4. For every integer $n\geqslant1$, $\ln\left(n^{\frac{1}{n}}\right)=\dfrac{1}{n}\ln(n)=f(n)$. Since $\ln$ is strictly increasing, the greatest of these numbers is the one for which ~f(n)~ is greatest.

   The function ~f~ is strictly increasing on $]0\,;\mathrm{e}]$, so ~f(1)<f(2)~. It is strictly decreasing on $[\mathrm{e}\,;+\infty[$, so ~f(n)<f(3)~ for every $n\geqslant4$. It remains to compare ~f(2)~ and ~f(3)~.

   Now ~2^3=8~ and ~3^2=9~, so ~2^3<3^2~. From question 2) a), ~f(2)<f(3)~. **The greatest is $3^{\frac{1}{3}}\approx1.442$.**

5. The function ~f~ is differentiable, so continuous, on $]0\,;+\infty[$. We apply the intermediate value theorem, in the strictly monotonic case, on each of the two intervals.

   **On $]0\,;\mathrm{e}]$**, ~f~ is continuous and strictly increasing, with limit $-\infty$ at ~0~, and $f(\mathrm{e})=\dfrac{1}{\mathrm{e}}$. The equation ~f(x)=k~ has a unique solution if $k\leqslant\dfrac{1}{\mathrm{e}}$, and none otherwise.

   **On $[\mathrm{e}\,;+\infty[$**, ~f~ is continuous and strictly decreasing, from $\dfrac{1}{\mathrm{e}}$ to its limit ~0~, which is not reached because ~f(x)>0~. The equation has a unique solution if $0<k\leqslant\dfrac{1}{\mathrm{e}}$, and none otherwise.

   For $k=\dfrac{1}{\mathrm{e}}$, the two solutions are the same number $\mathrm{e}$. **Summary:**

   | value of $k$ | solutions |
   | --- | --- |
   | $k\leqslant0$ | one |
   | $0<k<\dfrac{1}{\mathrm{e}}$ | two |
   | $k=\dfrac{1}{\mathrm{e}}$ | one |
   | $k>\dfrac{1}{\mathrm{e}}$ | none |

   On the graph, the dotted line has equation ~y=f(2)~. It meets the curve at ~2~ and at ~4~: these are the two integer solutions of question 3).

   ```courbe
   x: 0 ; 10
   y: -1 ; 0.6
   grille: 1 ; 0.2
   f(x) = ln(x)/x   bleu
   h(x) = ln(2)/2   rouge pointillé
   points: A(2 ; f(2)), B(4 ; f(4))
   taille: grande
   description: The curve of f, in blue, rises from minus infinity near the y-axis, meets the x-axis at 1, reaches its maximum at e, then slowly comes back down towards 0. The dotted red horizontal line meets it at the points A and B, with x-coordinates 2 and 4.
   ```
