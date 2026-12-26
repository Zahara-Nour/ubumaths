Values far from the expected value weigh heavily in the variance, because their deviation is squared. So if the variance is small, these values cannot be very likely.

1. The six numbers have the same probability, $\dfrac{1}{6}$. We use the formula $V(X)=E(X^2)-\mu^2$ (König-Huygens):

   $$\begin{align*} \mu &= \dfrac{1+2+3+4+5+6}{6}=\dfrac{21}{6}=3.5 \\ E(X^2) &= \dfrac{1+4+9+16+25+36}{6}=\dfrac{91}{6} \\ V(X) &= \dfrac{91}{6}-\dfrac{49}{4}=\dfrac{35}{12} \end{align*}$$

   The numbers at a distance of at least ~2~ from ~3.5~ are less than or equal to ~1.5~ or greater than or equal to ~5.5~: they are ~1~ and ~6~. So the exact probability is $\dfrac{2}{6}=\dfrac{1}{3}\approx0.333$.

   The inequality gives $\dfrac{35}{12}\times\dfrac{1}{4}=\dfrac{35}{48}\approx0.729$. **It does hold**, but the exact probability is much smaller.

2. Let ~S~ be the sum of the terms kept, those for which $|x_i-\mu|\geqslant\delta$.

   **Comparing ~S~ and ~V(X)~.** Each term $p_i(x_i-\mu)^2$ is positive or zero. Removing terms that are positive or zero from a sum cannot increase it, so $S\leqslant V(X)$.

   **Comparing each term kept with $p_i\delta^2$.** We have $|x_i-\mu|\geqslant\delta>0$, and the square function is increasing on positive numbers, so $(x_i-\mu)^2\geqslant\delta^2$. Since $p_i$ is positive or zero, $p_i(x_i-\mu)^2\geqslant p_i\delta^2$.

   **Adding these inequalities.** The event $|X-\mu|\geqslant\delta$ occurs exactly when ~X~ takes one of the values kept: so the sum of the $p_i$ kept is its probability. We factor out $\delta^2$:

   $$S\geqslant\delta^2\,P(|X-\mu|\geqslant\delta)$$

   (If no value is kept, both sides are zero.)

   **Conclusion.** We have $\delta^2\,P(|X-\mu|\geqslant\delta)\leqslant S\leqslant V(X)$. We divide by $\delta^2$, which is strictly positive:

   $$P(|X-\mu|\geqslant\delta)\leqslant\dfrac{V(X)}{\delta^2}$$

3. We take $\delta=2\sigma$, which is strictly positive. Since $V(X)=\sigma^2$:

   $$P(|X-\mu|\geqslant2\sigma)\leqslant\dfrac{\sigma^2}{4\sigma^2}=\dfrac{1}{4}$$

   We move to the complement:

   $$P(|X-\mu|<2\sigma)\geqslant1-\dfrac{1}{4}=0.75$$

   **Study of ~Z~.**

   $$\begin{align*} E(Z) &= -\dfrac{1}{8}+0+\dfrac{1}{8}=0 \\ V(Z) &= \dfrac{1}{8}\times(-1)^2+\dfrac{1}{8}\times1^2=\dfrac{1}{4} \end{align*}$$

   For $\delta=1$, the left-hand side is the probability that ~Z~ is equal to ~-1~ or ~1~, that is $\dfrac{1}{4}$. The right-hand side is also $\dfrac{1}{4}$. **The two sides are equal**: we cannot find an upper bound smaller than $\dfrac{V(X)}{\delta^2}$ that holds for all random variables.

4.
   a. The complement of the event ~490<M<510~ is "~M~ is at a distance of at least ~10~ from ~500~". The variance is $V(M)=4^2=16$, and we take $\delta=10$:

      $$P(|M-500|\geqslant10)\leqslant\dfrac{16}{10^2}=0.16$$

      So $P(490<M<510)\geqslant1-0.16=0.84$: **at least ~84~% of the bags** have a mass strictly between ~490~ g and ~510~ g.

   b. **Check for ~n=2~.** The tosses are independent and the coin is fair: ~F~ is equal to ~0~, $\dfrac{1}{2}$ and ~1~ with probabilities $\dfrac{1}{4}$, $\dfrac{1}{2}$ and $\dfrac{1}{4}$.

      $$\begin{align*} E(F) &= \dfrac{1}{2}\times\dfrac{1}{2}+1\times\dfrac{1}{4}=\dfrac{1}{2} \\ V(F) &= \dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2+\dfrac{1}{4}\times\left(\dfrac{1}{2}\right)^2=\dfrac{1}{8} \end{align*}$$

      We do have $\dfrac{1}{8}=\dfrac{1}{4\times2}$.

      **Number of tosses.** With $\delta=0.1$, so $\delta^2=0.01$:

      $$\begin{align*} P\left(\left|F-\dfrac{1}{2}\right|\geqslant0.1\right) &\leqslant \dfrac{1}{4n}\times\dfrac{1}{0.01} \\ &\leqslant \dfrac{25}{n} \end{align*}$$

      We want $\dfrac{25}{n}\leqslant0.05$, that is $n\geqslant500$. **The inequality gives this guarantee from ~500~ tosses onwards.**

      **Comment.** For ~n=100~, the inequality gives ~0.25~, more than ~4~ times the exact probability. It is safe but crude: it is true for all distributions, and the price to pay is an upper bound that is often far too large.
