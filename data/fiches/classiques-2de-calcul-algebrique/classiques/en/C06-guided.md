For every integer $n\geqslant1$, we add ~n~ fractions:

$$S_n=\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\ldots+\dfrac{1}{n(n+1)}$$

For example, $S_1=\dfrac{1}{1\times2}$ and $S_2=\dfrac{1}{1\times2}+\dfrac{1}{2\times3}$. Writing a hundred fractions over a common denominator would take a very long time. If we rewrite them, the sum simplifies almost by itself.

1. The first values.
   a. Work out $S_1$, $S_2$, $S_3$ and $S_4$. Give fractions in their simplest form.
   b. What formula can be conjectured for $S_n$?
2. The right form. Let ~k~ be an integer, $k\geqslant1$.
   a. Show that $\dfrac{1}{k}-\dfrac{1}{k+1}=\dfrac{1}{k(k+1)}$.
   b. Write $S_4$ as a sum of four differences, then simplify it.
   c. Prove the formula of question 1) b) for every integer $n\geqslant1$. Deduce $S_{99}$.
3. Close to ~1~.
   a. Show that $S_n<1$ for every integer $n\geqslant1$.
   b. Work out $S_{999}$. What is the smallest integer ~n~ such that $S_n>0.999$?
   c. The function `somme(n)` must return $S_n$. Complete it, then compare `somme(99)` with the result of question 2) c).

      ```python
      def somme(n):
          s = 0
          for k in range(1, n + 1):
              s = s + ......
          return s
      ```

4. The same idea, with other fractions.
   a. Show that, for every integer $k\geqslant1$:

      $$\dfrac{1}{2k-1}-\dfrac{1}{2k+1}=\dfrac{2}{(2k-1)(2k+1)}$$

   b. Deduce the sum $\dfrac{1}{1\times3}+\dfrac{1}{3\times5}+\ldots+\dfrac{1}{99\times101}$.
   c. In 1672, Huygens asked the young Leibniz to add the reciprocals of the triangular numbers ~1~, ~3~, ~6~, ~10~… The ~k~th triangular number is $\dfrac{k(k+1)}{2}$. Write the sum of the first ~n~ reciprocals in terms of $S_n$. Show that it is always less than ~2~.
5. With square roots. Let ~k~ be an integer, $k\geqslant1$.
   a. Expand $(\sqrt{k+1}-\sqrt{k})(\sqrt{k+1}+\sqrt{k})$. Deduce that $\dfrac{1}{\sqrt{k}+\sqrt{k+1}}=\sqrt{k+1}-\sqrt{k}$.
   b. Work out the sum $\dfrac{1}{\sqrt{1}+\sqrt{2}}+\dfrac{1}{\sqrt{2}+\sqrt{3}}+\ldots+\dfrac{1}{\sqrt{99}+\sqrt{100}}$.
6. Finding an upper bound without calculating. Let $T=1+\dfrac{1}{2^2}+\dfrac{1}{3^2}+\ldots+\dfrac{1}{100^2}$.
   a. Let ~k~ be an integer, $k\geqslant2$. Show that $\dfrac{1}{k^2}<\dfrac{1}{(k-1)k}$.
   b. Deduce that $T<1+S_{99}$, then that $T<2$.
