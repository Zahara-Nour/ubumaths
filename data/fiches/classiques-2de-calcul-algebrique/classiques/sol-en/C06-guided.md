The idea is to write each fraction as a difference of two simpler fractions. When we add them, almost everything cancels out.

1.
   a. We add one fraction at each step:

      - $S_1=\dfrac{1}{2}$;
      - $S_2=\dfrac{1}{2}+\dfrac{1}{6}=\dfrac{4}{6}=\dfrac{2}{3}$;
      - $S_3=\dfrac{2}{3}+\dfrac{1}{12}=\dfrac{9}{12}=\dfrac{3}{4}$;
      - $S_4=\dfrac{3}{4}+\dfrac{1}{20}=\dfrac{16}{20}=\dfrac{4}{5}$.

   b. We conjecture that $S_n=\dfrac{n}{n+1}$.

2.
   a. We write the two fractions over a common denominator, ~k(k+1)~:

      $$\begin{align*} \dfrac{1}{k}-\dfrac{1}{k+1} &= \dfrac{k+1}{k(k+1)}-\dfrac{k}{k(k+1)} \\ &= \dfrac{1}{k(k+1)} \end{align*}$$

   b. We use this equality for ~k=1~, ~k=2~, ~k=3~ and ~k=4~:

      $$\begin{align*} S_4 &= \left(1-\dfrac{1}{2}\right)+\left(\dfrac{1}{2}-\dfrac{1}{3}\right) \\ &\ \ \ +\left(\dfrac{1}{3}-\dfrac{1}{4}\right)+\left(\dfrac{1}{4}-\dfrac{1}{5}\right) \\ &= 1-\dfrac{1}{5} \\ &= \dfrac{4}{5} \end{align*}$$

      The fractions $\dfrac{1}{2}$, $\dfrac{1}{3}$ and $\dfrac{1}{4}$ are subtracted once and added once: they disappear.

   c. We do the same with ~n~ differences, from ~k=1~ to ~k=n~:

      $$\begin{align*} S_n &= \left(1-\dfrac{1}{2}\right)+\left(\dfrac{1}{2}-\dfrac{1}{3}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{n}-\dfrac{1}{n+1}\right) \end{align*}$$

      Each fraction from $\dfrac{1}{2}$ to $\dfrac{1}{n}$ is subtracted once and added once. Only the first and the last are left:

      $$\begin{align*} S_n &= 1-\dfrac{1}{n+1} \\ &= \dfrac{n+1-1}{n+1} \\ &= \dfrac{n}{n+1} \end{align*}$$

      **The conjecture is proved.** In particular, $S_{99}=\dfrac{99}{100}=0.99$. This is called a telescoping sum: it folds up like an old spyglass.

3.
   a. We have $S_n=1-\dfrac{1}{n+1}$, and $\dfrac{1}{n+1}>0$. So $S_n<1$.
   b. $S_{999}=\dfrac{999}{1\,000}=0.999$, exactly.

      To have $S_n>0.999$, we need $1-\dfrac{1}{n+1}>1-\dfrac{1}{1\,000}$, so $\dfrac{1}{n+1}<\dfrac{1}{1\,000}$. Both denominators are positive, so this is equivalent to $n+1>1\,000$. The smallest integer is $n=1\,000$.

   c. Each time round the loop, we add the fraction $\dfrac{1}{k(k+1)}$.

      ```python
      def somme(n):
          s = 0
          for k in range(1, n + 1):
              s = s + 1 / (k * (k + 1))
          return s
      ```

      `somme(99)` gives a number equal to ~0.99~, or very close to it. Python calculates with approximate values: the last decimal places may be wrong. The program lets us check, the algebra proves.

4.
   a. We write the two fractions over a common denominator:

      $$\begin{align*} &\dfrac{1}{2k-1}-\dfrac{1}{2k+1} \\ &= \dfrac{(2k+1)-(2k-1)}{(2k-1)(2k+1)} \\ &= \dfrac{2}{(2k-1)(2k+1)} \end{align*}$$

   b. Let $U$ be this sum. By question 4) a), twice each fraction is a difference. For ~k~ from ~1~ to ~50~:

      $$\begin{align*} 2U &= \left(1-\dfrac{1}{3}\right)+\left(\dfrac{1}{3}-\dfrac{1}{5}\right) \\ &\ \ \ +\ldots+\left(\dfrac{1}{99}-\dfrac{1}{101}\right) \\ &= 1-\dfrac{1}{101} \\ &= \dfrac{100}{101} \end{align*}$$

      We divide by ~2~: the sum is $\dfrac{50}{101}$.

   c. The reciprocal of the ~k~th triangular number is $\dfrac{2}{k(k+1)}$: it is twice a fraction of $S_n$. So the sum of the first ~n~ reciprocals is:

      $$2S_n=\dfrac{2n}{n+1}$$

      Since $S_n<1$, this sum is always less than ~2~. For ~n=4~, we check: $1+\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{10}=\dfrac{8}{5}$.

5.
   a. This has the form ~(a-b)(a+b)=a^2-b^2~:

      $$\begin{align*} &(\sqrt{k+1}-\sqrt{k})(\sqrt{k+1}+\sqrt{k}) \\ &= (k+1)-k \\ &= 1 \end{align*}$$

      The number $\sqrt{k+1}+\sqrt{k}$ is positive. We divide both sides by this number:

      $$\sqrt{k+1}-\sqrt{k}=\dfrac{1}{\sqrt{k}+\sqrt{k+1}}$$

   b. We replace each fraction with a difference, for ~k~ from ~1~ to ~99~:

      $$\begin{align*} &(\sqrt{2}-\sqrt{1})+(\sqrt{3}-\sqrt{2}) \\ &\ \ \ +\ldots+(\sqrt{100}-\sqrt{99}) \\ &= \sqrt{100}-\sqrt{1} \\ &= 10-1 \\ &= 9 \end{align*}$$

      The sum is ~9~, a whole number.

6.
   a. Since $k\geqslant2$, we have ~0<k-1<k~. We multiply by ~k~, which is positive: ~0<(k-1)k<k^2~. Of two positive fractions with numerator ~1~, the smaller is the one with the larger denominator. So:

      $$\dfrac{1}{k^2}<\dfrac{1}{(k-1)k}$$

   b. We use this inequality for each fraction of $T$, except the first term ~1~:

      $$T<1+\dfrac{1}{1\times2}+\dfrac{1}{2\times3}+\ldots+\dfrac{1}{99\times100}$$

      We recognise $S_{99}$ on the right. So $T<1+S_{99}=1.99$, and $T<2$. A calculator gives $T\approx1.635$: we have found an upper bound without working out the sum.
