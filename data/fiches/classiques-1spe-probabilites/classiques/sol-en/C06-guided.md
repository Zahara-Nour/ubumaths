The big gains are so rare that we almost never see them, but they are so big that they push the expected value up.

1.
   a. We stop at the first head, or after three tosses.

      ```probtree
      Heads:1/2
      Tails:1/2
        Heads:1/2
        Tails:1/2
          Heads:1/2
          Tails:1/2
      ```

   b. We multiply the probabilities along each path.

      | $x$ | $0$ | $2$ | $4$ | $8$ |
      | --- | --- | --- | --- | --- |
      | $P(X=x)$ | $\dfrac{1}{8}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ |

      $$\begin{align*} E(X) &= 0\times\dfrac{1}{8}+2\times\dfrac{1}{2}+4\times\dfrac{1}{4}+8\times\dfrac{1}{8} \\ &= 0+1+1+1 \\ &= 3 \end{align*}$$

      The fair price is **~3~ euros**.

2.
   a. We receive ~2^k~ euros if the first ~k-1~ tosses give tails and toss ~k~ gives heads. This path has ~k~ independent tosses, each with probability $\dfrac{1}{2}$:

      $$P(X=2^k)=\left(\dfrac{1}{2}\right)^k=\dfrac{1}{2^k}$$

      We receive nothing if all ~n~ tosses give tails: **$P(X=0)=\dfrac{1}{2^n}$**.

   b. Each value ~2^k~ contributes $2^k\times\dfrac{1}{2^k}=1$ to the expected value, and the value ~0~ contributes nothing. There are ~n~ values ~2^k~, so **$E(X)=n$**.

3.
   a. We pay **~20~ euros**. At best, the first head comes up on the twentieth toss: we receive $2^{20}=1048576$ euros.
   b. ~2^4=16~ and ~2^5=32~, so we receive more than ~20~ euros when the first head comes up on the fifth toss or later. This means that the first ~4~ tosses give tails (probability $\dfrac{1}{2^4}$), but not all ~20~ tosses (probability $\dfrac{1}{2^{20}}$). So:

      $$P(X>20)=\dfrac{1}{2^4}-\dfrac{1}{2^{20}}\approx0.0625$$

      ~X~ is never equal to ~20~, so we lose money with a probability of about ~0.9375~: **nearly ~94~ times out of ~100~**.

   c. We use $V(X)=E(X^2)-E(X)^2$. If $X=2^k$, then $X^2=2^k\times2^k$. So each value contributes $2^k\times2^k\times\dfrac{1}{2^k}=2^k$ to $E(X^2)$. We recognise the sum of the terms of a geometric sequence with common ratio ~2~:

      $$\begin{align*} E(X^2) &= 2+2^2+\ldots+2^n \\ &= 2\times\dfrac{1-2^n}{1-2} \\ &= 2^{n+1}-2 \end{align*}$$

      Since $E(X)=n$, we obtain **$V(X)=2^{n+1}-2-n^2$**.

      For ~n=20~:

      $$\begin{align*} V(X) &= 2097152-2-400 \\ &= 2096750 \end{align*}$$

      The standard deviation is $\sqrt{2096750}\approx1448$ euros. It is **more than ~70~ times greater than the expected value**: the amount received is extremely spread out, and the price of ~20~ euros is nothing like what we usually receive.

4. If toss ~k~ gives heads, we receive ~2^k~ euros and the game stops. If the loop finishes, no head has come up.

   ```python
   from random import random

   def game(n):
       for k in range(1, n + 1):
           if random() < 0.5:
               return 2**k
       return 0
   ```

5.
   a. The fair price is ~n~: it **exceeds any number** as ~n~ increases. With ~n=1000~, we would have to pay ~1000~ euros for a game that, one time in two, gives ~2~ euros. Almost nobody would agree: this is the paradox.
   b. If ~X=2^k~, then $\sqrt{X}=(\sqrt{2})^k$. Since $\dfrac{\sqrt{2}}{2}=\dfrac{1}{\sqrt{2}}=r$, this value contributes to the expected value:

      $$(\sqrt{2})^k\times\dfrac{1}{2^k}=\left(\dfrac{\sqrt{2}}{2}\right)^k=r^k$$

      The value ~0~ contributes nothing, so $E(\sqrt{X})=r+r^2+\ldots+r^n$. This is the sum of the terms of a geometric sequence with common ratio ~r~:

      $$E(\sqrt{X})=r\times\dfrac{1-r^n}{1-r}$$

      Now ~0<r<1~, so ~1-r^n<1~ and ~1-r>0~. We deduce **$E(\sqrt{X})<\dfrac{r}{1-r}$**.

   c. We multiply the numerator and the denominator by $\sqrt{2}$, then by $\sqrt{2}+1$:

      $$\begin{align*} \dfrac{r}{1-r} &= \dfrac{1}{\sqrt{2}-1} \\ &= \dfrac{\sqrt{2}+1}{(\sqrt{2}-1)(\sqrt{2}+1)} \\ &= 1+\sqrt{2} \end{align*}$$

      So $\sqrt{c}<1+\sqrt{2}$. Both sides are positive, so:

      $$c<(1+\sqrt{2})^2=3+2\sqrt{2}$$

      Now $3+2\sqrt{2}\approx5.83$. Whatever the value of ~n~, the game is worth **no more than ~5.83~ euros** to this player, so ~c~ never exceeds ~6~ euros. The expected value of the amount received grows without end, but that of the satisfaction does not.
