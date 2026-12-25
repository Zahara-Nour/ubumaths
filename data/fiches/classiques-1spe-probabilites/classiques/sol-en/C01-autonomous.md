"At least one" is calculated from the complement: "none".

1. The gambler has one chance in ~6~ of obtaining a ~6~ on each roll of one die, and one chance in ~36~ of obtaining a double ~6~ on each roll of two dice. He **adds** these probabilities: ~4~ times $\dfrac{1}{6}$, then ~24~ times $\dfrac{1}{36}$.

   For ~6~ rolls of one die, he would find $\dfrac{6}{6}=1$: we would be certain to obtain a ~6~. Yet a die can be rolled ~6~ times without obtaining a ~6~. **The reasoning is wrong.**

2. **Bet 1.** The complement is "no ~6~ in ~4~ rolls". The rolls are independent, so the probability of winning is:

   $$1-\left(\dfrac{5}{6}\right)^4=\dfrac{671}{1296}\approx0.518$$

   **Bet 2.** On each roll of two dice, the probability of not obtaining a double ~6~ is $\dfrac{35}{36}$. The probability of winning is:

   $$1-\left(\dfrac{35}{36}\right)^{24}\approx0.491$$

   **Bet 1 should be chosen**: it is the only one we win with more than one chance in two.

3. Let ~p~ be the probability of winning the bet and ~G~ the net gain, in écus: ~G~ is ~1~ with probability ~p~, and ~-1~ with probability ~1-p~.

   $$\begin{align*} E(G) &= 1\times p-1\times(1-p) \\ &= 2p-1 \end{align*}$$

   For bet 1:

   $$2\times\dfrac{671}{1296}-1=\dfrac{23}{648}\approx0.035$$

   For bet 2, the expected value is about ~-0.017~ écu. Bet 1 is favourable to the gambler, bet 2 is unfavourable to him.

   By linearity, the expected value of the total gain for ~100~ bets 1 is $100\times\dfrac{23}{648}\approx3.5$: the gambler gains on average **about ~3.5~ écus**.

4. The probability of obtaining at least one double ~6~ in ~n~ rolls is $1-\left(\dfrac{35}{36}\right)^n$. We increase ~n~ as long as it does not exceed ~0.5~.

   ```python
   def minimum():
       n = 1
       while 1 - (35/36)**n <= 0.5:
           n = n + 1
       return n
   ```

   The function returns ~25~, and the probability is then about ~0.506~. **At least ~25~ rolls are needed**: with ~24~, just one was missing.
