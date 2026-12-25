We show that the two sequences get closer to each other, one going down, the other going up, then we measure the gap between them.

1.
   a. $a_1=\dfrac{2+1}{2}=\dfrac{3}{2}$ and $b_1=\sqrt{2\times1}=\sqrt{2}$. Then:

      $$\begin{align*} a_2 &= \dfrac{1.5+\sqrt{2}}{2}\approx1.4571 \\ b_2 &= \sqrt{1.5\times\sqrt{2}}\approx1.4565 \end{align*}$$

   b. For every natural number ~n~, let $P(n)$ be the statement: “~a_n~ and ~b_n~ exist and are strictly positive”.

      **Base case.** ~a_0=2~ and ~b_0=1~ are strictly positive: $P(0)$ is true.

      **Inductive step.** Let ~n~ be a natural number such that $P(n)$ is true. The sum ~a_n+b_n~ is strictly positive, so ~a_{n+1}>0~. The product $a_n\times b_n$ is strictly positive, so its square root exists and ~b_{n+1}>0~. Hence $P(n+1)$ is true.

      **Conclusion.** By induction, for every natural number ~n~, **~a_n~ and ~b_n~ exist and are strictly positive**.

2.
   a. The numbers ~a_n~ and ~b_n~ are positive, so $\sqrt{a_n\times b_n}=\sqrt{a_n}\times\sqrt{b_n}$. We expand:

      $$\begin{align*} \left(\sqrt{a_n}-\sqrt{b_n}\right)^2 &= a_n-2\sqrt{a_n}\times\sqrt{b_n}+b_n \\ &= a_n+b_n-2\sqrt{a_n\times b_n} \end{align*}$$

      We divide by ~2~:

      $$\begin{align*} \dfrac{\left(\sqrt{a_n}-\sqrt{b_n}\right)^2}{2} &= \dfrac{a_n+b_n}{2}-\sqrt{a_n\times b_n} \\ &= a_{n+1}-b_{n+1} \end{align*}$$

   b. A square is never negative, so $a_{n+1}-b_{n+1}\geqslant0$ for every natural number ~n~. So $a_n\geqslant b_n$ for every integer ~n>=1~. This is also true for ~n=0~, because $2\geqslant1$. Hence **$a_n\geqslant b_n$ for every natural number ~n~**.

   c. Let ~n~ be a natural number. For the sequence ~(a_n)~:

      $$a_{n+1}-a_n=\dfrac{a_n+b_n}{2}-a_n=\dfrac{b_n-a_n}{2}$$

      Since $b_n\leqslant a_n$, this difference is negative or zero: **the sequence ~(a_n)~ is decreasing**.

      For the sequence ~(b_n)~: since $a_n\geqslant b_n>0$, we have $a_n\times b_n\geqslant b_n^2$. The square root function is increasing, so $\sqrt{a_n\times b_n}\geqslant\sqrt{b_n^2}$, that is $b_{n+1}\geqslant b_n$: **the sequence ~(b_n)~ is increasing**.

3.
   a. The sequence ~(b_n)~ is increasing, so $b_n\geqslant b_0=1$. The sequence ~(a_n)~ is decreasing, so $a_n\leqslant a_0=2$. With question 2) b), **$1\leqslant b_n\leqslant a_n\leqslant2$**.
   b. The sequence ~(a_n)~ is decreasing and bounded below by ~1~: it converges. The sequence ~(b_n)~ is increasing and bounded above by ~2~: it converges.
   c. The sequence with general term ~a_{n+1}~ has the same limit $\ell$ as ~(a_n)~. By the rules for operations on limits, $\dfrac{a_n+b_n}{2}$ tends to $\dfrac{\ell+m}{2}$. A sequence has only one limit, so:

      $$\ell=\dfrac{\ell+m}{2}$$

      We multiply by ~2~: $2\ell=\ell+m$. So **$\ell=m$**.

4.
   a. We recognise the difference of two squares:

      $$\left(\sqrt{a_n}-\sqrt{b_n}\right)\left(\sqrt{a_n}+\sqrt{b_n}\right)=a_n-b_n$$

      By question 3) a), $a_n\geqslant1$ and $b_n\geqslant1$. The square root function is increasing, so $\sqrt{a_n}\geqslant1$ and $\sqrt{b_n}\geqslant1$. We add: $\sqrt{a_n}+\sqrt{b_n}\geqslant2$.

   b. The sum $\sqrt{a_n}+\sqrt{b_n}$ is not zero, so $\sqrt{a_n}-\sqrt{b_n}=\dfrac{e_n}{\sqrt{a_n}+\sqrt{b_n}}$. We substitute into the equality of question 2) a):

      $$e_{n+1}=\dfrac{e_n^2}{2\left(\sqrt{a_n}+\sqrt{b_n}\right)^2}$$

      Now $\left(\sqrt{a_n}+\sqrt{b_n}\right)^2\geqslant4$, so the denominator is greater than or equal to ~8~. Since $e_n^2\geqslant0$, we obtain **$e_{n+1}\leqslant\dfrac{e_n^2}{8}$**.

   c. We have ~e_0=2-1=1~. All the numbers ~e_n~ are positive or zero, so an upper bound for ~e_n~ gives an upper bound for its square.

      $$\begin{align*} e_1 &\leqslant \dfrac{1}{8} \\ e_2 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{8}\right)^2=\dfrac{1}{512} \\ e_3 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{512}\right)^2=\dfrac{1}{2097152} \\ e_4 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{2097152}\right)^2 \end{align*}$$

      Since $2097152=2^{21}$, the last line gives $e_4\leqslant\dfrac{1}{2^{45}}$. Now $\dfrac{1}{2^{45}}\approx2.8\times10^{-14}$, so **$e_4<3\times10^{-14}$**. In the same way, $e_3<5\times10^{-7}$. The number of guaranteed correct decimal places roughly doubles at each step.

5.
   a. The sequence ~(b_n)~ is increasing and converges to $\ell$. Let ~n~ be a natural number. For every integer ~p>=n~, $b_n\leqslant b_p$. We let ~p~ tend to $+\infty$: $b_n\leqslant\ell$. In the same way, ~(a_n)~ is decreasing, so $a_p\leqslant a_n$ for every integer ~p>=n~, and in the limit $\ell\leqslant a_n$. Hence **$b_n\leqslant\ell\leqslant a_n$**.
   b. At each step, the two new values are calculated from the two old ones. In Python, the double assignment `a, b = ..., ...` calculates both right-hand sides before changing `a` and `b`.

      ```python
      from math import sqrt

      a = 2
      b = 1
      for n in range(1, 5):
          a, b = (a+b) / 2, sqrt(a*b)
          print(n, a, b)
      ```

      For ~n=3~, we read $a_3\approx1.45679105$ and $b_3\approx1.45679101$. For ~n=4~, the two numbers printed have the same first ten decimal places. By questions 4) c) and 5) a), the distance between ~a_4~ and $\ell$ is less than $3\times10^{-14}$. So:

      $$\ell\approx1.4567910310$$

      We can calculate this limit as precisely as we like, but no formula using only the four operations and square roots gives it exactly.
