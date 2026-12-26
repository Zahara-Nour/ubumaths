We first find the limit for ~0~ successes, using the logarithm. Then a simple quotient takes us from ~k~ to ~k+1~ successes.

1. **Case ~k=0~.** Having no success means having ~n~ failures, so $P(X_n=0)=\left(1-\dfrac{\lambda}{n}\right)^n$.

   Let $h=-\dfrac{\lambda}{n}$. Since $n>\lambda>0$, we have ~-1<h<0~, so ~1+h>0~ and $h\neq0$. Moreover, $n=-\dfrac{\lambda}{h}$. So:

   $$\begin{align*} \ln\left(P(X_n=0)\right) &= n\ln(1+h) \\ &= -\lambda\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   Now $\ln(1)=0$, so:

   $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

   This is the rate of change of $\ln$ between ~1~ and ~1+h~. The function $\ln$ is differentiable at ~1~, with derivative $\dfrac{1}{1}=1$, so this rate tends to ~1~ as ~h~ tends to ~0~.

   As ~n~ tends to $+\infty$, ~h~ tends to ~0~. By composition, $\ln\left(P(X_n=0)\right)$ tends to $-\lambda$. The exponential function is continuous at $-\lambda$, so **$P(X_n=0)$ tends to $e^{-\lambda}$**.

   **From ~k~ to ~k+1~ successes.** Let ~k~ be a fixed natural number, ~n>k~ and $n>\lambda$. Let $q=1-\dfrac{\lambda}{n}$, which is not zero. Then:

   $$\begin{align*} P(X_n=k+1) &= \binom{n}{k+1}\left(\dfrac{\lambda}{n}\right)^{k+1}q^{n-k-1} \\ P(X_n=k) &= \binom{n}{k}\left(\dfrac{\lambda}{n}\right)^{k}q^{n-k} \end{align*}$$

   We compare the coefficients. Since $(k+1)!=(k+1)\times k!$ and $(n-k)!=(n-k)\times(n-k-1)!$:

   $$\begin{align*} \binom{n}{k+1} &= \dfrac{n!}{(k+1)!(n-k-1)!} \\ &= \dfrac{n-k}{k+1}\times\dfrac{n!}{k!(n-k)!} \\ &= \dfrac{n-k}{k+1}\times\binom{n}{k} \end{align*}$$

   So the quotient of the coefficients is $\dfrac{n-k}{k+1}$. Since $q=\dfrac{n-\lambda}{n}$, the quotient of the powers is:

   $$\dfrac{\lambda}{n}\times\dfrac{n}{n-\lambda}=\dfrac{\lambda}{n-\lambda}$$

   We multiply, then swap the denominators:

   $$\dfrac{P(X_n=k+1)}{P(X_n=k)}=\dfrac{\lambda}{k+1}\times\dfrac{n-k}{n-\lambda}$$

   Dividing the numerator and the denominator of the last fraction by ~n~, we obtain:

   $$\dfrac{n-k}{n-\lambda}=\dfrac{1-\dfrac{k}{n}}{1-\dfrac{\lambda}{n}}$$

   Since ~k~ and $\lambda$ are fixed, $\dfrac{k}{n}$ and $\dfrac{\lambda}{n}$ tend to ~0~. As a quotient of limits, this fraction tends to ~1~. So **$\dfrac{P(X_n=k+1)}{P(X_n=k)}$ tends to $\dfrac{\lambda}{k+1}$**.

   **Induction.** For ~k=0~, the formula gives $e^{-\lambda}$, because $\lambda^0=1$ and $0!=1$: it is true. Suppose that $P(X_n=k)$ tends to $e^{-\lambda}\times\dfrac{\lambda^k}{k!}$ for some natural number ~k~. We write:

   $$P(X_n=k+1)=P(X_n=k)\times\dfrac{P(X_n=k+1)}{P(X_n=k)}$$

   Both factors have a limit. As a product of limits, $P(X_n=k+1)$ tends to:

   $$e^{-\lambda}\times\dfrac{\lambda^k}{k!}\times\dfrac{\lambda}{k+1}=e^{-\lambda}\times\dfrac{\lambda^{k+1}}{(k+1)!}$$

   This is the formula for ~k+1~. **So it is true for every natural number ~k~.**

2. **The parameter.** We divide the total number of deaths by the number of records:

   $$\begin{align*} \lambda &= \dfrac{0\times109+1\times65+2\times22+3\times3+4\times1}{200} \\ &= \dfrac{122}{200}=0.61 \end{align*}$$

   **The comparison.** We calculate $200\times e^{-0.61}\times\dfrac{0.61^k}{k!}$:

   | Number of deaths | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | Observed records | $109$ | $65$ | $22$ | $3$ | $1$ |
   | Theoretical frequencies | $108.7$ | $66.3$ | $20.2$ | $4.1$ | $0.6$ |

   The bar chart compares the records and the theory, whose frequencies are rounded to the nearest whole number.

   ```barres
   titre: Deaths per record: records and theory
   axes: number of deaths ; number of records
   données Records: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Records: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Records: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Records: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Records: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Records: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Records: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Records: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Records: 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2
   données Records: 3 ; 3 ; 3
   données Records: 4
   données Theory: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Theory: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Theory: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Theory: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Theory: 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0 ; 0
   données Theory: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Theory: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Theory: 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1 ; 1
   données Theory: 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2 ; 2
   données Theory: 3 ; 3 ; 3 ; 3
   données Theory: 4
   valeurs: oui
   ```

   **The agreement is remarkable**: the gap is never more than ~2~ records out of ~200~.

   **The explanation.** An army corps has many soldiers, and each of them has a very small probability of being killed in this way during the year. If we assume that these accidents are independent, the number of deaths follows a binomial distribution with many trials and a very rare success. **By question 1), a Poisson distribution can replace it.** The mean number of deaths is enough: we need neither the number of soldiers, nor the risk for each of them.

3. **The distribution of ~T~.** For each misprint, the trial has two outcomes: it is on the page (success), with probability $\dfrac{1}{300}$, or it is not. The ~300~ misprints are placed identically and independently, and ~T~ counts the successes. So **~T~ follows the distribution $\mathcal{B}\left(300\,;\dfrac{1}{300}\right)$**. Since $\dfrac{1}{300}$ is equal to $\dfrac{\lambda}{300}$ with $\lambda=1$, we replace it with the Poisson distribution with parameter ~1~, followed by a random variable ~Y~.

   **No misprint.**

   $$\begin{align*} P(T=0) &= \left(\dfrac{299}{300}\right)^{300}\approx0.3673 \\ P(Y=0) &= e^{-1}\approx0.3679 \end{align*}$$

   **At least ~3~ misprints.** We use the complementary event. With the exact distribution, the calculator gives:

   $$P(T\geqslant3)=1-P(T\leqslant2)\approx0.0800$$

   With the Poisson distribution:

   $$\begin{align*} P(Y\geqslant3) &= 1-e^{-1}\left(1+1+\dfrac{1}{2}\right) \\ &= 1-\dfrac{5}{2e}\approx0.0803 \end{align*}$$

   The two distributions give almost the same results.

   **Pages without any misprint.** Each page has about a ~37~% chance of having no misprint, and $300\times0.367\approx110$. **We can expect about ~110~ pages without any misprint**, more than a third of the book, even though there is one misprint per page on average.
