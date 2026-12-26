We first find a formula for ~S_n~, then we look for its limit: this is the definition of the expected value. The second wait shows that this limit is not always a number.

1. For every integer ~k~ from ~1~ to ~n~, $k\times P(X=k)=kq^{k-1}p$. Factorising the sum by ~p~, we obtain ~S_n=pU_n~. We then write:

   $$\begin{align*} U_n &= 1+2q+3q^2+\ldots+nq^{n-1} \\ qU_n &= q+2q^2+3q^3+\ldots+nq^n \end{align*}$$

   For ~k~ from ~1~ to ~n-1~, the power ~q^k~ appears ~k+1~ times in ~U_n~ and ~k~ times in ~qU_n~: in the difference, one is left. The term ~1~ is only in ~U_n~, and ~nq^n~ is only in ~qU_n~. So:

   $$U_n-qU_n=1+q+q^2+\ldots+q^{n-1}-nq^n$$

   Now ~U_n-qU_n=(1-q)U_n~, that is, ~pU_n~, which is ~S_n~. Moreover, since $q\neq1$, the sum $1+q+\ldots+q^{n-1}$ is equal to $\dfrac{1-q^n}{1-q}$, that is, $\dfrac{1-q^n}{p}$. So:

   $$S_n=\dfrac{1-q^n}{p}-nq^n$$

   **Check.** For $p=\dfrac{1}{2}$, we calculate ~S_4~ with the definition, then with the formula:

   $$\begin{align*} S_4 &= 1\times\dfrac{1}{2}+2\times\dfrac{1}{4}+3\times\dfrac{1}{8}+4\times\dfrac{1}{16} \\ &= \dfrac{8+8+6+4}{16}=\dfrac{13}{8} \\ S_4 &= 2\times\dfrac{15}{16}-4\times\dfrac{1}{16} \\ &= \dfrac{15}{8}-\dfrac{2}{8}=\dfrac{13}{8} \end{align*}$$

   **The two results are equal.**

2. **An upper bound.** Since ~0<q<1~, we have ~0<r<1~. So the powers of ~r~ decrease as the exponent increases: each of the ~n~ numbers ~1~, ~r~, ~r^2~, …, $r^{n-1}$ is greater than ~r^n~. So their sum is greater than ~n~ times ~r^n~:

   $$nr^n\leqslant1+r+r^2+\ldots+r^{n-1}$$

   This sum is equal to $\dfrac{1-r^n}{1-r}$. Since $1-r^n\leqslant1$ and ~1-r>0~, we obtain $nr^n\leqslant\dfrac{1}{1-r}$.

   **The limit of ~nq^n~.** We have ~q=r^2~, so $nq^n=(nr^n)\times r^n$. We multiply the previous inequality by ~r^n~, which is positive:

   $$0\leqslant nq^n\leqslant\dfrac{r^n}{1-r}$$

   The number ~r~ does not depend on ~n~ and ~0<r<1~, so ~r^n~ tends to ~0~, and so does the right-hand side. By the squeeze theorem:

   $$\lim\limits_{n \to +\infty} nq^n=0$$

   **Conclusion.** Since ~q^n~ tends to ~0~, $\dfrac{1-q^n}{p}$ tends to $\dfrac{1}{p}$. Taking the difference, ~(S_n)~ has a finite limit: **~X~ has an expected value, and $E(X)=\dfrac{1}{p}$.**

3. If the first trial is a success (probability ~p~), we have made ~1~ trial. If it is a failure (probability ~q~), one trial has been made and ~m~ more are needed on average, which makes ~1+m~ in total. So:

   $$m=p\times1+q\times(1+m)$$

   We expand, then we use ~p+q=1~:

   $$\begin{align*} m &= p+q+qm \\ m-qm &= 1 \\ pm &= 1 \end{align*}$$

   Since $p\neq0$, we find **$m=\dfrac{1}{p}$** again.

   **This argument is not enough.** We assumed from the start that ~X~ has a finite expected value. The calculation only shows this: if the expected value exists, it is $\dfrac{1}{p}$. It is question 2) that proves that it exists.

4.
   a. As long as we draw black balls, the urn gains one black ball at each draw. So, before draw number ~i~, it contains one red ball and ~i~ black balls, and this draw gives a black ball with probability $\dfrac{i}{i+1}$. Here is the tree for the first three draws (R for red, B for black):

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

      For ~k=1~, $P(Y=1)=\dfrac{1}{2}$. For $k\geqslant2$, the event $\{Y>k-1\}$ is made up of the mutually exclusive events $\{Y=k\}$ and $\{Y>k\}$, so:

      $$\begin{align*} P(Y=k) &= P(Y>k-1)-P(Y>k) \\ &= \dfrac{1}{k}-\dfrac{1}{k+1} \\ &= \dfrac{1}{k(k+1)} \end{align*}$$

      This formula also gives $\dfrac{1}{2}$ for ~k=1~: **it is true for every integer $k\geqslant1$**.

      The probability of having drawn the red ball in at most ~k~ draws is $1-\dfrac{1}{k+1}$, which tends to ~1~ as ~k~ tends to $+\infty$. **So we are almost certain to draw it in the end.**

   b. We apply the definition. For every integer $k\geqslant1$, $k\times P(Y=k)=\dfrac{1}{k+1}$. So the sum to study, called ~T_n~, is:

      $$T_n=\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n+1}$$

      The sum $\dfrac{1}{k+1}+\dfrac{1}{k+2}+\ldots+\dfrac{1}{2k}$ has ~k~ terms, all greater than or equal to $\dfrac{1}{2k}$. So it is greater than or equal to $k\times\dfrac{1}{2k}=\dfrac{1}{2}$. With ~k=2~, then ~k=4~, then ~k=8~:

      $$\begin{align*} T_3 &= T_1+\dfrac{1}{3}+\dfrac{1}{4}\geqslant\dfrac{1}{2}+\dfrac{1}{2} \\ T_7 &= T_3+\dfrac{1}{5}+\ldots+\dfrac{1}{8}\geqslant1+\dfrac{1}{2} \\ T_{15} &= T_7+\dfrac{1}{9}+\ldots+\dfrac{1}{16}\geqslant\dfrac{3}{2}+\dfrac{1}{2} \end{align*}$$

      We can go on for ever, doubling ~k~: we add at least $\dfrac{1}{2}$ each time. So the sequence ~(T_n)~ eventually exceeds any number. Since it is increasing, it then stays above it: it has no finite limit. **~Y~ has no finite expected value.** We are almost certain to draw the red ball, but the mean number of draws does not exist.

      So, for ~Y~, writing “let ~m~ be the expected value” as in question 3) would be meaningless: we must first know that it exists.
