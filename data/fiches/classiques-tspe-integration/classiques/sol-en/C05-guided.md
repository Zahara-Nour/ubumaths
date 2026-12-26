On each interval $[k\,;k+1]$, the area under the curve is between those of two rectangles. We then add these double inequalities.

1.
   a. The function $x\mapsto\dfrac{1}{x}$ is continuous and decreasing on $]0\,;+\infty[$. So, for every ~x~ in $[k\,;k+1]$, we have $\dfrac{1}{k+1}\leqslant\dfrac{1}{x}\leqslant\dfrac{1}{k}$. We integrate these inequalities from ~k~ to $k+1$. The interval has length ~1~, so the integrals of the two constants are $\dfrac{1}{k+1}$ and $\dfrac{1}{k}$. **This is the required result.**
   b. **Lower bound.** We add the right-hand inequalities, for ~k~ from ~1~ to ~n~. The integrals follow one another, so their sum is the integral from ~1~ to $n+1$:

      $$\displaystyle\int_1^{n+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant1+\dfrac{1}{2}+\ldots+\dfrac{1}{n}$$

      **So $\ln(n+1)\leqslant H_n$.**

      **Upper bound.** For $n\geqslant2$, we add the left-hand inequalities, for ~k~ from ~1~ to $n-1$:

      $$\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}\leqslant\displaystyle\int_1^n\dfrac{1}{x}\,\mathrm{d}x$$

      This is $H_n-1\leqslant\ln(n)$, **so $H_n\leqslant1+\ln(n)$**. For ~n=1~, we have $H_1=1$ and $1+\ln(1)=1$: the inequality is still true.

2.
   a. Since $\ln(n+1)$ tends to $+\infty$ and $H_n\geqslant\ln(n+1)$, **$H_n$ tends to $+\infty$**, by comparison.

      For $n\geqslant2$, $\ln(n)>0$ and $H_n\geqslant\ln(n+1)\geqslant\ln(n)$. We divide the double inequality by $\ln(n)$:

      $$1\leqslant\dfrac{H_n}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$$

      Now $\dfrac{1}{\ln(n)}$ tends to ~0~. By the squeeze theorem, **$\dfrac{H_n}{\ln(n)}$ tends to ~1~**: $H_n$ grows like the logarithm, so very slowly.
   b. We calculate $\ln(10^6+1)\approx13.816$ and $1+\ln(10^6)\approx14.816$. We round the first bound down and the second one up: **for $n=10^6$, $13.8\leqslant H_n\leqslant14.9$**.
   c. The inequalities guarantee that $H_n\geqslant20$ as soon as $\ln(n+1)\geqslant20$. Since the exponential function is strictly increasing, this is equivalent to $n\geqslant\mathrm{e}^{20}-1\approx485\,165\,194.4$. **So it is guaranteed from $n=485\,165\,195$ onwards.**

      If $n<\mathrm{e}^{19}$, then $\ln(n)<19$, so $H_n\leqslant1+\ln(n)<20$. **As long as $n<\mathrm{e}^{19}$, which is about $1.78\times10^8$, $H_n$ is strictly less than ~20~.**

3.
   a. The function $x\mapsto\dfrac{1}{\sqrt{x}}$ is continuous and decreasing on $]0\,;+\infty[$, so the same method applies:

      $$\dfrac{1}{\sqrt{k+1}}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{\sqrt{x}}\,\mathrm{d}x\leqslant\dfrac{1}{\sqrt{k}}$$

      An antiderivative of $\dfrac{1}{\sqrt{x}}$ is $2\sqrt{x}$. We add the right-hand inequalities for ~k~ from ~1~ to ~n~: $2\sqrt{n+1}-2\leqslant R_n$. For $n\geqslant2$, we add the left-hand ones for ~k~ from ~1~ to $n-1$: $R_n-1\leqslant2\sqrt{n}-2$. For ~n=1~, $R_1=1=2\sqrt{1}-1$. **So $2\sqrt{n+1}-2\leqslant R_n\leqslant2\sqrt{n}-1$.**

      For $n=10^6$, $2\sqrt{n}-1=1\,999$ and $2\sqrt{n+1}-2>2\sqrt{n}-2=1\,998$. **The sum $R_n$ is between $1\,998$ and $1\,999$.**
   b. The function $x\mapsto\dfrac{1}{x^2}$ is continuous and decreasing on $]0\,;+\infty[$, so $\dfrac{1}{(k+1)^2}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{x^2}\,\mathrm{d}x$. For $n\geqslant2$, we add these inequalities for ~k~ from ~1~ to $n-1$:

      $$U_n-1\leqslant\displaystyle\int_1^n\dfrac{1}{x^2}\,\mathrm{d}x=\left[-\dfrac{1}{x}\right]_1^n=1-\dfrac{1}{n}$$

      **So $U_n\leqslant2-\dfrac{1}{n}$.** This is also true for ~n=1~, because $U_1=1$.

      Moreover, $U_{n+1}-U_n=\dfrac{1}{(n+1)^2}>0$: the sequence $(U_n)$ is increasing. It is bounded above by ~2~. **An increasing sequence that is bounded above converges: $(U_n)$ converges.**

4. The terms of $T_n$ are the numbers $\dfrac{1}{k}$, for ~k~ from $n+1$ to $2n$.

   **Lower bound.** We add the right-hand inequalities of question 1) a), for ~k~ from $n+1$ to $2n$:

   $$\displaystyle\int_{n+1}^{2n+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant T_n$$

   This integral is $\ln(2n+1)-\ln(n+1)=\ln\left(\dfrac{2n+1}{n+1}\right)$.

   **Upper bound.** We add the left-hand inequalities, for ~k~ from ~n~ to $2n-1$:

   $$T_n\leqslant\displaystyle\int_n^{2n}\dfrac{1}{x}\,\mathrm{d}x=\ln(2n)-\ln(n)=\ln(2)$$

   **So $\ln\left(\dfrac{2n+1}{n+1}\right)\leqslant T_n\leqslant\ln(2)$.**

   Now $\dfrac{2n+1}{n+1}=2-\dfrac{1}{n+1}$ tends to ~2~, and the function $\ln$ is continuous at ~2~: the left-hand bound tends to $\ln(2)$. By the squeeze theorem, **$T_n$ tends to $\ln(2)$**.

5.
   a. In $A_n$, the fractions with an even denominator are subtracted. We start from $H_{2n}$, where they are added, and subtract them twice:

      $$\begin{align*} A_n &= H_{2n}-2\left(\dfrac{1}{2}+\dfrac{1}{4}+\ldots+\dfrac{1}{2n}\right) \\ &= H_{2n}-\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{n}\right) \end{align*}$$

      **So $A_n=H_{2n}-H_n$.** When the first ~n~ terms of $H_{2n}$ are subtracted from it, the terms from $\dfrac{1}{n+1}$ to $\dfrac{1}{2n}$ remain. **So $A_n=T_n$, and by question 4), $A_n$ tends to $\ln(2)$.**
   b. At rank ~k~, we add $\dfrac{1}{2k-1}$ and subtract $\dfrac{1}{2k}$:

      ```python
      def alternee(n):
          A = 0
          for k in range(1, n + 1):
              A = A + 1/(2*k - 1) - 1/(2*k)
          return A
      ```

      **We obtain $A_{1000}\approx0.69290$, and $\ln(2)\approx0.69315$**: the difference is less than ~0.0003~, and $A_n$ is indeed less than $\ln(2)$.
