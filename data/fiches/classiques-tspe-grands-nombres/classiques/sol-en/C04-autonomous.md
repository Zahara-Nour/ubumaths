The observed proportion is the mean of a sample: we know its expected value, we find an upper bound for its variance, then we apply the Bienaymé-Chebyshev inequality.

1. Let $X_i$ be the random variable equal to ~1~ if person number ~i~ supports the candidate, and ~0~ otherwise. Then $E(X_i)=p$ and $V(X_i)=p-p^2=p(1-p)$. Moreover, $F_n=\dfrac{X_1+X_2+\ldots+X_n}{n}$. By linearity of expectation, $E(F_n)=p$. The trials are independent, so the variances add up:

   $$V(F_n)=\dfrac{1}{n^2}\times np(1-p)=\dfrac{p(1-p)}{n}$$

   We do not know ~p~, but:

   $$\dfrac{1}{4}-p(1-p)=\left(p-\dfrac{1}{2}\right)^2\geqslant 0$$

   So $p(1-p)\leqslant\dfrac{1}{4}$ and $V(F_n)\leqslant\dfrac{1}{4n}$. We apply the Bienaymé-Chebyshev inequality to $F_n$:

   $$P(|F_n-p|\geqslant\delta)\leqslant\dfrac{V(F_n)}{\delta^2}\leqslant\dfrac{1}{4n\delta^2}$$

   So it is enough to have $\dfrac{1}{4n\delta^2}\leqslant\alpha$, that is, $n\geqslant\dfrac{1}{4\alpha\delta^2}$. For $\delta=0.03$ and $\alpha=0.05$:

   $$\dfrac{1}{4\times0.05\times0.03^2}\approx 5\,555.6$$

   **It is enough to ask $5\,556$ people.**

2. By the formula $\dfrac{1}{4\alpha\delta^2}$:

   **For a precision twice as good**, we divide $\delta$ by ~2~, so $\delta^2$ by ~4~: **four times as many people are needed**, that is, $22\,223$.

   **For a risk half as large**, we divide $\alpha$ by ~2~: **twice as many people are needed**, that is, $11\,112$.

   **The size of the population plays no part**, as long as it is very large compared with ~n~: it is enough to ask as many people for a large city as for a whole country.

3. Let ~S~ be the number of supporters. We repeat the same trial ~n~ times independently and ~S~ counts the successes, with probability ~0.5~: ~S~ follows the distribution $\mathcal{B}(n\,;0.5)$, and $F_n=\dfrac{S}{n}$. For each ~k~, $P(S=k)=\dfrac{\binom{n}{k}}{2^n}$.

   The condition $\left|\dfrac{k}{n}-0.5\right|\geqslant 0.03$ can be written, multiplying by ~200n~, as $100\times|2k-n|\geqslant 6n$. It now contains only integers:

   ```python
   from math import comb

   def risk(n):
       s = 0
       for k in range(n + 1):
           if 100 * abs(2*k - n) >= 6 * n:
               s = s + comb(n, k)
       return s / 2**n

   print(round(risk(1000), 4))
   print(round(risk(1100), 5))
   ```

   The program displays `0.062`, then `0.04997`.

   With $1\,000$ people, the risk is about ~0.062~, whereas the inequality only says that it is at most $\dfrac{1}{3.6}\approx 0.278$. **About $1\,100$ people are enough to have precision ~0.03~ and risk ~0.05~: polling companies are not careless.** The Bienaymé-Chebyshev inequality is valid for all distributions; it gives a sufficient condition, but not the smallest possible size.

4. Here, $F_n$ is the mean of a sample from a distribution with expected value ~0.43~. Being outside the interval $]0.42\,;0.44[$ means differing from ~0.43~ by at least ~0.01~. The variance of $F_n$ is still at most $\dfrac{1}{4n}$. By the Bienaymé-Chebyshev inequality, with $\delta=0.01$:

   $$\begin{align*} P(|F_n-0.43|\geqslant 0.01) &\leqslant \dfrac{1}{4\times2\,000\,000\times0.01^2} \\ &\leqslant \dfrac{1}{800} \end{align*}$$

   **This probability is at most $\dfrac{1}{800}=0.00125$**: it was almost certain that the poll would announce Roosevelt's defeat.

   **Asking more people would not have helped.** By the law of large numbers, the observed frequency gets closer to the proportion among the people likely to answer, ~0.43~, and not to the proportion in the whole country. If the sample is badly chosen, the larger it is, the more certain we are to be wrong.
