We wait for the first flood year: this is the wait for a first success. For "at least one flood", we use the complementary event, "no flood".

1. Each year is a trial with two outcomes: it is a flood year (success, with probability ~0.01~) or not. In the model, this trial is repeated identically and independently, and ~X~ is the position of the first success. **So ~X~ follows the geometric distribution with parameter ~0.01~, and $E(X)=\dfrac{1}{0.01}=100$**: the return period is ~100~ years.

   Let ~S~ be the number of flood years in ~100~ years. ~S~ counts the successes in ~100~ identical and independent trials, so ~S~ follows the binomial distribution $\mathcal{B}(100\,;0.01)$:

   $$\begin{align*} P(S=0) &= 0.99^{100}\approx 0.3660 \\ P(S=1) &= 100\times 0.01\times 0.99^{99} \\ &= 0.99^{99}\approx 0.3697 \\ P(S\geqslant 2) &= 1-P(S=0)-P(S=1) \\ &\approx 0.2642 \end{align*}$$

   **The sentence is false.** A century has more than one chance in three of seeing no hundred-year flood, and more than one chance in four of having at least two. The ~100~ years are an average wait, not a timetable.

2. **The threshold of ~0.9~.** The event $\{X>n\}$ means that none of the first ~n~ years is a flood year, so $P(X>n)=0.99^n$. We look for the integers ~n~ such that $1-0.99^n>0.9$, that is $0.99^n<0.1$. The natural logarithm is strictly increasing, so:

   $$\begin{align*} n\ln(0.99) &< \ln(0.1) \\ n &> \dfrac{\ln(0.1)}{\ln(0.99)} \end{align*}$$

   The inequality is reversed because $\ln(0.99)<0$. This quotient is about ~229.1~. **The probability is greater than ~0.9~ from ~230~ years onwards.**

   **The town without a flood for ~110~ years.** We count the years from the start of this period: we know that ~X>110~. A geometric distribution is memoryless:

   $$\begin{align*} P_{X>110}(X\leqslant 120) &= 1-P_{X>110}(X>120) \\ &= 1-P(X>10) \\ &= 1-0.99^{10} \\ &\approx 0.0956 \end{align*}$$

   If the last flood was only last year, the answer would be the same, because the years are independent. **In both cases, the probability is about ~0.0956~**: the flood is never "overdue", and we are never "safe for a hundred years".

3. Let $p=\dfrac{1}{T}$. The probability that the water never goes over the dyke in ~50~ years is $(1-p)^{50}$. We want $1-(1-p)^{50}\leqslant 0.05$, that is $(1-p)^{50}\geqslant 0.95$. We take the logarithm, then the exponential, which are strictly increasing:

   $$\begin{align*} 50\ln(1-p) &\geqslant \ln(0.95) \\ 1-p &\geqslant \exp\left(\dfrac{\ln(0.95)}{50}\right) \\ p &\leqslant 1-\exp\left(\dfrac{\ln(0.95)}{50}\right) \end{align*}$$

   The right-hand side is about ~0.001025~. So ~T~ must be at least the reciprocal of this number, that is about ~975.3~ (calculated without intermediate rounding). **The smallest possible return period is ~976~ years: the dyke must be designed for an almost thousand-year flood.**

   Two assumptions open to question: the probability is the same every year, whereas it may change with the climate or with works carried out on the river; the years are independent, whereas several very wet years may follow one another.

4. Each year, this flood does not happen with probability $1-\dfrac{1}{T}$. **So the required probability is:**

   $$1-\left(1-\dfrac{1}{T}\right)^T$$

   | $T$ | $10$ | $50$ | $100$ | $1000$ |
   | --- | --- | --- | --- | --- |
   | probability | $0.6513$ | $0.6358$ | $0.6340$ | $0.6323$ |

   These values decrease very little. **We can conjecture that this probability always stays above ~0.63~, whatever the return period.** So during a time equal to its return period, a flood has a little less than two chances in three of happening. This is a conjecture: four calculations do not prove the general case.
