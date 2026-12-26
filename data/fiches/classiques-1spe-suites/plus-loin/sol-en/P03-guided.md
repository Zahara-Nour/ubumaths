The terms being added are smaller and smaller, but they can be grouped into longer and longer blocks, each worth at least ~1/2~: the sum then exceeds every number.

1.
   a. $$\begin{align*} H_1 &= 1 \\ H_2 &= 1+\dfrac{1}{2}=\dfrac{3}{2} \\ H_3 &= \dfrac{3}{2}+\dfrac{1}{3}=\dfrac{11}{6} \\ H_4 &= \dfrac{11}{6}+\dfrac{1}{4}=\dfrac{25}{12} \end{align*}$$

   b. We go from ~H_n~ to ~H_{n+1}~ by adding a single term:

      $$H_{n+1}-H_n=\dfrac{1}{n+1}$$

      This number is strictly positive: the sequence ~(H_n)~ is **strictly increasing**.

2.
   a. We remove the first ~n~ terms from ~H_{2n}~:

      $$H_{2n}-H_n=\dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n}$$

      There are ~2n-n=n~ terms left. The smallest is the last one, $\dfrac{1}{2n}$, because it has the greatest denominator. So the sum is greater than or equal to ~n~ times this term:

      $$H_{2n}-H_n\geqslant n\times\dfrac{1}{2n}=\dfrac{1}{2}$$

   b. For ~k=0~: ~H_1=1~ and ~1+0/2=1~, so the inequality is true.

      If $H_{2^k}\geqslant1+\dfrac{k}{2}$ for some ~k~, we apply question 2) a) to ~n=2^k~. Since $2\times2^k=2^{k+1}$:

      $$\begin{align*} H_{2^{k+1}} &\geqslant H_{2^k}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k}{2}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k+1}{2} \end{align*}$$

      So the inequality carries over to the next value. Step by step (this is a proof by induction), it is true for every natural number ~k~.

   c. We look for ~k~ such that ~1+k/2>=10~, that is ~k>=18~. With ~k=18~, we get ~n=2^{18}=262144~: we can be sure that **$H_{262144}\geqslant10$**.

      Let ~A~ be any number. We choose a natural number ~k~ large enough for ~1+k/2>A~. Then $H_{2^k}>A$. Since the sequence ~(H_n)~ is increasing, ~H_n>A~ for all integers $n\geqslant2^k$. So **~H_n~ eventually exceeds any number**, even though the terms being added get closer and closer to ~0~.

3. We carry on as long as ~H_n<=A~, adding the reciprocal of the new integer ~n~ each time round the loop:

   ```python
   def seuil(A):
       n = 1
       h = 1
       while h <= A:
           n = n + 1
           h = h + 1 / n
       return n
   ```

   `seuil(5)` returns ~83~ and `seuil(10)` returns ~12367~. The integer ~262144~ from question 2) c) works, but it is much larger than necessary.

4. The overhang exceeds ~1~ when ~H_n/2>1~, that is ~H_n>2~. Now $H_3=\dfrac{11}{6}<2$ and $H_4=\dfrac{25}{12}>2$, and the sequence ~(H_n)~ is increasing: at least **~4~ books** are needed. The greatest overhang is then $\dfrac{25}{24}$: the top book is entirely beyond the edge of the table.

   The overhang exceeds ~5~ when ~H_n>10~. By question 3), at least **~12367~ books** are needed. In theory, the overhang can be as large as we like; in practice, the stack soon becomes gigantic.
