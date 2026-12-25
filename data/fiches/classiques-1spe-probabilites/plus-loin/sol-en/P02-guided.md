Values far from the expected value weigh heavily in the variance, because their deviation is squared. So if the variance is small, these values cannot be very likely.

1.
   a. The six numbers have the same probability, $\dfrac{1}{6}$:

      $$\mu=\dfrac{1+2+3+4+5+6}{6}=\dfrac{21}{6}=3.5$$

      With the formula $V(X)=E(X^2)-\mu^2$ (König-Huygens):

      $$\begin{align*} E(X^2) &= \dfrac{1+4+9+16+25+36}{6}=\dfrac{91}{6} \\ V(X) &= \dfrac{91}{6}-\dfrac{49}{4} \\ &= \dfrac{182-147}{12}=\dfrac{35}{12} \end{align*}$$

   b. The numbers we want are less than or equal to ~3.5-2=1.5~, or greater than or equal to ~3.5+2=5.5~: they are **~1~ and ~6~**. So:

      $$P(|X-3.5|\geqslant2)=\dfrac{2}{6}=\dfrac{1}{3}\approx0.333$$

   c. $\dfrac{V(X)}{\delta^2}=\dfrac{35}{12}\times\dfrac{1}{4}=\dfrac{35}{48}\approx0.729$. Since $\dfrac{1}{3}=\dfrac{16}{48}\leqslant\dfrac{35}{48}$, **the inequality does hold**, but the exact probability is much smaller.

2.
   a. We keep the terms for the numbers ~1~ and ~6~, both at a distance of ~2.5~ from ~3.5~:

      $$S=\dfrac{1}{6}\times2.5^2+\dfrac{1}{6}\times2.5^2=\dfrac{12.5}{6}=\dfrac{25}{12}$$

   b. Each term $p_i(x_i-\mu)^2$ is positive or zero, because it is the product of a probability and a square. Removing terms that are positive or zero from a sum cannot increase it, so $S\leqslant V(X)$.

   c. The value $x_i$ is at a distance of at least $\delta$ from $\mu$: $|x_i-\mu|\geqslant\delta$. These two numbers are positive, and the square function is increasing on positive numbers, so $(x_i-\mu)^2\geqslant\delta^2$. We multiply by $p_i$, which is positive or zero: $p_i(x_i-\mu)^2\geqslant p_i\delta^2$.

   d. The event $|X-\mu|\geqslant\delta$ occurs exactly when ~X~ takes one of the values kept. So the sum of the $p_i$ kept is $P(|X-\mu|\geqslant\delta)$.

      We add the inequalities from question 2) c) for all the values kept. On the left, we get ~S~. On the right, we factor out $\delta^2$, leaving the sum of the $p_i$ kept:

      $$S\geqslant\delta^2\,P(|X-\mu|\geqslant\delta)$$

      If no value is kept, both sides are zero and the inequality is still true.

   e. By questions 2) b) and 2) d), $\delta^2\,P(|X-\mu|\geqslant\delta)\leqslant S\leqslant V(X)$. We divide by $\delta^2$, which is strictly positive:

      $$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

      **The Bienaymé-Chebyshev inequality is proved**, without assuming anything about the distribution of ~X~.

3.
   a. $\delta=k\sigma$ is strictly positive and $V(X)=\sigma^2$:

      $$P(|X-\mu|\geqslant k\sigma)\leqslant\dfrac{\sigma^2}{k^2\sigma^2}=\dfrac{1}{k^2}$$

   b. With ~k=2~, the probability of being at a distance of at least $2\sigma$ from the expected value is at most $\dfrac{1}{4}$. The complement is "being at a distance strictly less than $2\sigma$", so:

      $$P(|X-\mu|<2\sigma)\geqslant1-\dfrac{1}{4}=0.75$$

   c. We calculate:

      $$\begin{align*} E(Z) &= -\dfrac{1}{8}+0+\dfrac{1}{8}=0 \\ V(Z) &= \dfrac{1}{8}\times(-1)^2+\dfrac{1}{8}\times1^2=\dfrac{1}{4} \end{align*}$$

      For $\delta=1$, the left-hand side is the probability that ~Z~ is equal to ~-1~ or ~1~, that is $\dfrac{1}{8}+\dfrac{1}{8}=\dfrac{1}{4}$. The right-hand side is $\dfrac{V(Z)}{1^2}=\dfrac{1}{4}$. **The two sides are equal**: we cannot find an upper bound smaller than $\dfrac{V(X)}{\delta^2}$ that holds for all random variables.

4.
   a. The complement of the event ~490<M<510~ is "$M\leqslant490$ or $M\geqslant510$", that is "~M~ is at a distance of at least ~10~ from ~500~". It is written $|M-500|\geqslant10$.

   b. The variance is $V(M)=4^2=16$. We apply the inequality with $\delta=10$:

      $$P(|M-500|\geqslant10)\leqslant\dfrac{16}{10^2}=0.16$$

      We move to the complement:

      $$P(490<M<510)\geqslant1-0.16=0.84$$

      **At least ~84~% of the bags have a mass strictly between ~490~ g and ~510~ g**, whatever the distribution of ~M~.

5.
   a. For ~n=2~, the four outcomes HH, HT, TH and TT each have probability $\dfrac{1}{4}$ (independent tosses, fair coin). The distribution of the frequency ~F~ of heads is:

      | value of $F$ | $0$ | $\dfrac{1}{2}$ | $1$ |
      | --- | --- | --- | --- |
      | probability | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

      $$\begin{align*} E(F) &= \dfrac{1}{2}\times\dfrac{1}{2}+1\times\dfrac{1}{4}=\dfrac{1}{2} \\ V(F) &= \dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2+\dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2=\dfrac{1}{8} \end{align*}$$

      Since $\dfrac{1}{4\times2}=\dfrac{1}{8}$, both formulas do hold.

   b. We apply the inequality to ~F~ with $\delta=0.1$, so $\delta^2=0.01$:

      $$\begin{align*} P\left(\left|F-\dfrac{1}{2}\right|\geqslant0.1\right) &\leqslant \dfrac{1}{4n}\times\dfrac{1}{0.01} \\ &\leqslant \dfrac{25}{n} \end{align*}$$

   c. We want $\dfrac{25}{n}\leqslant0.05$, that is $n\geqslant\dfrac{25}{0.05}=500$. **From ~500~ tosses onwards**, the frequency of heads is strictly between ~0.4~ and ~0.6~ with a probability of at least ~0.95~.

      As ~n~ increases further, $\dfrac{25}{n}$ gets closer and closer to ~0~: it becomes less and less likely that the frequency is far from $\dfrac{1}{2}$.

   d. For ~n=100~, the inequality gives $\dfrac{25}{100}=0.25$, more than ~4~ times the exact probability, about ~0.057~. **The inequality is safe but crude.** Its advantage: it is true for all distributions, and we only need to know the expected value and the variance. Its drawback: the upper bound is often much larger than the exact probability.
