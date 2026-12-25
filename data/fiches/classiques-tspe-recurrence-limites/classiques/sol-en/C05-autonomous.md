We first look for the only possible limit, then we prove that the distance between ~q_n~ and this number is bounded above by a geometric sequence that tends to ~0~.

1. The equation ~x^2=x+1~ can be written ~x^2-x-1=0~. Its discriminant is ~5~ and its solutions are $\dfrac{1-\sqrt{5}}{2}<0$ and $\dfrac{1+\sqrt{5}}{2}>0$. So **$\Phi=\dfrac{1+\sqrt{5}}{2}$**.

   We have ~F_2-F_1=0~ and, for every integer ~n>=1~, ~F_{n+2}-F_{n+1}=F_n>0~. So the sequence ~(F_n)~ is increasing. For every integer ~n>=1~, $F_{n+1}\geqslant F_n>0$, so $q_n\geqslant1$. Moreover:

   $$\begin{align*} q_{n+1} &= \dfrac{F_{n+1}+F_n}{F_{n+1}} \\ &= 1+\dfrac{F_n}{F_{n+1}} \\ &= 1+\dfrac{1}{q_n} \end{align*}$$

   Suppose that ~(q_n)~ converges to a real number $\ell$. Since $q_n\geqslant1$ for every ~n~, we have $\ell\geqslant1$ in the limit. The sequence with general term ~q_{n+1}~ also tends to $\ell$, and $1+\dfrac{1}{q_n}$ tends to $1+\dfrac{1}{\ell}$. A sequence has only one limit, so $\ell=1+\dfrac{1}{\ell}$, then $\ell^2=\ell+1$. The only positive solution of this equation is $\Phi$, so $\ell=\Phi$.

   **This is not enough**: we assumed that the sequence converges, we did not prove it.

2. We have $\Phi^2=\Phi+1$. We divide by $\Phi$, which is not zero: $\Phi=1+\dfrac{1}{\Phi}$. So, for every integer ~n>=1~:

   $$\begin{align*} q_{n+1}-\Phi &= \dfrac{1}{q_n}-\dfrac{1}{\Phi} \\ &= \dfrac{\Phi-q_n}{\Phi\times q_n} \end{align*}$$

   Since $q_n\geqslant1$, we have $\Phi\times q_n\geqslant\Phi>0$. Taking absolute values:

   $$\left|q_{n+1}-\Phi\right|=\dfrac{\left|q_n-\Phi\right|}{\Phi\times q_n}\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$$

   For every integer ~n>=1~, let $P(n)$ be the statement: “$\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$”.

   **Base case.** ~q_1=1~ and $\Phi>1$, so $\left|q_1-\Phi\right|=\Phi-1=\dfrac{1}{\Phi}$: $P(1)$ is true.

   **Inductive step.** Let ~n>=1~ be an integer such that $P(n)$ is true. Then:

   $$\begin{align*} \left|q_{n+1}-\Phi\right| &\leqslant \dfrac{1}{\Phi}\times\left|q_n-\Phi\right| \\ &\leqslant \dfrac{1}{\Phi}\times\left(\dfrac{1}{\Phi}\right)^n \\ &\leqslant \left(\dfrac{1}{\Phi}\right)^{n+1} \end{align*}$$

   So $P(n+1)$ is true.

   **Conclusion.** By induction, $P(n)$ is true for every integer ~n>=1~.

   Since $0<\dfrac{1}{\Phi}<1$, $\left(\dfrac{1}{\Phi}\right)^n$ tends to ~0~. Now $0\leqslant\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$. By the squeeze theorem, $\left|q_n-\Phi\right|$ tends to ~0~: **the sequence ~(q_n)~ converges to the golden ratio $\Phi$**.

3. The equality $q_{n+1}-\Phi=\dfrac{\Phi-q_n}{\Phi\times q_n}$, where $\Phi\times q_n>0$, shows that:

   - if $q_n<\Phi$, then $q_{n+1}>\Phi$;
   - if $q_n>\Phi$, then $q_{n+1}<\Phi$.

   For every integer ~n>=1~, let $R(n)$ be the statement: “$\Phi$ lies strictly between ~q_n~ and ~q_{n+1}~”.

   **Base case.** ~q_1=1~, ~q_2=2~ and $1<\Phi<2$: $R(1)$ is true.

   **Inductive step.** Let ~n>=1~ be an integer such that $R(n)$ is true. Then ~q_{n+1}~ is different from $\Phi$. By the previous remark, ~q_{n+1}~ and ~q_{n+2}~ are on either side of $\Phi$: $R(n+1)$ is true.

   **Conclusion.** By induction, **$\Phi$ lies strictly between ~q_n~ and ~q_{n+1}~ for every integer ~n>=1~**.

   The terms of the Fibonacci sequence are ~1~, ~1~, ~2~, ~3~, ~5~, ~8~, ~13~, ~21~, ~34~, ~55~, ~89~. So $q_9=\dfrac{55}{34}\approx1.61765$ and $q_{10}=\dfrac{89}{55}\approx1.61818$, hence:

   $$\dfrac{55}{34}<\Phi<\dfrac{89}{55}$$

4. With a calculator, $\left(\dfrac{1}{\Phi}\right)^{28}\approx1.41\times10^{-6}$ and $\left(\dfrac{1}{\Phi}\right)^{29}\approx8.70\times10^{-7}$. The sequence with general term $\left(\dfrac{1}{\Phi}\right)^n$ is decreasing, so the precision is guaranteed **from rank ~29~ onwards**.

   ```python
   from math import sqrt

   phi = (1 + sqrt(5)) / 2
   n = 1
   a = 1
   b = 1
   while abs(b/a - phi) > 10**-6:
       a, b = b, a + b
       n = n + 1
   print(n)
   ```

   In this program, `a` contains ~F_n~ and `b` contains ~F_{n+1}~. It prints `16`: the precision is reached as early as **rank ~16~**.

   The upper bound is enough to prove convergence, but it underestimates its speed. At each step, the distance is divided by $\Phi\times q_n$, which is close to $\Phi^2\approx2.6$, whereas we only used $\Phi\approx1.6$.
