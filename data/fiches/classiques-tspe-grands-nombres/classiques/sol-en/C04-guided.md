The observed frequency is the mean of a sample: the larger the sample, the smaller its variance, and the Bienaymé-Chebyshev inequality says how much.

1.
   a. $X_i$ is equal to ~1~ with probability ~p~ and to ~0~ otherwise, so $E(X_i)=p$ and $V(X_i)=p-p^2=p(1-p)$. By linearity of expectation:

      $$E(F_n)=\dfrac{1}{n}\times np=p$$

      The trials are independent, so we can add the variances:

      $$V(F_n)=\dfrac{1}{n^2}\times np(1-p)=\dfrac{p(1-p)}{n}$$

      **We do obtain $E(F_n)=p$ and $V(F_n)=\dfrac{p(1-p)}{n}$.**
   b. We expand the square:

      $$\begin{align*} \left(p-\dfrac{1}{2}\right)^2 &= p^2-p+\dfrac{1}{4} \\ &= \dfrac{1}{4}-p(1-p) \end{align*}$$

      A square is positive or zero, so $p(1-p)\leqslant\dfrac{1}{4}$. We divide by ~n~, which is strictly positive. **So $V(F_n)\leqslant\dfrac{1}{4n}$, whatever the value of ~p~.**

2.
   a. We apply the Bienaymé-Chebyshev inequality to $F_n$, with expected value ~p~ and variance at most $\dfrac{1}{4n}$, and $\delta=0.03$:

      $$\begin{align*} P(|F_n-p|\geqslant 0.03) &\leqslant \dfrac{V(F_n)}{0.03^2} \\ &\leqslant \dfrac{1}{4n\times0.0009} \\ &\leqslant \dfrac{1}{0.0036n} \end{align*}$$

   b. It is enough to have $\dfrac{1}{0.0036n}\leqslant 0.05$, that is:

      $$n\geqslant\dfrac{1}{0.0036\times0.05}\approx 5\,555.6$$

      **It is enough to ask $5\,556$ people.**

3.
   a. In the same way, with $\delta$ instead of ~0.03~:

      $$P(|F_n-p|\geqslant\delta)\leqslant\dfrac{1}{4n\delta^2}$$

      It is enough to have $\dfrac{1}{4n\delta^2}\leqslant\alpha$. We multiply by ~n~ and divide by $\alpha$, both strictly positive: **it is enough to have $n\geqslant\dfrac{1}{4\alpha\delta^2}$.**
   b. If we replace $\delta$ with $\dfrac{\delta}{2}$, then $\delta^2$ is divided by ~4~: **a precision twice as good requires four times as many people**. If we replace $\alpha$ with $\dfrac{\alpha}{2}$, **a risk half as large requires twice as many people**.

      For $\delta=0.015$ and $\alpha=0.05$:

      $$\dfrac{1}{4\times0.05\times0.015^2}\approx 22\,222.2$$

      **It is enough to ask $22\,223$ people.**
   c. **No**: the size of the population does not appear in the formula. As long as the population is very large compared with ~n~, it is enough to ask as many people for a large city as for a whole country.

4.
   a. We repeat the same trial, "ask one person", ~n~ times independently, and ~S~ counts the successes, "the person supports the candidate", with probability ~0.5~. **So ~S~ follows the distribution $\mathcal{B}(n\,;0.5)$.**

      For $n=1\,000$, we have $F_n=\dfrac{S}{1\,000}$. Saying that $|F_n-0.5|\geqslant 0.03$ means that $F_n\leqslant 0.47$ or that $F_n\geqslant 0.53$, so that $S\leqslant 470$ or that $S\geqslant 530$. These two events are mutually exclusive: **we add their probabilities, which gives the required equality.**
   b. We multiply both sides by ~2n~, which is strictly positive: the condition becomes $|2k-n|\geqslant 0.06n$. We multiply again by ~100~: **it is equivalent to $100\times|2k-n|\geqslant 6n$.**

      Moreover, $P(S=k)=\binom{n}{k}\times0.5^n=\dfrac{\binom{n}{k}}{2^n}$. We add up the binomial coefficients, then divide only once by $2^n$:

      ```python
      from math import comb

      def risk(n):
          s = 0
          for k in range(n + 1):
              if 100 * abs(2*k - n) >= 6 * n:
                  s = s + comb(n, k)
          return s / 2**n
      ```

   c. We call the function for the two sizes:

      ```python
      print(round(risk(1000), 4))
      print(round(risk(1100), 5))
      ```

      The program displays `0.062`, then `0.04997`. For $1\,000$ people, the inequality of question 2) a) only says that the risk is at most $\dfrac{1}{3.6}\approx 0.278$. It is in fact about ~0.062~, and it falls below ~0.05~ with $1\,100$ people, instead of $5\,556$.

      **Polling companies are not careless: with about $1\,100$ people chosen at random, the precision is ~3~ points with a risk of ~5~ %.** The Bienaymé-Chebyshev inequality gives a sufficient condition, valid for all distributions, but not the smallest possible size.

5.
   a. $F_n$ is the mean of a sample from a distribution with expected value ~0.43~. **By the law of large numbers, it gets closer to ~0.43~**, and not to the proportion in the whole country. More precisely, the probability that it differs from ~0.43~ by more than a fixed distance tends to ~0~.
   b. We apply the Bienaymé-Chebyshev inequality to $F_n$, with expected value ~0.43~ and variance at most $\dfrac{1}{4n}$, and $\delta=0.01$:

      $$\begin{align*} P(|F_n-0.43|\geqslant 0.01) &\leqslant \dfrac{1}{4\times2\,000\,000\times0.01^2} \\ &\leqslant \dfrac{1}{800} \end{align*}$$

      Now $\dfrac{1}{800}=0.00125$. **It is almost certain that the poll gives between ~42~ % and ~44~ %, and so announces Roosevelt's defeat.** Asking more people changes nothing: if the sample is badly chosen, the larger it is, the more certain we are to be wrong.
