We trap the exponential between two polynomials that get closer and closer together. At each step, the sign of a derivative is given by the inequality from the previous step.

1. We add up:

   $$\begin{align*} S_4 &= 1+1+\dfrac{1}{2}+\dfrac{1}{6}+\dfrac{1}{24}=\dfrac{65}{24} \\ S_5 &= \dfrac{65}{24}+\dfrac{1}{120}=\dfrac{326}{120}=\dfrac{163}{60} \end{align*}$$

   Let ~k~ be an integer from ~1~ to ~n~. Since $k!=k\times(k-1)!$, the term $\dfrac{x^k}{k!}$ has derivative:

   $$\dfrac{k\,x^{k-1}}{k!}=\dfrac{x^{k-1}}{(k-1)!}$$

   This is the previous term. The first term, ~1~, has derivative ~0~. So the terms of degree ~0~ to ~n-1~ are left: **$P_n'(x)=P_{n-1}(x)$**.

2. For ~n=0~: if ~x>=0~, $\mathrm{e}^x\geqslant\mathrm{e}^0=1=P_0(x)$, because the exponential is increasing.

   Let ~n>=1~. We suppose that $\mathrm{e}^x\geqslant P_{n-1}(x)$ for every ~x>=0~. Let $D_n(x)=\mathrm{e}^x-P_n(x)$. Then $D_n'(x)=\mathrm{e}^x-P_{n-1}(x)\geqslant0$, so $D_n$ is increasing on $[0\,;+\infty[$. Since $D_n(0)=1-1=0$, we have $D_n(x)\geqslant0$ for ~x>=0~, that is $\mathrm{e}^x\geqslant P_n(x)$.

   The inequality is true for ~n=0~ and passes from one integer to the next: step by step, **it is true for every natural number ~n~**.

3. Let $Q_n(x)=P_n(x)+\dfrac{3x^{n+1}}{(n+1)!}$.

   For ~n=0~, we have to prove that $\mathrm{e}^x\leqslant1+3x$ on $[0\,;1]$. Let $g(x)=\mathrm{e}^x-1-3x$. Then $g'(x)=\mathrm{e}^x-3\leqslant\mathrm{e}-3<0$, so ~g~ is decreasing and ~g(x)<=g(0)=0~: the inequality is true.

   Let ~n>=1~. The last term of $Q_n(x)$ has derivative $\dfrac{3(n+1)x^n}{(n+1)!}=\dfrac{3x^n}{n!}$, so:

   $$Q_n'(x)=P_{n-1}(x)+\dfrac{3x^n}{n!}=Q_{n-1}(x)$$

   We suppose that $\mathrm{e}^x\leqslant Q_{n-1}(x)$ for every ~x~ in $[0\,;1]$. The function $x\mapsto\mathrm{e}^x-Q_n(x)$ has a derivative less than or equal to ~0~, $\mathrm{e}^x-Q_{n-1}(x)$: it is decreasing on $[0\,;1]$. Its value at ~0~ is ~1-1=0~, so it is less than or equal to ~0~: $\mathrm{e}^x\leqslant Q_n(x)$.

   Step by step, **the upper bound is true for every natural number ~n~**.

4. For ~x=1~, the upper bound gives $\mathrm{e}\leqslant S_n+\dfrac{3}{(n+1)!}$. The lower bound, applied to the integer ~n+1~, gives:

   $$\mathrm{e}\geqslant S_{n+1}=S_n+\dfrac{1}{(n+1)!}>S_n$$

   So:

   $$0<\mathrm{e}-S_n\leqslant\dfrac{3}{(n+1)!}$$

   The quotient $\dfrac{3}{(n+1)!}$ decreases as ~n~ increases. It is about $8.3\times10^{-6}$ for ~n=8~ and $8.3\times10^{-7}$ for ~n=9~. So the smallest integer for which an accuracy of ~10^{-6}~ is guaranteed is **~n=9~**.

   To go from the reciprocal of $(k-1)!$ to that of ~k!~, we divide by ~k~:

   ```python
   def somme(n):
       s = 1
       t = 1
       for k in range(1, n + 1):
           t = t / k
           s = s + t
       return s
   ```

   `somme(10)` returns approximately ~2.718281801~, whereas $\mathrm{e}\approx2.718281828$: the difference is less than ~3*10^{-8}~.

   For ~n=10^6~, $\left(1+\dfrac{1}{n}\right)^n\approx2.718280469$: the difference from $\mathrm{e}$ is about $1.36\times10^{-6}$. With one million, an accuracy of ~10^{-6}~ has not yet been reached. **The sum of reciprocals of factorials is much faster**: nine divisions and nine additions are enough.
