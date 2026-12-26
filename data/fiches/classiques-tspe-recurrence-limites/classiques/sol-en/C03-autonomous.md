We show that the two sequences get closer to each other, one going down, the other going up, then we measure the gap between them.

1. Let ~n~ be a natural number. The numbers ~a_n~ and ~b_n~ are strictly positive, so $\sqrt{a_n\times b_n}=\sqrt{a_n}\times\sqrt{b_n}$, and:

   $$\begin{align*} a_{n+1}-b_{n+1} &= \dfrac{a_n+b_n-2\sqrt{a_n}\times\sqrt{b_n}}{2} \\ &= \dfrac{\left(\sqrt{a_n}-\sqrt{b_n}\right)^2}{2} \end{align*}$$

   A square is never negative, so $a_{n+1}\geqslant b_{n+1}$ for every natural number ~n~. Moreover, ~a_0=2~ and ~b_0=1~, so $a_0\geqslant b_0$. Hence **$a_n\geqslant b_n$ for every natural number ~n~**.

   We deduce:

   $$a_{n+1}-a_n=\dfrac{b_n-a_n}{2}\leqslant0$$

   So **the sequence ~(a_n)~ is decreasing**.

   Since $a_n\geqslant b_n>0$, we have $a_n\times b_n\geqslant b_n^2$. The square root function is increasing, so $b_{n+1}\geqslant\sqrt{b_n^2}=b_n$: **the sequence ~(b_n)~ is increasing**.

2. For every natural number ~n~, $b_n\geqslant b_0=1$ and $a_n\leqslant a_0=2$, so $1\leqslant b_n\leqslant a_n\leqslant2$.

   The sequence ~(a_n)~ is decreasing and bounded below by ~1~: it converges to a real number $\ell$. The sequence ~(b_n)~ is increasing and bounded above by ~2~: it converges to a real number ~m~.

   The sequence with general term ~a_{n+1}~ also tends to $\ell$. Now $\dfrac{a_n+b_n}{2}$ tends to $\dfrac{\ell+m}{2}$. A sequence has only one limit, so $\ell=\dfrac{\ell+m}{2}$, hence $2\ell=\ell+m$ and $\ell=m$. **The two sequences have the same limit.**

3. Let ~n~ be a natural number. By the difference of two squares:

   $$\left(\sqrt{a_n}-\sqrt{b_n}\right)\left(\sqrt{a_n}+\sqrt{b_n}\right)=a_n-b_n$$

   The sum $\sqrt{a_n}+\sqrt{b_n}$ is not zero. We substitute into the equality of question 1):

   $$a_{n+1}-b_{n+1}=\dfrac{(a_n-b_n)^2}{2\left(\sqrt{a_n}+\sqrt{b_n}\right)^2}$$

   Now $a_n\geqslant1$ and $b_n\geqslant1$, so $\sqrt{a_n}+\sqrt{b_n}\geqslant2$ and $2\left(\sqrt{a_n}+\sqrt{b_n}\right)^2\geqslant8$. Since $(a_n-b_n)^2\geqslant0$, we obtain:

   $$a_{n+1}-b_{n+1}\leqslant\dfrac{(a_n-b_n)^2}{8}$$

4. Let ~e_n=a_n-b_n~. Then $e_n\geqslant0$, ~e_0=1~ and $e_{n+1}\leqslant\dfrac{e_n^2}{8}$. So:

   $$\begin{align*} e_1 &\leqslant \dfrac{1}{8} \\ e_2 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{8}\right)^2=\dfrac{1}{512} \\ e_3 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{512}\right)^2=\dfrac{1}{2097152} \\ e_4 &\leqslant \dfrac{1}{8}\times\left(\dfrac{1}{2097152}\right)^2 \end{align*}$$

   The last line gives $e_4<3\times10^{-14}$.

   Moreover, for all natural numbers ~n~ and ~p>=n~, $b_n\leqslant b_p$ and $a_p\leqslant a_n$. Letting ~p~ tend to $+\infty$, we obtain $b_n\leqslant\ell\leqslant a_n$. So the distance between ~a_n~ and $\ell$ is at most ~e_n~. **The integer ~n=4~ is suitable**, because $3\times10^{-14}<10^{-12}$.

   ```python
   from math import sqrt

   a = 2
   b = 1
   for n in range(1, 5):
       a, b = (a+b) / 2, sqrt(a*b)
       print(n, a, b)
   ```

   The two new values are calculated from the two old ones: the double assignment makes this possible. We read, for ~n=4~:

   $$\ell\approx1.456791031047$$

   Four steps are enough. And yet no formula using only the four operations and square roots gives this limit exactly.
