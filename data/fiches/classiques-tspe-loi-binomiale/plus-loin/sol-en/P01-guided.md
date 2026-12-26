When the number of trials grows and success becomes rarer in the same proportion, the binomial probabilities settle down. We first find the limit for ~0~ successes, then go from ~k~ to ~k+1~ successes.

1.
   a. The trial has two outcomes, success, with probability $\dfrac{2}{n}$, and failure. It is repeated ~n~ times, identically and independently, and $X_n$ counts the successes. So **$X_n$ follows the distribution $\mathcal{B}\left(n\,;\dfrac{2}{n}\right)$**.

   b. The calculator gives these values of $P(X_n=k)$:

      | $k$ | $n=10$ | $n=100$ | $n=1000$ |
      | --- | --- | --- | --- |
      | $0$ | $0.1074$ | $0.1326$ | $0.1351$ |
      | $1$ | $0.2684$ | $0.2707$ | $0.2707$ |
      | $2$ | $0.3020$ | $0.2734$ | $0.2709$ |
      | $3$ | $0.2013$ | $0.1823$ | $0.1806$ |
      | $4$ | $0.0881$ | $0.0902$ | $0.0902$ |

   c. The last two columns are almost the same, although ~n~ has been multiplied by ~10~. **Each probability seems to approach a limit.**

2.
   a. We have $\lambda>0$ and $n>\lambda$. Dividing by ~n~, which is positive, gives $0<\dfrac{\lambda}{n}<1$: this is indeed a probability. Having no success means having ~n~ failures, so:

      $$P(X_n=0)=\left(1-\dfrac{\lambda}{n}\right)^n$$

   b. Since $\ln(1)=0$:

      $$\dfrac{\ln(1+h)}{h}=\dfrac{\ln(1+h)-\ln(1)}{h}$$

      This is the rate of change of $\ln$ between ~1~ and ~1+h~. The function $\ln$ is differentiable at ~1~, so this rate tends to its derivative at ~1~, which is $\dfrac{1}{1}=1$. **The limit is ~1~.**

   c. By question 2) a), the number $h=-\dfrac{\lambda}{n}$ satisfies ~-1<h<0~. So ~1+h>0~ and $h\neq0$. Moreover, $n=-\dfrac{\lambda}{h}$. Using $\ln(a^n)=n\ln(a)$:

      $$\begin{align*} \ln\left(P(X_n=0)\right) &= n\ln(1+h) \\ &= -\dfrac{\lambda}{h}\times\ln(1+h) \\ &= -\lambda\times\dfrac{\ln(1+h)}{h} \end{align*}$$

   d. As ~n~ tends to $+\infty$, $h=-\dfrac{\lambda}{n}$ tends to ~0~, because $\lambda$ is fixed. By question 2) b) and by composition, $\dfrac{\ln(1+h)}{h}$ tends to ~1~. So $\ln\left(P(X_n=0)\right)$ tends to $-\lambda$.

      Now $P(X_n=0)$ is the exponential of its logarithm, and the exponential function is continuous at $-\lambda$. So:

      $$\lim\limits_{n \to +\infty} P(X_n=0)=e^{-\lambda}$$

3.
   a. Let $q=1-\dfrac{\lambda}{n}$ be the probability of failure. Then:

      $$\begin{align*} P(X_n=k+1) &= \binom{n}{k+1}\left(\dfrac{\lambda}{n}\right)^{k+1}q^{n-k-1} \\ P(X_n=k) &= \binom{n}{k}\left(\dfrac{\lambda}{n}\right)^{k}q^{n-k} \end{align*}$$

      The second number is not zero, because $\dfrac{\lambda}{n}\neq0$ and $q\neq0$. We first compare the coefficients. Since $(k+1)!=(k+1)\times k!$ and $(n-k)!=(n-k)\times(n-k-1)!$:

      $$\begin{align*} \binom{n}{k+1} &= \dfrac{n!}{(k+1)!(n-k-1)!} \\ &= \dfrac{n-k}{k+1}\times\dfrac{n!}{k!(n-k)!} \\ &= \dfrac{n-k}{k+1}\times\binom{n}{k} \end{align*}$$

      So the quotient of the coefficients is $\dfrac{n-k}{k+1}$. In the quotient of the powers, one factor $\dfrac{\lambda}{n}$ remains in the numerator and one factor ~q~ in the denominator. Since $q=\dfrac{n-\lambda}{n}$, it is equal to:

      $$\dfrac{\lambda}{n}\times\dfrac{n}{n-\lambda}=\dfrac{\lambda}{n-\lambda}$$

      Multiplying these two results gives **the required formula**.

   b. We divide the numerator and the denominator by ~n~:

      $$\dfrac{n-k}{n-\lambda}=\dfrac{1-\dfrac{k}{n}}{1-\dfrac{\lambda}{n}}$$

      The numbers ~k~ and $\lambda$ are fixed, so $\dfrac{k}{n}$ and $\dfrac{\lambda}{n}$ tend to ~0~. As a quotient of limits, **this fraction tends to ~1~**. Now the quotient in question 3) a) can also be written:

      $$\dfrac{\lambda}{k+1}\times\dfrac{n-k}{n-\lambda}$$

      The first factor does not depend on ~n~. So **this quotient tends to $\dfrac{\lambda}{k+1}$**.

   c. *Base case.* For ~k=0~, we have $\lambda^0=1$ and $0!=1$: the formula gives $e^{-\lambda}$. This is the limit found in question 2) d).

      *Inductive step.* Let ~k~ be a natural number for which $P(X_n=k)$ tends to $e^{-\lambda}\times\dfrac{\lambda^k}{k!}$. For ~n>k~ and $n>\lambda$:

      $$P(X_n=k+1)=P(X_n=k)\times\dfrac{P(X_n=k+1)}{P(X_n=k)}$$

      The first factor has a limit by the induction hypothesis, the second by question 3) b). As a product of limits, $P(X_n=k+1)$ tends to:

      $$e^{-\lambda}\times\dfrac{\lambda^k}{k!}\times\dfrac{\lambda}{k+1}=e^{-\lambda}\times\dfrac{\lambda^{k+1}}{(k+1)!}$$

      This is the formula for ~k+1~.

      *Conclusion.* **The formula is true for every natural number ~k~.**

4.
   a. For $\lambda=2$, we calculate $e^{-2}\times\dfrac{2^k}{k!}$:

      | $k$ | $P(Y=k)$ |
      | --- | --- |
      | $0$ | $0.1353$ |
      | $1$ | $0.2707$ |
      | $2$ | $0.2707$ |
      | $3$ | $0.1804$ |
      | $4$ | $0.0902$ |

      These values are very close to the column ~n=1000~ of the table: the gap is never more than ~0.0003~. **The columns do settle down towards the Poisson distribution.**

   b. When ~n~ is large, $P(X_n=k)$ is close to its limit, which is $P(Y=k)$. **We can replace the distribution $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$ with the Poisson distribution with parameter $\lambda$**: this is the number of trials multiplied by the probability of success.

5.
   a. We count the deaths, then divide by the number of records:

      $$\begin{align*} \lambda &= \dfrac{0\times109+1\times65+2\times22+3\times3+4\times1}{200} \\ &= \dfrac{122}{200}=0.61 \end{align*}$$

      **There are on average ~0.61~ deaths per record.**

   b. We calculate $200\times e^{-0.61}\times\dfrac{0.61^k}{k!}$:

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

      **The agreement is remarkable**: the gap is never more than ~2~ records out of ~200~, although we chose only one number, $\lambda=0.61$.

   c. An army corps has many soldiers, and each of them has a very small probability of being killed in this way during the year. If we assume that these accidents are independent, the number of deaths follows a binomial distribution with many trials and a very rare success. **By question 4) b), a Poisson distribution can replace it.** We **did not need the number of soldiers**, nor the risk for each of them: the mean number of deaths is enough.

6.
   a. For each misprint, the trial has two outcomes: it is on the page (success), with probability $\dfrac{1}{300}$, or it is not. There are ~300~ misprints, placed identically and independently, and ~T~ counts the successes. So **~T~ follows the distribution $\mathcal{B}\left(300\,;\dfrac{1}{300}\right)$**. Since $\dfrac{1}{300}$ is equal to $\dfrac{\lambda}{300}$ with $\lambda=1$, **the parameter is $\lambda=1$**.

   b. With the exact distribution, then with the Poisson distribution:

      $$\begin{align*} P(T=0) &= \left(\dfrac{299}{300}\right)^{300}\approx0.3673 \\ P(Y=0) &= e^{-1}\approx0.3679 \end{align*}$$

   c. The complement of "at least ~3~ misprints" is "~0~, ~1~ or ~2~ misprints". With the exact distribution, the calculator gives:

      $$P(T\geqslant3)=1-P(T\leqslant2)\approx0.0800$$

      With the Poisson distribution with parameter ~1~, we have $P(Y=0)=e^{-1}$, $P(Y=1)=e^{-1}$ and $P(Y=2)=\dfrac{e^{-1}}{2}$. So:

      $$\begin{align*} P(Y\geqslant3) &= 1-e^{-1}\left(1+1+\dfrac{1}{2}\right) \\ &= 1-\dfrac{5}{2e}\approx0.0803 \end{align*}$$

      **The two distributions give almost the same result**: the gap is less than ~0.001~ in both cases.

   d. Each page has about a ~37~% chance of having no misprint, and $300\times0.367\approx110$. **We can expect about ~110~ pages without any misprint**, more than a third of the book, even though there is one misprint per page on average: chance does not spread the misprints evenly.
