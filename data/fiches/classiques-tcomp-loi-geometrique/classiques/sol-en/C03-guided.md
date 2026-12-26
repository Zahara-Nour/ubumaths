We wait for the first flood year: this is the wait for a first success. For "at least one flood", we use the complementary event, "no flood".

1.
   a. Each year is a trial with two outcomes: it is a flood year (success, with probability ~0.01~) or not. In the model, this trial is repeated identically and independently, and ~X~ is the position of the first success. **So ~X~ follows the geometric distribution with parameter ~0.01~**, written $\mathcal{G}(0.01)$.
   b. The expected value is the reciprocal of the parameter:

      $$E(X)=\dfrac{1}{0.01}=100$$

      **On average, the first flood year comes after ~100~ years: the return period is ~100~ years.** It is an average, not a timetable.

2.
   a. The event $\{X>n\}$ means that none of the first ~n~ years is a flood year, so $P(X>n)=0.99^n$. So the probability of at least one flood year in ~n~ years is $P(X\leqslant n)=1-0.99^n$:

      $$\begin{align*} P(X\leqslant 10) &= 1-0.99^{10}\approx 0.0956 \\ P(X\leqslant 30) &= 1-0.99^{30}\approx 0.2603 \\ P(X\leqslant 100) &= 1-0.99^{100}\approx 0.6340 \end{align*}$$

      **During a ~30~-year mortgage, there is already more than one chance in four of seeing a hundred-year flood.**

   b. We repeat the trial of question 1) a) ~100~ times, identically and independently, and ~S~ counts the successes. **So ~S~ follows the binomial distribution $\mathcal{B}(100\,;0.01)$.** Hence:

      $$\begin{align*} P(S=0) &= 0.99^{100}\approx 0.3660 \\ P(S=1) &= 100\times 0.01\times 0.99^{99} \\ &= 0.99^{99}\approx 0.3697 \end{align*}$$

      We use the complementary event:

      $$\begin{align*} P(S\geqslant 2) &= 1-P(S=0)-P(S=1) \\ &\approx 0.2642 \end{align*}$$

   c. **The claim is false.** A century has about ~37~ chances in ~100~ of having exactly one flood year, almost as many of having none, and more than one chance in four of having at least two. "Hundred-year" describes a probability of ~0.01~ each year, not an appointment every hundred years.

3. We look for the integers ~n~ such that $1-0.99^n>0.9$, that is $0.99^n<0.1$. The natural logarithm function is strictly increasing, so:

   $$\begin{align*} \ln\left(0.99^n\right) &< \ln(0.1) \\ n\ln(0.99) &< \ln(0.1) \\ n &> \dfrac{\ln(0.1)}{\ln(0.99)} \end{align*}$$

   The inequality is reversed because $\ln(0.99)<0$. Now $\dfrac{\ln(0.1)}{\ln(0.99)}\approx 229.1$. **The probability is greater than ~0.9~ from ~230~ years onwards.** We check: $0.99^{229}\approx 0.1001$ and $0.99^{230}\approx 0.0991$.

4.
   a. Here we count the years from the start of the observations: ~X~ is still the number of the first flood year, and we know that ~X>110~. We want the probability that ~X~ is at most ~120~. A geometric distribution is memoryless:

      $$\begin{align*} P_{X>110}(X\leqslant 120) &= 1-P_{X>110}(X>120) \\ &= 1-P(X>10) \\ &= 1-0.99^{10} \\ &\approx 0.0956 \end{align*}$$

      **The probability is about ~0.0956~, as in question 2) a).**

   b. The years are independent: last year's flood does not change the probability for the following years. **The probability is again $1-0.99^{10}\approx 0.0956$.**
   c. **Both are wrong: in this model, the past changes nothing.** After ~110~ years without a flood, the risk for the next year is still ~0.01~: the flood is not "overdue". After a flood, it is also ~0.01~: nobody is "safe for a hundred years".

5.
   a. Each year, the water does not go over the dyke with probability $1-\dfrac{1}{T}$. The years are independent, so the risk in ~50~ years is:

      $$1-\left(1-\dfrac{1}{T}\right)^{50}$$

      For ~T=100~, it is $1-0.99^{50}\approx 0.3950$. For ~T=1000~, it is $1-0.999^{50}\approx 0.0488$. **A dyke designed for the hundred-year flood has nearly ~40~ chances in ~100~ of being overtopped in ~50~ years.**

   b. Let $p=\dfrac{1}{T}$. We want $1-(1-p)^{50}\leqslant 0.05$, that is $(1-p)^{50}\geqslant 0.95$. We take the logarithm, then the exponential, which are strictly increasing:

      $$\begin{align*} 50\ln(1-p) &\geqslant \ln(0.95) \\ \ln(1-p) &\geqslant \dfrac{\ln(0.95)}{50} \\ 1-p &\geqslant \exp\left(\dfrac{\ln(0.95)}{50}\right) \\ p &\leqslant 1-\exp\left(\dfrac{\ln(0.95)}{50}\right) \end{align*}$$

      The right-hand side is about ~0.001025~. Since $T=\dfrac{1}{p}$, ~T~ must be at least the reciprocal of this number, that is about ~975.3~ (calculated without intermediate rounding).

      **The smallest possible return period is ~976~ years: the dyke must be designed for an almost thousand-year flood.** This is consistent with question 5) a): for ~T=1000~, the risk is just below ~5~%.

6.
   a. The new return period is $\dfrac{1}{0.02}=50$ years. The risk in ~30~ years becomes $1-0.98^{30}\approx 0.4545$, instead of ~0.2603~. **The "hundred-year" flood would come back every ~50~ years on average, and the risk during a ~30~-year mortgage would be close to one chance in two.**
   b. The model assumes that the probability is the same every year. Yet it may change with the climate, or with works carried out on the river. It also assumes that the years are independent. Yet several very wet years may follow one another, and ground already full of water makes a new flood more likely. **These two assumptions make the calculation possible, but they must be checked against data.**
