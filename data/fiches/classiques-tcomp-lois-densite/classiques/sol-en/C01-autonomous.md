For one nucleus, we only know probabilities; for a very large number of nuclei, these probabilities become almost certainties.

1. For all $t\geqslant 0$, $P(T>t)=\mathrm{e}^{-\lambda t}$. So the half-life satisfies $\mathrm{e}^{-\lambda h}=\dfrac{1}{2}$, that is $\lambda h=\ln(2)$. With ~h=8~, **$\lambda=\dfrac{\ln(2)}{8}\approx 0.0866$** per day. We deduce:

   $$\begin{align*} P(T>t) &= \mathrm{e}^{-\ln(2)\times t/8} \\ &= \left(\mathrm{e}^{-\ln(2)}\right)^{t/8} \\ &= \left(\dfrac{1}{2}\right)^{t/8} \end{align*}$$

   The mean lifetime is the reciprocal of the parameter:

   $$E(T)=\dfrac{1}{\lambda}=\dfrac{8}{\ln(2)}\approx 11.5$$

   **A nucleus lives for about ~11.5~ days on average, more than the half-life.** The probability of exceeding this mean is:

   $$P\left(T>\dfrac{1}{\lambda}\right)=\mathrm{e}^{-1}\approx 0.3679$$

   So fewer than half of the nuclei exceed the mean: a few very long lifetimes pull it upwards.

2.
   a. **The sentence is wrong.** The exponential distribution is memoryless, and $24+8=32$:

      $$P_{T>24}(T>32)=P(T>8)=\dfrac{1}{2}$$

      The nucleus has exactly one chance in two of lasting ~8~ more days, like a new nucleus: it does not grow old.

   b. **The sentence is wrong.** Two half-lives make ~16~ days, and:

      $$P(T>16)=\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$$

      On average, a quarter of the nuclei remain.

   c. **The sentence is wrong.** Let ~R~ be the number of nuclei intact after ~8~ days. Each nucleus is intact with probability $\dfrac{1}{2}$, independently of the others: ~R~ follows the binomial distribution with parameters ~1000000~ and $\dfrac{1}{2}$. Its expected value is ~500000~ and its standard deviation is:

      $$\sqrt{1000000\times\dfrac{1}{2}\times\dfrac{1}{2}}=\sqrt{250000}=500$$

      The standard deviation is only ~0.1~% of the expected value. Being ~1~% away from the expected value, that is ~10~ standard deviations, practically never happens. **We can predict nothing for one nucleus, but almost everything for the sample: about ~500000~ nuclei will be left.**

3. At time ~t~, each nucleus is intact with probability $\mathrm{e}^{-\lambda t}$. The number of intact nuclei follows a binomial distribution, with expected value $N(t)=1000000\,\mathrm{e}^{-\lambda t}$. We differentiate:

   $$\begin{align*} N'(t) &= 1000000\times(-\lambda)\,\mathrm{e}^{-\lambda t} \\ &= -\lambda N(t) \end{align*}$$

   **So ~N~ is a solution of $y'=-\lambda y$.** One thousandth of the nuclei remain when $\mathrm{e}^{-\lambda t}=\dfrac{1}{1000}$:

   $$\begin{align*} -\lambda t &= -\ln(1000) \\ t &= \dfrac{8\ln(1000)}{\ln(2)} \\ t &\approx 79.7 \end{align*}$$

   **The waste must be kept for about ~80~ days, that is ten half-lives.** For any radioactive element, each half-life divides the mean number of nuclei by ~2~. After ten half-lives, it is divided by $2^{10}=1024$: slightly less than one thousandth of the nuclei remain, whatever the half-life.

4.
   a. The exponential distribution is memoryless: a nucleus that is intact in the morning decays during the day with the same probability as a new nucleus, $P(T\leqslant 1)$.

      $$p=1-\mathrm{e}^{-\lambda}=1-\left(\dfrac{1}{2}\right)^{1/8}\approx 0.0830$$

      Each day is a trial whose success is "the nucleus decays", with probability ~p~, whatever the past. **The position ~K~ of the first success follows the geometric distribution with parameter ~p~.** The event $\{K>8\}$ means that the first ~8~ days are failures:

      $$\begin{align*} P(K>8) &= (1-p)^8 \\ &= \left(\left(\dfrac{1}{2}\right)^{1/8}\right)^8 \\ &= \dfrac{1}{2} \end{align*}$$

      We find the half-life of ~8~ days again.

   b. Each day, we draw a random number for each nucleus that is still intact.

      ```python
      from random import random

      def half_life(n):
          p = 1 - 0.5 ** (1 / 8)
          intact = n
          days = 0
          while intact > n / 2:
              lost = 0
              for k in range(intact):
                  if random() < p:
                      lost = lost + 1
              intact = intact - lost
              days = days + 1
          return days

      for run in range(5):
          print(half_life(10000))
      ```

      **The program displays the values ~8~ and ~9~.** After ~8~ days, about half of the nuclei remain. Sometimes this is slightly more than ~5000~: one more day is then needed.
