The big gains are so rare that we almost never see them, but they are so big that they push the expected value up.

1. **For ~n=3~**, we stop at the first head, or after three tosses.

   ```probtree
   Heads:1/2
   Tails:1/2
     Heads:1/2
     Tails:1/2
       Heads:1/2
       Tails:1/2
   ```

   | $x$ | $0$ | $2$ | $4$ | $8$ |
   | --- | --- | --- | --- | --- |
   | $P(X=x)$ | $\dfrac{1}{8}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ |

   $$\begin{align*} E(X) &= 2\times\dfrac{1}{2}+4\times\dfrac{1}{4}+8\times\dfrac{1}{8} \\ &= 3 \end{align*}$$

   The fair price is **~3~ euros**.

   **For any ~n~**, we receive ~2^k~ euros if the first ~k-1~ tosses give tails and toss ~k~ gives heads. These ~k~ tosses are independent, so $P(X=2^k)=\dfrac{1}{2^k}$. Each value ~2^k~ contributes $2^k\times\dfrac{1}{2^k}=1$ to the expected value, and the value ~0~ contributes nothing. There are ~n~ values ~2^k~, so **$E(X)=n$**.

2. We pay ~20~ euros. Since ~2^4=16~ and ~2^5=32~, we receive more when the first head comes up on the fifth toss or later: the first ~4~ tosses give tails, but not all ~20~ tosses.

   $$P(X>20)=\dfrac{1}{2^4}-\dfrac{1}{2^{20}}\approx0.0625$$

   This is surprising: the price is fair, and yet **we lose money nearly ~94~ times out of ~100~** (~X~ is never equal to ~20~). The frequent losses are balanced by a few enormous gains, up to $2^{20}=1048576$ euros.

3. If $X=2^k$, then $X^2=2^k\times2^k$: this value contributes $2^k\times2^k\times\dfrac{1}{2^k}=2^k$ to $E(X^2)$. We recognise the sum of the terms of a geometric sequence with common ratio ~2~:

   $$\begin{align*} E(X^2) &= 2+2^2+\ldots+2^n \\ &= 2\times\dfrac{1-2^n}{1-2} \\ &= 2^{n+1}-2 \end{align*}$$

   So $V(X)=E(X^2)-E(X)^2=2^{n+1}-2-n^2$.

   For ~n=20~:

   $$\begin{align*} V(X) &= 2097152-2-400 \\ &= 2096750 \end{align*}$$

   The standard deviation is $\sqrt{2096750}\approx1448$ euros: **more than ~70~ times the expected value**. The amount received is extremely spread out.

4. The fair price is ~n~: it **exceeds any number** as ~n~ increases, whereas almost nobody would pay ~1000~ euros for this game.

   Let $r=\dfrac{1}{\sqrt{2}}$. If ~X=2^k~, then $\sqrt{X}=(\sqrt{2})^k$. This value contributes to the expected value:

   $$(\sqrt{2})^k\times\dfrac{1}{2^k}=\left(\dfrac{\sqrt{2}}{2}\right)^k=r^k$$

   The value ~0~ contributes nothing. So:

   $$\begin{align*} E(\sqrt{X}) &= r+r^2+\ldots+r^n \\ &= r\times\dfrac{1-r^n}{1-r} \end{align*}$$

   Since ~0<r<1~, we have ~1-r^n<1~ and ~1-r>0~, so:

   $$E(\sqrt{X})<\dfrac{r}{1-r}$$

   We multiply the numerator and the denominator by $\sqrt{2}$, then by $\sqrt{2}+1$:

   $$\begin{align*} \dfrac{r}{1-r} &= \dfrac{1}{\sqrt{2}-1} \\ &= \dfrac{\sqrt{2}+1}{(\sqrt{2}-1)(\sqrt{2}+1)} \\ &= 1+\sqrt{2} \end{align*}$$

   So $\sqrt{c}<1+\sqrt{2}$ and, since both sides are positive, $c<(1+\sqrt{2})^2$. Now $(1+\sqrt{2})^2=3+2\sqrt{2}\approx5.83$. **The amount ~c~ never exceeds ~6~ euros**, whatever the value of ~n~: the expected value of the amount received grows without end, but that of the satisfaction does not.
