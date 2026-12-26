The method almost always wins, but very little; and when it loses, it loses everything. The expected value lets us compare the two.

1.
   a. The stake doubles on each spin: the stakes form a geometric sequence with common ratio ~2~ and first term ~10~ (spin ~1~). So the stake on spin ~k~ is **$10\times2^{k-1}$ euros**.
   b. We add the first ~n~ terms of this geometric sequence:

      $$10\times\dfrac{1-2^n}{1-2}=10(2^n-1)$$

   c. Before spin ~k~, the gambler has lost ~k-1~ spins, that is $10(2^{k-1}-1)$ euros. On spin ~k~, he wins $10\times2^{k-1}$ euros. His net gain is:

      $$\begin{align*} &10\times2^{k-1}-10(2^{k-1}-1) \\ &= 10\times2^{k-1}-10\times2^{k-1}+10 \\ &= 10 \end{align*}$$

      He **always gains ~10~ euros**, whether red comes up early or late.

2.
   a. We look for ~n~ such that $10(2^n-1)=1270$, that is ~2^n=128~. Since ~2^7=128~, he can lose **~7~ spins in a row**.
   b. He loses everything if red comes up on none of the ~7~ spins. The spins are independent, so this probability is ~q^7~. In all the other cases, he gains ~10~ euros.

      | $g$ | $-1270$ | $10$ |
      | --- | --- | --- |
      | $P(G=g)$ | $q^7$ | $1-q^7$ |

      With a calculator, **$q^7\approx0.0094$** and **$1-q^7\approx0.9906$**.

   c. We calculate the expected value with the exact value of ~q~:

      $$\begin{align*} E(G) &= -1270q^7+10(1-q^7) \\ &= 10-1280q^7 \\ &\approx -2.05 \end{align*}$$

      The gambler gains ~10~ euros on more than ~99~ evenings out of ~100~, and yet he **loses on average about ~2.05~ euros per evening**: the rare losses of ~1270~ euros outweigh all the small gains.

3.
   a. The net gain is $-10(2^n-1)$ with probability ~q^n~, and ~10~ with probability ~1-q^n~.

      $$\begin{align*} E(G) &= -10(2^n-1)q^n+10(1-q^n) \\ &= -10\times2^nq^n+10q^n+10-10q^n \\ &= 10-10\times2^nq^n \\ &= 10\left(1-(2q)^n\right) \end{align*}$$

   b. $2q=\dfrac{38}{37}>1$. So $(2q)^n>1$ for every ~n>=1~, and **$E(G)$ is always negative**. The geometric sequence with general term $(2q)^n$ is increasing, because its common ratio is greater than ~1~ and its first term is positive. So $E(G)$ **decreases as ~n~ increases**: having more money makes the average loss worse.
   c. With a fair coin, $q=\dfrac{1}{2}$ and ~2q=1~, so **$E(G)=0$**: the game is fair. The method turns neither a fair game into a favourable one, nor an unfavourable game into a fair one.

4. If red comes up, the gambler wins his stake, from which we subtract the previous losses. Otherwise, the stake doubles. After ~7~ lost spins, the net gain is the opposite of the losses.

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

   The function almost always returns ~10~, and sometimes ~-1270~.

5.
   a. On each evening, he does not lose everything with probability ~1-q^7~. The ~100~ evenings are independent, so the required probability is:

      $$(1-q^7)^{100}\approx0.388$$

      So he has **more than ~6~ chances in ~10~ of losing everything at least once**.
   b. If he never loses everything, he gains ~1000~ euros in ~100~ evenings. But a single bad evening costs him ~1270~ euros. The method **exchanges frequent small gains for a rare big loss**, without changing the sign of the expected value: it is anything but infallible.
