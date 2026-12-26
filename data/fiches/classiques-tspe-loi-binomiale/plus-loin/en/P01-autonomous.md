A misprint on a page, a breakdown, an accident: at each trial the event is rare, but there are many trials. To count these events, we will replace the binomial distribution with a simpler one, named after the French mathematician Siméon Denis Poisson (1781-1840).

Let $\lambda$ ("lambda") be a fixed, strictly positive real number. For every integer $n>\lambda$, the random variable $X_n$ follows the distribution $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$. The larger ~n~ is, the more trials there are, and the rarer success is at each trial. For $\lambda=2$, the calculator gives these values of $P(X_n=k)$:

| $k$ | $n=10$ | $n=100$ | $n=1000$ |
| --- | --- | --- | --- |
| $0$ | $0.1074$ | $0.1326$ | $0.1351$ |
| $1$ | $0.2684$ | $0.2707$ | $0.2707$ |
| $2$ | $0.3020$ | $0.2734$ | $0.2709$ |
| $3$ | $0.2013$ | $0.1823$ | $0.1806$ |
| $4$ | $0.0881$ | $0.0902$ | $0.0902$ |

1. **The limits.** Prove that, for every fixed natural number ~k~ (possibly zero):

   $$\lim\limits_{n \to +\infty} P(X_n=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

   You may first deal with the case ~k=0~: calculate the logarithm of $P(X_n=0)$, let $h=-\dfrac{\lambda}{n}$ and use a rate of change of the function $\ln$ at ~1~. You may then study the quotient $\dfrac{P(X_n=k+1)}{P(X_n=k)}$, and use induction on ~k~.
2. **Horse kicks.** We say that a random variable ~Y~ follows the **Poisson distribution** with parameter $\lambda$ if its values are all the natural numbers ~0~, ~1~, ~2~, … and if, for every natural number ~k~:

   $$P(Y=k)=e^{-\lambda}\times\dfrac{\lambda^k}{k!}$$

   Unlike a binomial variable, ~Y~ can take infinitely many values. We accept that the sum $P(Y=0)+P(Y=1)+\ldots+P(Y=m)$ tends to ~1~ as the integer ~m~ tends to $+\infty$: so we can still use the complementary event. We also accept that $\lambda$ is the mean value of ~Y~: it is the average number of events. By question 1), when ~n~ is large, this distribution can replace $\mathcal{B}\left(n\,;\dfrac{\lambda}{n}\right)$.

   In 1898, Ladislaus von Bortkiewicz published ~200~ records. Each one gives the number of soldiers killed by a horse kick, in one year, in one Prussian army corps.

   | Number of deaths | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | Number of records | $109$ | $65$ | $22$ | $3$ | $1$ |

   Compare these records with the frequencies $200\times P(Y=k)$ given by a Poisson distribution whose parameter is the mean number of deaths per record. Explain why such a distribution is suitable for this situation.
3. **Misprints in a book.** A book of ~300~ pages contains ~300~ misprints. Each one has the same probability of being on each of the pages, independently of the others. Let ~T~ be the number of misprints on a page chosen in advance. Calculate the probability that this page has no misprint, then the probability that it has at least ~3~: first with the exact distribution of ~T~, then with a Poisson distribution (round to within $10^{-4}$). About how many pages without any misprint can we expect?
