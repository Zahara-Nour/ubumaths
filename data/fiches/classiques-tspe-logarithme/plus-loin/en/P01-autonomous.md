We add up the reciprocals of the positive integers: ~1~, then $\dfrac{1}{2}$, then $\dfrac{1}{3}$, and so on. The numbers we add get smaller and smaller: does the sum eventually settle down? By comparing it with the logarithm, we will answer this question and meet a number studied by Leonhard Euler in the 18th century.

**Definition.** For every integer $n\geqslant1$, let ~H(n)~ be the sum of the reciprocals of the integers from ~1~ to ~n~:

$$H(n)=1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}$$

For example, $H(1)=1$, $H(2)=1+\dfrac{1}{2}=\dfrac{3}{2}$ and $H(3)=\dfrac{3}{2}+\dfrac{1}{3}=\dfrac{11}{6}$. To go from ~H(n)~ to ~H(n+1)~, we add $\dfrac{1}{n+1}$. These sums form the **harmonic series**.

**Reminders.** A decreasing sequence that is bounded below converges, and all its terms are greater than or equal to its limit. An increasing sequence that is bounded above converges, and all its terms are less than or equal to its limit.

1. **A double inequality.** Prove that $\ln(1+x)\leqslant x$ for every ~x>-1~. By choosing $x=\dfrac{1}{n}$, then $x=-\dfrac{1}{n+1}$, prove that, for every integer $n\geqslant1$:

   $$\dfrac{1}{n+1}\leqslant\ln(n+1)-\ln(n)\leqslant\dfrac{1}{n}$$

2. **Euler's constant.** For every integer $n\geqslant1$, let:

   $$\begin{align*} u_n &= H(n)-\ln(n) \\ v_n &= H(n)-\ln(n+1) \end{align*}$$

   Prove that the sequence ~(u_n)~ is decreasing, that the sequence ~(v_n)~ is increasing, and that they converge to the same limit. This limit is written $\gamma$ ("gamma"): it is Euler's constant. Using a Python program, give an approximate value of $\gamma$ to within $10^{-3}$, justifying the accuracy.
3. **Going past ~100~.** Prove that, for every integer $n\geqslant1$:

   $$\ln(n+1)\leqslant H(n)\leqslant1+\ln(n)$$

   Does the sum ~H(n)~ eventually settle down? Does it reach ~100~? If so, can a computer that performs one billion additions per second get that far? The Universe is about $4.4\times10^{17}$ seconds old.
