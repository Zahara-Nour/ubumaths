We prove an inequality by induction, we use it to find the limit of $(q^n)$ for ~q>1~, then we reduce all the other cases to that one.

1. We fix a real number ~x> -1~. For every natural number ~n~, let $P(n)$ be the statement: “~(1+x)^n>=1+n x~”.
   a. **Base case.** ~(1+x)^0=1~ and ~1+0*x=1~. Since ~1>=1~, $P(0)$ is true.
   b. **Inductive step.** Let ~n~ be a natural number such that $P(n)$ is true: ~(1+x)^n>=1+n x~. Since ~x> -1~, we have ~1+x>0~. **So we can multiply both sides by ~1+x~ without reversing the inequality**:

      $$(1+x)^{n+1}\geqslant(1+nx)(1+x)$$

      If ~1+x~ were negative, the inequality would have to be reversed, and the argument would no longer work.

   c. We expand:

      $$\begin{align*} (1+nx)(1+x) &= 1+x+nx+nx^2 \\ &= 1+(n+1)x+nx^2 \end{align*}$$

      Now ~n x^2>=0~, so ~(1+n x)(1+x)>=1+(n+1)x~. With question 1) b), we obtain ~(1+x)^{n+1}>=1+(n+1)x~: $P(n+1)$ is true.

      **Conclusion.** By induction, for every real number ~x> -1~ and for every natural number ~n~, **~(1+x)^n>=1+n x~**.

2.
   a. Since ~q>1~, the number ~x=q-1~ is strictly positive. So it satisfies ~x> -1~, and Bernoulli's inequality applies. Since ~1+x=q~, it reads ~q^n>=1+n x~.
   b. Since ~x>0~, $\lim\limits_{n \to +\infty} (1+nx)=+\infty$. Now ~q^n>=1+n x~ for every natural number ~n~. By the comparison theorem, **$\lim\limits_{n \to +\infty} q^n=+\infty$**.

3.
   a. Since ~0<q<1~, we have $\dfrac{1}{q}>1$. By question 2), the sequence with general term $\left(\dfrac{1}{q}\right)^n$ tends to $+\infty$. Now:

      $$q^n=\dfrac{1}{\left(\frac{1}{q}\right)^n}$$

      The reciprocal of a sequence that tends to $+\infty$ tends to ~0~. So **$\lim\limits_{n \to +\infty} q^n=0$**.

   b. Since ~q<0~, we have $q=-\left|q\right|$. So $q^n=\left|q\right|^n$ if ~n~ is even, and $q^n=-\left|q\right|^n$ if ~n~ is odd. Since $\left|q\right|^n\geqslant0$, in both cases:

      $$-\left|q\right|^n\leqslant q^n\leqslant\left|q\right|^n$$

      Since ~-1<q<0~, we have $0<\left|q\right|<1$. By question 3) a), $\left|q\right|^n$ tends to ~0~, and so does $-\left|q\right|^n$. By the squeeze theorem, **$\lim\limits_{n \to +\infty} q^n=0$**.

   c. If ~q=0~, all the terms are zero from rank ~1~ onwards: the sequence **tends to ~0~**. If ~q=1~, all the terms are equal to ~1~: the sequence **tends to ~1~**.

4. We use a remark. The definition of a limit, finite or infinite, concerns all the terms from some rank onwards. So it applies in particular to the terms of even rank, and to the terms of odd rank. Hence, if $(q^n)$ had a limit, these two sequences would have that same limit.
   a. The terms of even rank are equal to ~1~ and the terms of odd rank are equal to ~-1~. The former make up a sequence with limit ~1~, the latter a sequence with limit ~-1~. These limits are different, so the sequence $(q^n)$ **has no limit**.
   b. Since ~q< -1~, we have ~q^2>1~. By question 2), $\lim\limits_{p \to +\infty} \left(q^2\right)^p=+\infty$, so:

      $$\lim\limits_{p \to +\infty} q^{2p}=+\infty$$

      The number ~q~ is strictly negative. Multiplying by ~q~ a sequence that tends to $+\infty$, we obtain:

      $$\lim\limits_{p \to +\infty} q^{2p+1}=-\infty$$

      The terms of even rank and those of odd rank do not have the same limit, so the sequence $(q^n)$ **has no limit**.

5. We gather the results.

   | Value of $q$ | Sequence $(q^n)$ |
   | --- | --- |
   | $q\leqslant-1$ | no limit |
   | $-1<q<1$ | tends to $0$ |
   | $q=1$ | tends to $1$ |
   | $q>1$ | tends to $+\infty$ |

6.
   a. We apply the inequality with ~x=0.01~: $1.01^n\geqslant1+0.01n$. We are certain that $1.01^n>1000$ as soon as ~1+0.01n>1000~, that is ~n>99900~. So Bernoulli's inequality guarantees the result **from rank ~99901~ onwards**.
   b. We multiply by ~1.01~ as long as the quantity does not exceed ~1000~.

      ```python
      n = 0
      u = 1
      while u <= 1000:
          u = u * 1.01
          n = n + 1
      print(n)
      ```

      The program prints `695`: $1.01^{694}\approx997.8$ and $1.01^{695}\approx1007.8$. So the first rank is **~695~**.

   c. The guaranteed rank, ~99901~, is more than ~100~ times greater than the actual first rank, ~695~. **Bernoulli's inequality proves that the quantity eventually exceeds any number, but it does not say how fast.** It compares $1.01^n$ with ~1+0.01n~, which increases by the same amount at each step, whereas $1.01^n$ increases faster and faster.
