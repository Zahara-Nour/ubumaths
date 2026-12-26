We first find a formula for ~S_n~, then we look for its limit: this is the definition of the expected value. The second wait shows that this limit is not always a number.

1.
   a. For $p=\dfrac{1}{2}$, we have $P(X=k)=\dfrac{1}{2^k}$. We add one term at each step:

      $$\begin{align*} S_1 &= 1\times\dfrac{1}{2}=\dfrac{1}{2} \\ S_2 &= \dfrac{1}{2}+2\times\dfrac{1}{4}=1 \\ S_3 &= 1+3\times\dfrac{1}{8}=\dfrac{11}{8} \\ S_4 &= \dfrac{11}{8}+4\times\dfrac{1}{16}=\dfrac{13}{8} \end{align*}$$

   b. We add the products $k\times P(X=k)$, for ~k~ from ~1~ to ~n~:

      ```python
      def partial_sum(n, p):
          s = 0
          for k in range(1, n + 1):
              prob = (1 - p)**(k - 1) * p
              s = s + k * prob
          return s
      ```

   c. `partial_sum(10, 0.5)` gives $S_{10}\approx1.9883$ and `partial_sum(20, 0.5)` gives $S_{20}\approx2.0000$. **The sequence seems to approach ~2~.** This is consistent with the result accepted in class, because $\dfrac{1}{p}=2$ for $p=\dfrac{1}{2}$.

2.
   a. For every integer ~k~ from ~1~ to ~n~, the term $k\times P(X=k)$ is equal to $kq^{k-1}p$. We factorise the sum by ~p~:

      $$S_n=p\left(1+2q+3q^2+\ldots+nq^{n-1}\right)$$

      So **~S_n=pU_n~**.

   b. For ~n=4~, we write equal powers of ~q~ underneath each other:

      $$\begin{align*} U_4 &= 1+2q+3q^2+4q^3 \\ qU_4 &= q+2q^2+3q^3+4q^4 \end{align*}$$

      We subtract:

      $$U_4-qU_4=1+q+q^2+q^3-4q^4$$

      In the general case, for ~k~ from ~1~ to ~n-1~, the power ~q^k~ appears ~k+1~ times in ~U_n~ and ~k~ times in ~qU_n~: one is left. The term ~1~ is only in ~U_n~, and the term ~nq^n~ is only in ~qU_n~. We obtain **the required formula**.

   c. On the one hand, ~U_n-qU_n=(1-q)U_n~. Since ~1-q=p~, this is ~pU_n~, which is ~S_n~. On the other hand, since $q\neq1$:

      $$1+q+\ldots+q^{n-1}=\dfrac{1-q^n}{1-q}=\dfrac{1-q^n}{p}$$

      Substituting into the equality of question 2) b), we obtain:

      $$S_n=\dfrac{1-q^n}{p}-nq^n$$

      For $p=\dfrac{1}{2}$ and ~n=4~, we have $q^4=\dfrac{1}{16}$. The formula gives:

      $$\begin{align*} S_4 &= 2\times\dfrac{15}{16}-4\times\dfrac{1}{16} \\ &= \dfrac{15}{8}-\dfrac{2}{8}=\dfrac{13}{8} \end{align*}$$

      **This is indeed the value from question 1) a).**

3.
   a. We have ~0<q<1~. The square root function is strictly increasing, so $\sqrt{0}<\sqrt{q}<\sqrt{1}$, that is, ~0<r<1~. Moreover, ~q=r^2~, so $q^n=r^n\times r^n$ and $nq^n=(nr^n)\times r^n$.

   b. Since ~0<r<1~, the powers of ~r~ decrease as the exponent increases. The numbers ~1~, ~r~, ~r^2~, …, $r^{n-1}$ all have an exponent less than ~n~: **each of them is greater than ~r^n~**. There are ~n~ of them, so their sum is greater than ~n~ times ~r^n~:

      $$nr^n\leqslant1+r+r^2+\ldots+r^{n-1}$$

      This sum is equal to $\dfrac{1-r^n}{1-r}$. Now $1-r^n\leqslant1$ and ~1-r>0~, so:

      $$nr^n\leqslant\dfrac{1}{1-r}$$

   c. We multiply the inequality of question 3) b) by ~r^n~, which is positive. By question 3) a):

      $$0\leqslant nq^n\leqslant\dfrac{r^n}{1-r}$$

      The number ~r~ does not depend on ~n~, and ~0<r<1~: so $\lim\limits_{n \to +\infty} r^n=0$, and the right-hand side tends to ~0~. By the squeeze theorem:

      $$\lim\limits_{n \to +\infty} nq^n=0$$

   d. We go back to the formula of question 2) c). Since ~0<q<1~, ~q^n~ tends to ~0~, so $\dfrac{1-q^n}{p}$ tends to $\dfrac{1}{p}$. Moreover, ~nq^n~ tends to ~0~. Taking the difference, ~(S_n)~ has a finite limit: **~X~ has an expected value, and $E(X)=\dfrac{1}{p}$.**

4.
   a. If the first trial is a success (probability ~p~), we have made ~1~ trial. If it is a failure (probability ~q~), one trial has already been made and ~m~ more are needed on average, which makes ~1+m~ in total. We multiply each mean by the probability of its case, then we add:

      $$m=p\times1+q\times(1+m)$$

   b. We expand, then we use ~p+q=1~:

      $$\begin{align*} m &= p+q+qm \\ m-qm &= 1 \\ pm &= 1 \end{align*}$$

      Since $p\neq0$, we obtain **$m=\dfrac{1}{p}$**.

   c. **No.** We assumed from the start that ~X~ has a finite expected value ~m~. The calculation only shows this: if the expected value exists, it is $\dfrac{1}{p}$. It is question 3) that proves that it exists.

5.
   a. Each time a black ball is drawn, the urn gains one black ball. Before the second draw, it contains **one red ball and two black balls**; before the third, **one red ball and three black balls**. Before draw number ~i~, we have added ~i-1~ black balls: the urn contains **one red ball and ~i~ black balls**.

   b. By question 5) a), if the previous draws have given black balls, draw number ~i~ gives a black ball with probability $\dfrac{i}{i+1}$. Here is the tree for the first three draws (R for red, B for black):

      ```probtree
      R:1/2
      B:1/2
        R:1/3
        B:2/3
          R:1/4
          B:3/4
      ```

      The event $\{Y>k\}$ means that the first ~k~ draws all give a black ball. We multiply the probabilities along the path; each numerator cancels with the previous denominator:

      $$P(Y>k)=\dfrac{1}{2}\times\dfrac{2}{3}\times\ldots\times\dfrac{k}{k+1}=\dfrac{1}{k+1}$$

      As ~k~ tends to $+\infty$, this probability **tends to ~0~**. The probability of having drawn the red ball in at most ~k~ draws is $1-\dfrac{1}{k+1}$: it is as close to ~1~ as we like, if ~k~ is large enough. **We are almost certain to draw the red ball in the end.**

   c. For ~k=1~, $P(Y=1)=\dfrac{1}{2}$, and the formula does give $\dfrac{1}{1\times2}$. For $k\geqslant2$, the event $\{Y>k-1\}$ is made up of the mutually exclusive events $\{Y=k\}$ and $\{Y>k\}$. So:

      $$\begin{align*} P(Y=k) &= P(Y>k-1)-P(Y>k) \\ &= \dfrac{1}{k}-\dfrac{1}{k+1} \\ &= \dfrac{k+1-k}{k(k+1)}=\dfrac{1}{k(k+1)} \end{align*}$$

6.
   a. For every integer ~k~ from ~1~ to ~n~, we cancel ~k~:

      $$k\times P(Y=k)=\dfrac{k}{k(k+1)}=\dfrac{1}{k+1}$$

      We add these terms for ~k~ from ~1~ to ~n~: **$T_n=\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n+1}$**.

   b. The denominators go from ~k+1~ to ~2k~: there are **~k~ terms**. Each denominator is less than or equal to ~2k~, so each term is greater than or equal to $\dfrac{1}{2k}$. So the sum is greater than or equal to $k\times\dfrac{1}{2k}=\dfrac{1}{2}$.

   c. We have $T_1=\dfrac{1}{2}$. We apply question 6) b) with ~k=2~, then ~k=4~, then ~k=8~:

      $$\begin{align*} T_3 &= T_1+\dfrac{1}{3}+\dfrac{1}{4}\geqslant\dfrac{1}{2}+\dfrac{1}{2} \\ T_7 &= T_3+\dfrac{1}{5}+\ldots+\dfrac{1}{8}\geqslant1+\dfrac{1}{2} \\ T_{15} &= T_7+\dfrac{1}{9}+\ldots+\dfrac{1}{16}\geqslant\dfrac{3}{2}+\dfrac{1}{2} \end{align*}$$

      So **$T_3\geqslant1$, $T_7\geqslant\dfrac{3}{2}$ and $T_{15}\geqslant2$**.

   d. We can go on for ever: with ~k=16~, ~k=32~ and so on, we add at least $\dfrac{1}{2}$ each time. So the sequence ~(T_n)~ eventually exceeds any number. Moreover, it is increasing, because we only add positive terms: once it has exceeded a number, it stays above it. So it cannot have a finite limit. **~Y~ has no finite expected value**: we are almost certain to draw the red ball, but the mean number of draws does not exist.

   e. **This sentence assumes that the expected value of ~Y~ exists, and that is false.** Any calculation then made with ~m~ would be meaningless. Before calculating an expected value by giving it a name, we must know that it exists.
