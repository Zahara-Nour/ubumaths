For one nucleus, we only know probabilities; for a very large number of nuclei, these probabilities become almost certainties.

1.
   a. For the exponential distribution with parameter $\lambda$, $P(T\leqslant h)=1-\mathrm{e}^{-\lambda h}$. We solve:

      $$\begin{align*} 1-\mathrm{e}^{-\lambda h} &= \dfrac{1}{2} \\ \mathrm{e}^{-\lambda h} &= \dfrac{1}{2} \\ -\lambda h &= \ln\left(\dfrac{1}{2}\right) \\ \lambda h &= \ln(2) \end{align*}$$

      Since $\lambda>0$, **$h=\dfrac{\ln(2)}{\lambda}$**. With ~h=8~, we obtain **$\lambda=\dfrac{\ln(2)}{8}\approx 0.0866$** per day.

   b. For all $t\geqslant 0$:

      $$\begin{align*} P(T>t) &= \mathrm{e}^{-\lambda t} \\ &= \mathrm{e}^{-\ln(2)\times t/8} \\ &= \left(\mathrm{e}^{-\ln(2)}\right)^{t/8} \end{align*}$$

      Now $\mathrm{e}^{-\ln(2)}=\dfrac{1}{2}$. **So $P(T>t)=\left(\dfrac{1}{2}\right)^{t/8}$.** Every ~8~ days, this probability is divided by ~2~.

2.
   a. The expected value of an exponential distribution is the reciprocal of its parameter:

      $$E(T)=\dfrac{1}{\lambda}=\dfrac{8}{\ln(2)}\approx 11.5$$

      **A nucleus lives for about ~11.5~ days on average: this is more than the half-life.**

   b. We calculate the probability that ~T~ exceeds $\dfrac{1}{\lambda}$:

      $$P\left(T>\dfrac{1}{\lambda}\right)=\mathrm{e}^{-\lambda\times\frac{1}{\lambda}}=\mathrm{e}^{-1}\approx 0.3679$$

      **Only about ~37~% of the nuclei live longer than the mean.** Half of the nuclei disappear within ~8~ days, but a few last for a very long time. These very long lifetimes pull the mean upwards.

3.
   a. Since $\dfrac{24}{8}=3$:

      $$P(T>24)=\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}=0.125$$

   b. We know that ~T>24~, and we want the probability that ~T~ exceeds ~24+8=32~. An exponential distribution is memoryless:

      $$P_{T>24}(T>32)=P(T>8)=\dfrac{1}{2}$$

      **The nucleus has one chance in two of still being intact ~8~ days later, like a brand new nucleus.** A nucleus does not grow old.

   c. **The sentence is wrong.** The probability of being intact after two half-lives is:

      $$P(T>16)=\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$$

      On average, a quarter of the nuclei remain. The second half-life only removes half of what was left.

4.
   a. For each nucleus, "being intact after ~8~ days" is a success, with probability $P(T>8)=\dfrac{1}{2}$. This trial is repeated ~1000000~ times, identically and independently, and ~R~ counts the successes. **So ~R~ follows the binomial distribution with parameters ~1000000~ and $\dfrac{1}{2}$.** Its expected value is half of ~1000000~, so **$E(R)=500000$**. Its standard deviation is:

      $$\sqrt{1000000\times\dfrac{1}{2}\times\dfrac{1}{2}}=\sqrt{250000}=500$$

      Since $\dfrac{500}{500000}=0.001$, **the standard deviation is only ~0.1~% of the expected value.**

   b. For a single nucleus, nothing can be predicted: after ~8~ days, it is either intact or decayed, with one chance in two. For the sample, we know almost everything. Being ~1~% away from the expected value means being ~5000~ nuclei away from it, that is ~10~ standard deviations: this practically never happens. **The randomness of each nucleus gives a near-certainty for the whole sample.**

   c. At time ~t~, each nucleus is intact with probability $\mathrm{e}^{-\lambda t}$. So the number of intact nuclei follows a binomial distribution, with expected value:

      $$N(t)=1000000\,\mathrm{e}^{-\lambda t}$$

      We differentiate:

      $$\begin{align*} N'(t) &= 1000000\times(-\lambda)\,\mathrm{e}^{-\lambda t} \\ &= -\lambda N(t) \end{align*}$$

      **So ~N~ is a solution of the differential equation $y'=-\lambda y$.** This is the physicists' law of radioactive decay: at each moment, the mean number of nuclei decreases at a rate proportional to what is left.

5.
   a. We look for ~t~ such that $\mathrm{e}^{-\lambda t}=\dfrac{1}{1000}$:

      $$\begin{align*} -\lambda t &= -\ln(1000) \\ t &= \dfrac{\ln(1000)}{\lambda} \\ t &= \dfrac{8\ln(1000)}{\ln(2)} \\ t &\approx 79.7 \end{align*}$$

      **The waste must be kept for about ~79.7~ days**, so ~80~ days in practice.

   b. These ~80~ days are ten half-lives. For an element with half-life ~h~, each half-life divides the mean number of nuclei by ~2~. After ten half-lives, it is divided by $2^{10}=1024$:

      $$P(T>10h)=\left(\dfrac{1}{2}\right)^{10}=\dfrac{1}{1024}$$

      **So slightly less than one thousandth of the nuclei remain, whatever the half-life ~h~.** Only the waiting time changes from one element to another.

6.
   a. A nucleus that is intact in the morning has already lived for some time. The exponential distribution is memoryless, so the probability that it lives for more than one more day is $P(T>1)$, as for a new nucleus. **So it decays during the day with probability $P(T\leqslant 1)$.** Hence:

      $$p=1-\mathrm{e}^{-\lambda}=1-\left(\dfrac{1}{2}\right)^{1/8}\approx 0.0830$$

   b. Each day is a trial whose success is "the nucleus decays", with probability ~p~, whatever the past. ~K~ is the position of the first success. **So ~K~ follows the geometric distribution with parameter ~p~.** The event $\{K>8\}$ means that the first ~8~ days are failures:

      $$\begin{align*} P(K>8) &= (1-p)^8 \\ &= \left(\left(\dfrac{1}{2}\right)^{1/8}\right)^8 \\ &= \dfrac{1}{2} \end{align*}$$

      **We find the half-life of ~8~ days again.**

   c. Each day, we draw a random number for each nucleus that is still intact.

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
