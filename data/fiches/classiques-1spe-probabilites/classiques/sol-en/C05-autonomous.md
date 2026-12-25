The method almost always wins, but very little; and when it loses, it loses everything. The expected value lets us compare the two.

1. The stakes form a geometric sequence with common ratio ~2~ and first term ~10~: the stake on spin ~k~ is $10\times2^{k-1}$ euros. After ~n~ lost spins, the gambler has lost in total:

   $$10\times\dfrac{1-2^n}{1-2}=10(2^n-1)$$

   If red comes up for the first time on spin ~k~, he has lost ~k-1~ spins, then he wins $10\times2^{k-1}$ euros. His net gain is:

   $$10\times2^{k-1}-10(2^{k-1}-1)=10$$

   So he **always gains ~10~ euros**, whatever the value of ~k~.

2. We solve $10(2^n-1)=1270$, that is ~2^n=128=2^7~: he can lose **~7~ spins in a row**.

   On each spin, red does not come up with probability $q=\dfrac{19}{37}$. The spins are independent, so the gambler loses everything with probability ~q^7~.

   | $g$ | $-1270$ | $10$ |
   | --- | --- | --- |
   | $P(G=g)$ | $q^7\approx0.0094$ | $1-q^7\approx0.9906$ |

   $$\begin{align*} E(G) &= -1270q^7+10(1-q^7) \\ &= 10-1280q^7 \\ &\approx -2.05 \end{align*}$$

   He **loses on average about ~2.05~ euros per evening**.

3. The net gain is $-10(2^n-1)$ with probability ~q^n~, and ~10~ with probability ~1-q^n~.

   $$\begin{align*} E(G) &= -10(2^n-1)q^n+10(1-q^n) \\ &= 10-10\times2^nq^n \\ &= 10\left(1-(2q)^n\right) \\ &= 10\left(1-\left(\dfrac{38}{37}\right)^n\right) \end{align*}$$

   Since $\dfrac{38}{37}>1$, the sequence with general term $\left(\dfrac{38}{37}\right)^n$ is increasing and is greater than ~1~ for ~n>=1~. So the expected value is always negative, and it decreases as ~n~ increases: **coming with more money makes the average loss worse**.

   With a fair coin, $q=\dfrac{1}{2}$, so ~2q=1~ and **$E(G)=0$**: the game would be fair, but still not favourable.

4. We keep track of the stake and of the total losses.

   ```python
   from random import random

   def evening():
       stake = 10
       losses = 0
       for k in range(7):
           if random() < 18/37:
               return stake - losses
           losses = losses + stake
           stake = 2 * stake
       return -losses
   ```

   On each evening, he does not lose everything with probability ~1-q^7~. The evenings are independent, so the probability that he never loses everything in ~100~ evenings is:

   $$(1-q^7)^{100}\approx0.388$$

   He has more than ~6~ chances in ~10~ of losing everything at least once. The method **exchanges frequent small gains for a rare big loss**, without changing the sign of the expected value: it is anything but infallible.
