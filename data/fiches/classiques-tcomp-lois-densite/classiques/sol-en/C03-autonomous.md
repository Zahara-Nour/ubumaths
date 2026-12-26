When the buses are irregular, the passenger falls in a long interval more often than in a short one: this is the key to the whole exercise.

1.
   a. The expected value of the uniform distribution on $[0\,;10]$ is the midpoint of the interval. **The mean waiting time is ~5~ minutes**: with regular buses, the sentence is true.
   b. A short interval and a long interval make up a cycle of ~20~ minutes. The passenger arrives during the short interval with probability $\dfrac{5}{20}=\dfrac{1}{4}$, and during the long interval with probability $\dfrac{15}{20}=\dfrac{3}{4}$. In an interval, the passenger arrives at a random time and waits for half of this interval on average, that is ~2.5~ or ~7.5~ minutes:

      $$\begin{align*} \dfrac{1}{4}\times 2.5+\dfrac{3}{4}\times 7.5 &= 0.625+5.625 \\ &= 6.25 \end{align*}$$

      **The mean waiting time is ~6.25~ minutes**: the sentence is false. Yet there is still a bus every ~10~ minutes on average.

2. A bus comes at times ~0~, ~5~ and ~20~ of the cycle. Waiting for at most ~t~ minutes means arriving at most ~t~ minutes before a bus.

   - If $0\leqslant t\leqslant 5$, ~T~ must be between ~5-t~ and ~5~, or between ~20-t~ and ~20~. The total length is ~2t~, so $F(t)=\dfrac{2t}{20}$, that is **$F(t)=\dfrac{t}{10}$**.
   - If $5\leqslant t\leqslant 15$, ~T~ must be between ~0~ and ~5~, or between ~20-t~ and ~20~. The total length is ~5+t~, so **$F(t)=\dfrac{5+t}{20}$**.

   We differentiate: **$f(t)=\dfrac{1}{10}$ on $[0\,;5]$ and $f(t)=\dfrac{1}{20}$ on $]5\,;15]$.** The value chosen at ~5~ does not change any probability. The area under the graph is indeed ~1~:

   $$5\times\dfrac{1}{10}+10\times\dfrac{1}{20}=\dfrac{1}{2}+\dfrac{1}{2}=1$$

   The expected value is the integral of $t\times f(t)$, which we split at ~5~:

   $$\begin{align*} E(W) &= \displaystyle\int_0^5 \dfrac{t}{10}\,\mathrm{d}t+\displaystyle\int_5^{15} \dfrac{t}{20}\,\mathrm{d}t \\ &= \left[\dfrac{t^2}{20}\right]_0^5+\left[\dfrac{t^2}{40}\right]_5^{15} \\ &= \dfrac{25}{20}+\dfrac{225-25}{40} \\ &= 1.25+5=6.25 \end{align*}$$

   **We find ~6.25~ minutes again.** Finally:

   $$P(W>10)=1-F(10)=1-\dfrac{15}{20}=\dfrac{1}{4}$$

   **One passenger in four waits for more than ~10~ minutes**, which never happens with regular buses.

3.
   a. The cycle still lasts ~20~ minutes. We repeat the calculation of question 1) b) with the lengths ~10-d~ and ~10+d~:

      $$\begin{align*} &\dfrac{10-d}{20}\times\dfrac{10-d}{2}+\dfrac{10+d}{20}\times\dfrac{10+d}{2} \\ &= \dfrac{(10-d)^2+(10+d)^2}{40} \\ &= \dfrac{200+2d^2}{40} \\ &= 5+\dfrac{d^2}{20} \end{align*}$$

      **The mean waiting time is $5+\dfrac{d^2}{20}$.** It increases with ~d~ on $[0\,;10]$. **It is the smallest for ~d=0~: ~5~ minutes, with regular buses. It is the largest for ~d=10~: ~10~ minutes.** In that case, the intervals last ~0~ and ~20~ minutes: the buses come in pairs.

   b. The passenger falls in an interval of ~5~ minutes with probability $\dfrac{1}{4}$, and of ~15~ minutes with probability $\dfrac{3}{4}$. The mean length is:

      $$\dfrac{1}{4}\times 5+\dfrac{3}{4}\times 15=1.25+11.25=12.5$$

      **The interval in which the passenger falls lasts ~12.5~ minutes on average, not ~10~.** A long interval takes up more time, so we fall in it more often. The mean waiting time is half of ~12.5~ in this example, not half of ~10~: this is the whole paradox.

   c. The mean size of a class is $\dfrac{10+30}{2}=20$ pupils. But ten pupils answer ~10~ and thirty pupils answer ~30~:

      $$\dfrac{10\times 10+30\times 30}{40}=\dfrac{1000}{40}=25$$

      **The mean of the answers is ~25~, more than the mean size.** The large class is mentioned more often, just as the long interval receives more passengers.

4. An exponential distribution is memoryless. Whatever the time elapsed since the last bus, the waiting time of the passenger, called ~Z~, follows the same distribution as the time between two buses: the exponential distribution with mean ~10~, so with parameter $\dfrac{1}{10}=0.1$. **The mean waiting time is ~10~ minutes: twice that of regular buses.** Moreover:

   $$\begin{align*} P(Z>10) &= \mathrm{e}^{-0.1\times 10}=\mathrm{e}^{-1}\approx 0.3679 \\ P(Z>15) &= \mathrm{e}^{-0.1\times 15}=\mathrm{e}^{-1.5}\approx 0.2231 \end{align*}$$

   **More than one passenger in three waits for more than ~10~ minutes, and more than one in five for more than a quarter of an hour.**
