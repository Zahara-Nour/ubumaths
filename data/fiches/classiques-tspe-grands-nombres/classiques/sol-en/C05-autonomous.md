The roulette wheel has no memory. The law of large numbers is about the frequency of red, not about the number of reds.

1. The spins are independent. The probability of getting ten reds in a row is:

   $$p^{10}=\left(\dfrac{18}{37}\right)^{10}\approx 0.00074$$

   Red and black have the same probability ~p~. Ten reds followed by a black, or eleven reds: so these two sequences have the same probability, $p^{10}\times p=p^{11}\approx 0.00036$.

   **The player is wrong.** Getting eleven reds in a row is very rare, but getting ten reds then a black is exactly as rare. Once the ten reds have come up, the eleventh spin gives red or black with the same probability, $\dfrac{18}{37}$.

2. Let $R_n$ be the number of reds among the next ~n~ spins. We repeat the same trial independently and $R_n$ counts the reds, so $R_n$ follows the distribution $\mathcal{B}(n\,;p)$, with expected value ~np~. The frequency is $T_n=\dfrac{10+R_n}{n+10}$. By linearity of expectation, then dividing by ~n~:

   $$E(T_n)=\dfrac{10+np}{n+10}=\dfrac{\dfrac{10}{n}+p}{1+\dfrac{10}{n}}$$

   Now $\lim\limits_{n \to +\infty} \dfrac{10}{n} = 0$. By the limits of a sum and of a quotient, **$E(T_n)$ tends to $p=\dfrac{18}{37}$.**

   Among the next ~n~ spins, there are on average as many blacks as reds, ~np~ of each colour. **So on average, red's lead stays at ~10~, whatever ~n~ is.** Black does not catch up. The frequency gets closer to ~p~ because this lead is divided by a larger and larger number of spins: it is diluted.

3.
   a. $S_n$ follows the distribution $\mathcal{B}(n\,;p)$, so its variance is $np(1-p)$. Since $F_n=\dfrac{S_n}{n}$, the variance of $F_n$ is $\dfrac{np(1-p)}{n^2}=\dfrac{p(1-p)}{n}$. **The standard deviation of $S_n$ is $\sqrt{n}\times\sqrt{p(1-p)}$ and that of $F_n$ is $\dfrac{\sqrt{p(1-p)}}{\sqrt{n}}$.**

      As ~n~ tends to $+\infty$, $\sqrt{n}$ tends to $+\infty$. So the standard deviation of $S_n$ tends to $+\infty$: the number of reds is more and more spread out around ~np~, and it is less and less common for it to stay within ~10~ of it. The standard deviation of $F_n$ tends to ~0~: the frequency is more and more concentrated around ~p~.

      **The law of large numbers says that the probability that the frequency differs from ~p~ by at least ~0.01~ tends to ~0~. It does not say that the number of reds gets closer to ~np~**: in fact, the opposite happens.
   b. We apply the Bienaymé-Chebyshev inequality to $F_n$, with expected value ~p~ and variance $\dfrac{p(1-p)}{n}$, and $\delta=0.01$:

      $$P(|F_n-p|\geqslant 0.01)\leqslant\dfrac{p(1-p)}{0.0001n}$$

      It is enough for this upper bound to be less than or equal to ~0.05~. Since $p(1-p)=\dfrac{18\times19}{37^2}=\dfrac{342}{1\,369}$:

      $$n\geqslant\dfrac{p(1-p)}{0.0001\times0.05}\approx 49\,963.5$$

      **The inequality guarantees the result from $n=49\,964$ onwards.** According to the table, the probability is already about ~0.045~ for $n=10\,000$: the inequality gives a sufficient condition, valid for all distributions, but far from necessary.
