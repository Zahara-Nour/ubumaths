The terms being added are smaller and smaller, but they can be grouped into longer and longer blocks, each worth at least ~1/2~.

1. We remove the first ~n~ terms from ~H_{2n}~:

   $$H_{2n}-H_n=\dfrac{1}{n+1}+\dfrac{1}{n+2}+\ldots+\dfrac{1}{2n}$$

   There are ~n~ terms left, and the smallest is the last one, $\dfrac{1}{2n}$. So the sum is greater than or equal to ~n~ times this term:

   $$H_{2n}-H_n\geqslant n\times\dfrac{1}{2n}=\dfrac{1}{2}$$

2. We prove that, for every natural number ~k~, $H_{2^k}\geqslant1+\dfrac{k}{2}$.

   For ~k=0~: ~H_1=1~ and ~1+0/2=1~, so the inequality is true. If it is true for some ~k~, we apply question 1) to ~n=2^k~:

   $$\begin{align*} H_{2^{k+1}} &\geqslant H_{2^k}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k}{2}+\dfrac{1}{2} \\ H_{2^{k+1}} &\geqslant 1+\dfrac{k+1}{2} \end{align*}$$

   So it carries over to the next value. Step by step (this is a proof by induction), it is true for every natural number ~k~.

   Let ~A~ be any number. We choose a natural number ~k~ large enough for ~1+k/2>A~: then $H_{2^k}>A$. Moreover, $H_{n+1}-H_n=\dfrac{1}{n+1}>0$, so the sequence ~(H_n)~ is increasing, and ~H_n>A~ for all integers $n\geqslant2^k$. So **~H_n~ eventually exceeds any number**.

   For ~H_n>=10~, it is enough that ~1+k/2>=10~, that is ~k>=18~: the integer ~n=2^{18}=262144~ works.

3. We add the reciprocals one by one as long as the sum does not exceed ~A~:

   ```python
   def seuil(A):
       n = 1
       h = 1
       while h <= A:
           n = n + 1
           h = h + 1 / n
       return n
   ```

   `seuil(5)` returns ~83~ and `seuil(10)` returns ~12367~.

4. The distance exceeds ~1~ when ~H_n>2~. Now:

   $$\begin{align*} H_3 &= 1+\dfrac{1}{2}+\dfrac{1}{3}=\dfrac{11}{6} \\ H_4 &= \dfrac{11}{6}+\dfrac{1}{4}=\dfrac{25}{12} \end{align*}$$

   So ~H_3<2~ and ~H_4>2~. Since the sequence is increasing, at least **~4~ books** are needed.

   The distance exceeds ~5~ when ~H_n>10~: by question 3), at least **~12367~ books** are needed.
