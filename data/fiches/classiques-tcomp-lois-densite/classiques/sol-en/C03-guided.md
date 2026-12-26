When the buses are irregular, the passenger falls in a long interval more often than in a short one: this is the key to the whole exercise.

1.
   a. The expected value of the uniform distribution on $[0\,;10]$ is the midpoint of the interval: $E(A)=\dfrac{0+10}{2}=5$. **The mean waiting time is ~5~ minutes**: with regular buses, the sentence is true.
   b. The probability is the length of $[7\,;10]$ divided by that of $[0\,;10]$:

      $$P(A>7)=\dfrac{10-7}{10}=0.3$$

2.
   a. The long interval takes up ~15~ of the ~20~ minutes of the cycle. ~T~ is uniform, so the probability is $\dfrac{15}{20}=\dfrac{3}{4}$. **Three passengers out of four fall in a long interval**, although only one interval in two is long.
   b. In a given interval, the passenger arrives at a random time: the mean wait is half of the interval. This is ~2.5~ minutes in a short interval and ~7.5~ minutes in a long interval. We weight by the probabilities $\dfrac{1}{4}$ and $\dfrac{3}{4}$:

      $$\begin{align*} \dfrac{1}{4}\times 2.5+\dfrac{3}{4}\times 7.5 &= 0.625+5.625 \\ &= 6.25 \end{align*}$$

      **The mean waiting time is ~6.25~ minutes, not ~5~ minutes.** Yet there is still a bus every ~10~ minutes on average.

3.
   a. A bus comes at times ~0~, ~5~ and ~20~ of the cycle. Waiting for at most ~t~ minutes means arriving at most ~t~ minutes before a bus.

      - If $0\leqslant t\leqslant 5$, ~T~ must be between ~5-t~ and ~5~, or between ~20-t~ and ~20~. This makes two intervals of length ~t~, so $F(t)=\dfrac{2t}{20}$, that is **$F(t)=\dfrac{t}{10}$**.
      - If $5\leqslant t\leqslant 15$, all the passengers who arrive between ~0~ and ~5~ are suitable, and so are those who arrive between ~20-t~ and ~20~. The total length is ~5+t~, so **$F(t)=\dfrac{5+t}{20}$**.

   b. A density is the derivative of the cumulative distribution function. **So $f(t)=\dfrac{1}{10}$ on $[0\,;5]$ and $f(t)=\dfrac{1}{20}$ on $]5\,;15]$.** The value chosen at ~5~ does not change any probability. The area under the graph is that of two rectangles:

      $$5\times\dfrac{1}{10}+10\times\dfrac{1}{20}=\dfrac{1}{2}+\dfrac{1}{2}=1$$

   c. We integrate $t\times f(t)$, splitting the integral at ~5~:

      $$\begin{align*} E(W) &= \displaystyle\int_0^5 \dfrac{t}{10}\,\mathrm{d}t+\displaystyle\int_5^{15} \dfrac{t}{20}\,\mathrm{d}t \\ &= \left[\dfrac{t^2}{20}\right]_0^5+\left[\dfrac{t^2}{40}\right]_5^{15} \\ &= \dfrac{25}{20}+\dfrac{225-25}{40} \\ &= 1.25+5=6.25 \end{align*}$$

      **We find ~6.25~ minutes again.** Moreover:

      $$P(W>10)=1-F(10)=1-\dfrac{15}{20}=\dfrac{1}{4}$$

      **One passenger in four waits for more than ~10~ minutes**, which never happens with regular buses.

4.
   a. The cycle still lasts ~20~ minutes. The passenger falls in the short interval with probability $\dfrac{10-d}{20}$, and then waits $\dfrac{10-d}{2}$ on average. The same goes for the long interval, with ~10+d~. The mean waiting time is:

      $$\begin{align*} &\dfrac{10-d}{20}\times\dfrac{10-d}{2}+\dfrac{10+d}{20}\times\dfrac{10+d}{2} \\ &= \dfrac{(10-d)^2+(10+d)^2}{40} \\ &= \dfrac{200+2d^2}{40} \\ &= 5+\dfrac{d^2}{20} \end{align*}$$

      **The mean waiting time is indeed $5+\dfrac{d^2}{20}$.** For ~d=5~, we find ~6.25~ again.

   b. Since $d^2\geqslant 0$, **the mean waiting time is the smallest for ~d=0~, that is for regular buses**: it is then ~5~ minutes. For ~d=10~, the intervals last ~0~ and ~20~ minutes: the buses come in pairs, and the mean waiting time is $5+\dfrac{100}{20}=10$ minutes. **It has doubled.**

   c. The passenger falls in an interval of ~5~ minutes with probability $\dfrac{1}{4}$, and of ~15~ minutes with probability $\dfrac{3}{4}$. The mean length is:

      $$\dfrac{1}{4}\times 5+\dfrac{3}{4}\times 15=1.25+11.25=12.5$$

      **The interval in which the passenger falls lasts ~12.5~ minutes on average, not ~10~.** A long interval takes up more time, so we fall in it more often. The mean waiting time is half of ~12.5~ in this example, that is ~6.25~ minutes. This is the whole paradox.

5.
   a. Suppose that the last bus came ~s~ minutes ago. The time between two buses follows an exponential distribution, which is memoryless: the probability of waiting for more than ~t~ more minutes does not depend on ~s~. **So the waiting time ~Z~ always follows the same distribution as the time between two buses, the exponential distribution with mean ~10~.** **The mean waiting time is ~10~ minutes: twice that of regular buses.**
   b. The parameter is the reciprocal of the mean: $\dfrac{1}{10}=0.1$. So:

      $$\begin{align*} P(Z>10) &= \mathrm{e}^{-0.1\times 10}=\mathrm{e}^{-1}\approx 0.3679 \\ P(Z>15) &= \mathrm{e}^{-0.1\times 15}=\mathrm{e}^{-1.5}\approx 0.2231 \end{align*}$$

      **More than one passenger in three waits for more than ~10~ minutes, and more than one in five for more than a quarter of an hour.**

6.
   a. The mean size is $\dfrac{10+30}{2}=20$ pupils per class.
   b. Ten pupils answer ~10~ and thirty pupils answer ~30~:

      $$\dfrac{10\times 10+30\times 30}{40}=\dfrac{1000}{40}=25$$

      **The mean of the answers is ~25~, more than the mean size of a class.** The large class has more pupils, so it is mentioned more often, just as the long interval receives more passengers. **Asking the classes and asking the pupils do not give the same mean.**
