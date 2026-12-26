We prove an inequality by induction, we use it to find the limit of $(q^n)$ for ~q>1~, then we reduce all the other cases to that one.

1. We fix a real number ~x> -1~. For every natural number ~n~, let $P(n)$ be the statement: “~(1+x)^n>=1+n x~”.

   **Base case.** ~(1+x)^0=1~ and ~1+0*x=1~, so $P(0)$ is true.

   **Inductive step.** Let ~n~ be a natural number such that $P(n)$ is true. **The assumption ~x> -1~ gives ~1+x>0~**: we can multiply both sides of ~(1+x)^n>=1+n x~ by ~1+x~ without reversing the inequality.

   $$\begin{align*} (1+x)^{n+1} &\geqslant (1+nx)(1+x) \\ &= 1+(n+1)x+nx^2 \\ &\geqslant 1+(n+1)x \end{align*}$$

   The second line is the expansion of the product, and the last one comes from ~n x^2>=0~. So $P(n+1)$ is true.

   **Conclusion.** By induction, ~(1+x)^n>=1+n x~ for every real number ~x> -1~ and every natural number ~n~.

2. **Case ~q>1~.** Let ~x=q-1~: ~x>0~ and ~q=1+x~. Bernoulli's inequality gives ~q^n>=1+n x~. Since ~x>0~, $\lim\limits_{n \to +\infty} (1+nx)=+\infty$. By the comparison theorem, **$\lim\limits_{n \to +\infty} q^n=+\infty$**.

   **Case ~0<q<1~.** Then $\dfrac{1}{q}>1$, so $\left(\dfrac{1}{q}\right)^n$ tends to $+\infty$ by the previous case. Now $q^n$ is the reciprocal of $\left(\dfrac{1}{q}\right)^n$, so **$\lim\limits_{n \to +\infty} q^n=0$**.

   **Case ~-1<q<0~.** We have $q^n=\left|q\right|^n$ if ~n~ is even and $q^n=-\left|q\right|^n$ if ~n~ is odd, so:

   $$-\left|q\right|^n\leqslant q^n\leqslant\left|q\right|^n$$

   Since $0<\left|q\right|<1$, $\left|q\right|^n$ and $-\left|q\right|^n$ tend to ~0~ by the previous case. By the squeeze theorem, **$\lim\limits_{n \to +\infty} q^n=0$**.

   **Case ~q=0~.** All the terms are zero from rank ~1~ onwards: the limit is again ~0~.

3. The cases ~q=1~ and ~q<=-1~ are left.

   **Case ~q=1~.** All the terms are equal to ~1~: the sequence tends to ~1~.

   For the other cases, we use a remark. The definition of a limit, finite or infinite, concerns all the terms from some rank onwards, so in particular those of even rank and those of odd rank. So if $(q^n)$ had a limit, these two sequences would have that same limit.

   **Case ~q=-1~.** The terms of even rank are equal to ~1~, those of odd rank are equal to ~-1~: these two sequences have different limits, so $(q^n)$ has no limit.

   **Case ~q< -1~.** For every natural number ~p~, $q^{2p}=\left(q^2\right)^p$ and $q^{2p+1}=q\times\left(q^2\right)^p$. Since ~q^2>1~, $\left(q^2\right)^p$ tends to $+\infty$. Since ~q<0~, we obtain:

   $$\lim\limits_{p \to +\infty} q^{2p}=+\infty$$

   $$\lim\limits_{p \to +\infty} q^{2p+1}=-\infty$$

   These limits are different, so $(q^n)$ has no limit.

   | Value of $q$ | Sequence $(q^n)$ |
   | --- | --- |
   | $q\leqslant-1$ | no limit |
   | $-1<q<1$ | tends to $0$ |
   | $q=1$ | tends to $1$ |
   | $q>1$ | tends to $+\infty$ |

4. After ~n~ steps, the quantity is equal to $1.01^n$. Bernoulli's inequality, with ~x=0.01~, gives $1.01^n\geqslant1+0.01n$. Now ~1+0.01n>1000~ is equivalent to ~n>99900~: it is guaranteed to exceed ~1000~ **from rank ~99901~ onwards**.

   ```python
   n = 0
   u = 1
   while u <= 1000:
       u = u * 1.01
       n = n + 1
   print(n)
   ```

   The program prints `695`: $1.01^{694}\approx997.8$ and $1.01^{695}\approx1007.8$. The first rank is **~695~**, more than ~100~ times smaller than the guaranteed rank. **Bernoulli's inequality proves that the quantity eventually exceeds any number, but it does not say how fast.**
