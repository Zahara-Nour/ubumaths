A misprint on a page, a breakdown, an accident: at each trial the event is rare, but there are many trials. How many times does it happen? The binomial distribution gives the answer, with heavy calculations. We will replace it with a simpler distribution, named after the French mathematician Siméon Denis Poisson (1781-1840).

1. **Observing.** Let ~n~ be an integer, $n\geqslant3$. We repeat ~n~ times, identically and independently, a trial whose probability of success is $\dfrac{2}{n}$. Let $X_n$ be the number of successes. The larger ~n~ is, the more trials there are, and the rarer success is at each trial.
   a. What is the distribution of $X_n$?
   b. Using a calculator, complete the columns ~n=10~ and ~n=1000~ of this table, which gives $P(X_n=k)$ (round to within $10^{-4}$).

      | $k$ | $n=10$ | $n=100$ | $n=1000$ |
      | --- | --- | --- | --- |
      | $0$ | | $0.1326$ | |
      | $1$ | | $0.2707$ | |
      | $2$ | | $0.2734$ | |
      | $3$ | | $0.1823$ | |
      | $4$ | | $0.0902$ | |

   c. What seems to happen to these probabilities as ~n~ becomes very large?
2. **No success.** From now on, $\lambda$ ("lambda") is a fixed, strictly positive real number. For every integer $n>\lambda$, the random variable $X_n$ follows the distribution $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$. Question 1) is the case $\lambda=2$.
   a. Explain why $0<\dfrac{\lambda}{n}<1$, then express $P(X_n=0)$ in terms of ~n~ and $\lambda$.
   b. For ~h>-1~ and $h\neq0$, write $\dfrac{\ln(1+h)}{h}$ as a rate of change of the function $\ln$ at ~1~. Deduce that:

      $$\lim\limits_{h \to 0} \dfrac{\ln(1+h)}{h}=1$$

   c. Let $h=-\dfrac{\lambda}{n}$. Show that:

      $$\ln\left(P(X_n=0)\right)=-\lambda\times\dfrac{\ln(1+h)}{h}$$

   d. Deduce that:

      $$\lim\limits_{n \to +\infty} P(X_n=0)=e^{-\lambda}$$

3. **From one number of successes to the next.** Let ~k~ be a fixed natural number (possibly zero). Take an integer ~n~ such that $n>k$ and $n>\lambda$.
   a. Recall that $\binom{n}{k}=\dfrac{n!}{k!(n-k)!}$. Show that:

      $$\dfrac{P(X_n=k+1)}{P(X_n=k)}=\dfrac{n-k}{k+1}\times\dfrac{\lambda}{n-\lambda}$$

   b. Find the limit of $\dfrac{n-k}{n-\lambda}$ as ~n~ tends to $+\infty$. Deduce that the quotient in question 3) a) tends to $\dfrac{\lambda}{k+1}$.
   c. Prove by induction that, for every natural number ~k~:

      $$\lim\limits_{n \to +\infty} P(X_n=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

4. **A new distribution.** We say that a random variable ~Y~ follows the **Poisson distribution** with parameter $\lambda$ if its values are all the natural numbers ~0~, ~1~, ~2~, … and if, for every natural number ~k~:

   $$P(Y=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

   Unlike a binomial variable, ~Y~ can take infinitely many values. We accept that the sum $P(Y=0)+P(Y=1)+\ldots+P(Y=m)$ tends to ~1~ as the integer ~m~ tends to $+\infty$: so we can still use the complementary event. We also accept that $\lambda$ is the mean value of ~Y~: it is the average number of events.

   a. For $\lambda=2$, calculate $P(Y=k)$ for ~k~ from ~0~ to ~4~ (round to within $10^{-4}$). Compare with the table in question 1).
   b. According to question 3), which distribution can replace $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$ when ~n~ is large?
5. **Horse kicks.** In 1898, Ladislaus von Bortkiewicz published ~200~ records. Each one gives the number of soldiers killed by a horse kick, in one year, in one Prussian army corps.

   | Number of deaths | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | Number of records | $109$ | $65$ | $22$ | $3$ | $1$ |

   a. Calculate the mean number of deaths per record.
   b. We choose this number for $\lambda$, and ~Y~ follows the Poisson distribution with parameter $\lambda$. Calculate the theoretical frequencies $200\times P(Y=k)$ for ~k~ from ~0~ to ~4~ (round to within ~0.1~). Compare with the records.
   c. Why is a Poisson distribution suitable for this situation? Did we need to know the number of soldiers?
6. **Misprints in a book.** A book of ~300~ pages contains ~300~ misprints. Each one has the same probability of being on each of the pages, independently of the others. We open the book at a page chosen in advance, and let ~T~ be the number of misprints on that page.
   a. Explain why ~T~ follows the distribution $\mathcal{B}\left(300\,;\dfrac{1}{300}\right)$. What is the parameter $\lambda$ of the Poisson distribution that replaces it?
   b. Calculate the probability that the page has no misprint, with the exact distribution of ~T~, then with the Poisson distribution (round to within $10^{-4}$).
   c. Do the same for the probability that the page has at least ~3~ misprints. Show that the Poisson distribution gives $1-\dfrac{5}{2e}$.
   d. There are as many misprints as pages. About how many pages without any misprint can we expect?
