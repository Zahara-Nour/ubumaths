We first look for the only possible limit, then we prove that the distance between ~q_n~ and this number is bounded above by a geometric sequence that tends to ~0~.

1.
   a. The first terms of the Fibonacci sequence are ~1~, ~1~, ~2~, ~3~, ~5~ and ~8~. So **~q_1=1~, ~q_2=2~, $q_3=\dfrac{3}{2}$, $q_4=\dfrac{5}{3}$ and $q_5=\dfrac{8}{5}$**.
   b. For every integer ~n>=1~, let $P(n)$ be the statement: “~F_n>0~ and ~F_{n+1}>0~”.

      **Base case.** ~F_1=1~ and ~F_2=1~ are strictly positive: $P(1)$ is true.

      **Inductive step.** Let ~n>=1~ be an integer such that $P(n)$ is true. We already know that ~F_{n+1}>0~. Moreover, ~F_{n+2}=F_{n+1}+F_n~ is the sum of two strictly positive numbers, so ~F_{n+2}>0~. Hence $P(n+1)$ is true.

      **Conclusion.** By induction, for every integer ~n>=1~, ~F_n~ and ~F_{n+1}~ are **strictly positive**. In particular ~F_n~ is not zero, so ~q_n~ exists.

   c. We have ~F_2-F_1=0~. For every integer ~n>=1~, ~F_{n+2}-F_{n+1}=F_n>0~. So each term is greater than or equal to the previous one: **the sequence ~(F_n)~ is increasing**.

      For every integer ~n>=1~, $F_{n+1}\geqslant F_n$. We divide by ~F_n~, which is strictly positive: **$q_n\geqslant1$**.

2.
   a. For every integer ~n>=1~:

      $$\begin{align*} q_{n+1} &= \dfrac{F_{n+2}}{F_{n+1}} \\ &= \dfrac{F_{n+1}+F_n}{F_{n+1}} \\ &= 1+\dfrac{F_n}{F_{n+1}} \end{align*}$$

      Now $\dfrac{F_n}{F_{n+1}}$ is the reciprocal of ~q_n~. So $q_{n+1}=1+\dfrac{1}{q_n}$.

   b. For every integer ~n>=1~, $q_n\geqslant1$. Taking the limit in this non-strict inequality, we obtain $\ell\geqslant1$. In particular, $\ell$ is not zero.

      The sequence with general term ~q_{n+1}~ also tends to $\ell$. By the rules for operations on limits, $1+\dfrac{1}{q_n}$ tends to $1+\dfrac{1}{\ell}$. A sequence has only one limit, so $\ell=1+\dfrac{1}{\ell}$. We multiply by $\ell$: **$\ell^2=\ell+1$**.

   c. The number $\ell$ is a solution of the equation ~x^2-x-1=0~. Its discriminant is ~(-1)^2-4*1*(-1)=5~. The solutions are:

      $$\dfrac{1-\sqrt{5}}{2}\approx-0.618$$

      $$\dfrac{1+\sqrt{5}}{2}\approx1.618$$

      Since $\ell\geqslant1$, the first one is not suitable. So **$\ell=\dfrac{1+\sqrt{5}}{2}=\Phi$**.

   d. **No.** We assumed that the sequence converges. We only know that, if it converges, its limit is $\Phi$. It remains to prove that it converges.

3.
   a. The number $\Phi$ satisfies $\Phi^2=\Phi+1$. We divide by $\Phi$, which is not zero: $\Phi=1+\dfrac{1}{\Phi}$. With question 2) a):

      $$\begin{align*} q_{n+1}-\Phi &= 1+\dfrac{1}{q_n}-1-\dfrac{1}{\Phi} \\ &= \dfrac{1}{q_n}-\dfrac{1}{\Phi} \\ &= \dfrac{\Phi-q_n}{\Phi\times q_n} \end{align*}$$

   b. We take absolute values. Since $\Phi>0$ and ~q_n>0~:

      $$\left|q_{n+1}-\Phi\right|=\dfrac{\left|q_n-\Phi\right|}{\Phi\times q_n}$$

      Now $q_n\geqslant1$, so $\Phi\times q_n\geqslant\Phi>0$. Dividing a positive number by $\Phi\times q_n$ gives a result less than or equal to the one obtained by dividing it by $\Phi$. So **$\left|q_{n+1}-\Phi\right|\leqslant\dfrac{1}{\Phi}\times\left|q_n-\Phi\right|$**.

   c. ~q_1=1~ and $\Phi>1$, so $\left|q_1-\Phi\right|=\Phi-1$. By question 3) a), $\Phi-1=\dfrac{1}{\Phi}$. So $\left|q_1-\Phi\right|=\dfrac{1}{\Phi}$.

      For every integer ~n>=1~, let $Q(n)$ be the statement: “$\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$”.

      **Base case.** $\left|q_1-\Phi\right|=\dfrac{1}{\Phi}=\left(\dfrac{1}{\Phi}\right)^1$, so $Q(1)$ is true.

      **Inductive step.** Let ~n>=1~ be an integer such that $Q(n)$ is true. By question 3) b), then by $Q(n)$ multiplied by $\dfrac{1}{\Phi}>0$:

      $$\begin{align*} \left|q_{n+1}-\Phi\right| &\leqslant \dfrac{1}{\Phi}\times\left|q_n-\Phi\right| \\ &\leqslant \dfrac{1}{\Phi}\times\left(\dfrac{1}{\Phi}\right)^n \\ &\leqslant \left(\dfrac{1}{\Phi}\right)^{n+1} \end{align*}$$

      So $Q(n+1)$ is true.

      **Conclusion.** By induction, for every integer ~n>=1~, $\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$.

   d. For every integer ~n>=1~:

      $$0\leqslant\left|q_n-\Phi\right|\leqslant\left(\dfrac{1}{\Phi}\right)^n$$

      Since $\Phi>1$, we have $0<\dfrac{1}{\Phi}<1$, so $\left(\dfrac{1}{\Phi}\right)^n$ tends to ~0~. By the squeeze theorem, $\left|q_n-\Phi\right|$ tends to ~0~. So **the sequence ~(q_n)~ converges to the golden ratio $\Phi$**.

4.
   a. By question 3) a), $q_{n+1}-\Phi=\dfrac{\Phi-q_n}{\Phi\times q_n}$, with $\Phi\times q_n>0$. So:

      - if $q_n<\Phi$, then $q_{n+1}>\Phi$;
      - if $q_n>\Phi$, then $q_{n+1}<\Phi$.

      For every integer ~n>=1~, let $R(n)$ be the statement: “$\Phi$ lies strictly between ~q_n~ and ~q_{n+1}~”.

      **Base case.** ~q_1=1~, ~q_2=2~ and $1<\Phi<2$: $R(1)$ is true.

      **Inductive step.** Let ~n>=1~ be an integer such that $R(n)$ is true. Then ~q_{n+1}~ is different from $\Phi$. If $q_{n+1}<\Phi$, then $q_{n+2}>\Phi$; if $q_{n+1}>\Phi$, then $q_{n+2}<\Phi$. In both cases, $\Phi$ lies strictly between ~q_{n+1}~ and ~q_{n+2}~: $R(n+1)$ is true.

      **Conclusion.** By induction, **$\Phi$ lies strictly between ~q_n~ and ~q_{n+1}~ for every integer ~n>=1~**.

   b. The next terms of the Fibonacci sequence are ~F_7=13~, ~F_8=21~, ~F_9=34~, ~F_{10}=55~ and ~F_{11}=89~. So $q_9=\dfrac{55}{34}\approx1.61765$ and $q_{10}=\dfrac{89}{55}\approx1.61818$. By question 4) a):

      $$\dfrac{55}{34}<\Phi<\dfrac{89}{55}$$

      The width of this interval is:

      $$\begin{align*} \dfrac{89}{55}-\dfrac{55}{34} &= \dfrac{89\times34-55\times55}{55\times34} \\ &= \dfrac{3026-3025}{1870} \\ &= \dfrac{1}{1870} \end{align*}$$

5.
   a. By question 3) c), it is enough that $\left(\dfrac{1}{\Phi}\right)^n\leqslant10^{-6}$. With a calculator:

      $$\begin{align*} \left(\dfrac{1}{\Phi}\right)^{28} &\approx 1.41\times10^{-6} \\ \left(\dfrac{1}{\Phi}\right)^{29} &\approx 8.70\times10^{-7} \end{align*}$$

      The sequence with general term $\left(\dfrac{1}{\Phi}\right)^n$ is decreasing, so the precision is guaranteed **from rank ~29~ onwards**.

   b. We calculate the terms of the Fibonacci sequence two at a time, as long as the distance is too large.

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

      In this program, `a` contains ~F_n~ and `b` contains ~F_{n+1}~. It prints `16`: the first rank is **~16~**.

      The guaranteed rank, ~29~, is much greater. Indeed, in question 3) b), we replaced $\Phi\times q_n$ by $\Phi$. Now ~q_n~ is close to $\Phi$: at each step, the distance is actually divided by a number close to $\Phi^2\approx2.6$, and not just by $\Phi\approx1.6$. The upper bound is enough to prove convergence, but it underestimates its speed.
