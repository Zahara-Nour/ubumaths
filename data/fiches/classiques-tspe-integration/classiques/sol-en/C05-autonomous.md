On each interval $[k\,;k+1]$, the area under the curve is between those of two rectangles. We then add these double inequalities.

1. Let ~k~ be an integer, $k\geqslant1$. The function $x\mapsto\dfrac{1}{x}$ is continuous and decreasing on $]0\,;+\infty[$, so $\dfrac{1}{k+1}\leqslant\dfrac{1}{x}\leqslant\dfrac{1}{k}$ for every ~x~ in $[k\,;k+1]$. We integrate from ~k~ to $k+1$, on an interval of length ~1~:

   $$\dfrac{1}{k+1}\leqslant\displaystyle\int_k^{k+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant\dfrac{1}{k}$$

   **Lower bound.** We add the right-hand inequalities for ~k~ from ~1~ to ~n~. The integrals follow one another, so their sum is $\displaystyle\int_1^{n+1}\dfrac{1}{x}\,\mathrm{d}x=\ln(n+1)$. So $\ln(n+1)\leqslant H_n$.

   **Upper bound.** For $n\geqslant2$, we add the left-hand inequalities for ~k~ from ~1~ to $n-1$: $H_n-1\leqslant\displaystyle\int_1^n\dfrac{1}{x}\,\mathrm{d}x=\ln(n)$. For ~n=1~, $H_1=1=1+\ln(1)$.

   **So $\ln(n+1)\leqslant H_n\leqslant1+\ln(n)$ for every $n\geqslant1$.**

   Since $\ln(n+1)$ tends to $+\infty$, **$H_n$ tends to $+\infty$**, by comparison. For $n\geqslant2$, $\ln(n)>0$ and $H_n\geqslant\ln(n+1)\geqslant\ln(n)$. We divide by $\ln(n)$:

   $$1\leqslant\dfrac{H_n}{\ln(n)}\leqslant1+\dfrac{1}{\ln(n)}$$

   By the squeeze theorem, **$\dfrac{H_n}{\ln(n)}$ tends to ~1~**.

   For $n=10^6$, $\ln(n+1)\approx13.816$ and $1+\ln(n)\approx14.816$. **So $13.8\leqslant H_n\leqslant14.9$**: the sum of a million terms is still less than ~15~.

2. The terms of $T_n$ are the numbers $\dfrac{1}{k}$, for ~k~ from $n+1$ to $2n$. We add the right-hand inequalities for these values of ~k~, then the left-hand ones for ~k~ from ~n~ to $2n-1$:

   $$\displaystyle\int_{n+1}^{2n+1}\dfrac{1}{x}\,\mathrm{d}x\leqslant T_n\leqslant\displaystyle\int_n^{2n}\dfrac{1}{x}\,\mathrm{d}x$$

   The left-hand integral is $\ln(2n+1)-\ln(n+1)$, and the right-hand one is $\ln(2n)-\ln(n)=\ln(2)$. So:

   $$\ln\left(\dfrac{2n+1}{n+1}\right)\leqslant T_n\leqslant\ln(2)$$

   Now $\dfrac{2n+1}{n+1}=2-\dfrac{1}{n+1}$ tends to ~2~, and the function $\ln$ is continuous at ~2~. By the squeeze theorem, **$T_n$ tends to $\ln(2)$**.

3. In $A_n$, the fractions with an even denominator are subtracted. We start from $H_{2n}$, where they are added, and subtract them twice:

   $$\begin{align*} A_n &= H_{2n}-2\left(\dfrac{1}{2}+\dfrac{1}{4}+\ldots+\dfrac{1}{2n}\right) \\ &= H_{2n}-\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{n}\right) \\ &= H_{2n}-H_n \end{align*}$$

   When the first ~n~ terms of $H_{2n}$ are subtracted from it, the terms from $\dfrac{1}{n+1}$ to $\dfrac{1}{2n}$ remain: **$A_n=T_n$**. By question 2), **$A_n$ tends to $\ln(2)$**. By changing every other sign, a sum that tends to $+\infty$ becomes a sum with a finite limit, about ~0.693~.
