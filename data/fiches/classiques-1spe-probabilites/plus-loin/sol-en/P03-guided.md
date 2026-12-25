We do not follow all the games one by one: we only look at what the first one changes. This gives an equation between three neighbouring terms of a sequence, which we solve using arithmetic and geometric sequences.

1.
   a. With €0, the gambler is already ruined and no longer plays: $u_0=0$. With ~N~ euros, he has already reached his goal: $u_N=1$.

   b. If he wins the first game, he has ~k+1~ euros. The following games are independent of the first one: everything happens as if he were starting with ~k+1~ euros, so $P_G(B)=u_{k+1}$. If he loses it, he has ~k-1~ euros, and in the same way $P_{\overline{G}}(B)=u_{k-1}$.

      ```probtree
      G:p
        B:u_{k+1}
        \overline{B}:1-u_{k+1}
      \overline{G}:q
        B:u_{k-1}
        \overline{B}:1-u_{k-1}
      ```

   c. The events ~G~ and $\overline{G}$ form a partition of the sample space. By the law of total probability:

      $$\begin{align*} P(B) &= P(G)\times P_G(B)+P(\overline{G})\times P_{\overline{G}}(B) \\ u_k &= p\,u_{k+1}+q\,u_{k-1} \end{align*}$$

2. We have $u_0=0$ and $u_4=1$. The three equations are:

   $$\begin{align*} u_1 &= \dfrac{1}{2}u_2+\dfrac{1}{2}\times0=\dfrac{1}{2}u_2 \\ u_2 &= \dfrac{1}{2}u_3+\dfrac{1}{2}u_1 \\ u_3 &= \dfrac{1}{2}\times1+\dfrac{1}{2}u_2 \end{align*}$$

   We substitute $u_1$ and $u_3$ into the second equation:

   $$\begin{align*} u_2 &= \dfrac{1}{4}+\dfrac{1}{4}u_2+\dfrac{1}{4}u_2 \\ \dfrac{1}{2}u_2 &= \dfrac{1}{4} \\ u_2 &= \dfrac{1}{2} \end{align*}$$

   So **$u_1=\dfrac{1}{4}$, $u_2=\dfrac{1}{2}$ and $u_3=\dfrac{3}{4}$**.

3.
   a. With $p=q=\dfrac{1}{2}$, we multiply the ruin equation by ~2~:

      $$\begin{align*} 2u_k &= u_{k+1}+u_{k-1} \\ u_k-u_{k-1} &= u_{k+1}-u_k \end{align*}$$

      The difference between two consecutive terms is always the same: $u_0$, $u_1$, …, $u_N$ are consecutive terms of an **arithmetic sequence**.

   b. Let ~a~ be the common difference of this sequence. Since $u_0=0$, we have $u_k=ka$. Now $u_N=1$, so ~Na=1~ and $a=\dfrac{1}{N}$. Hence:

      $$u_k=\dfrac{k}{N}$$

      For ~N=4~, we get $\dfrac{1}{4}$, $\dfrac{1}{2}$ and $\dfrac{3}{4}$ again.

4.
   a. If ~r~ were equal to ~1~, we would have ~q=p~, so ~1-p=p~ and $p=\dfrac{1}{2}$, which is excluded. So $r\neq1$.

      Since ~p+q=1~, we have $u_k=p\,u_k+q\,u_k$. The ruin equation becomes:

      $$\begin{align*} p\,u_k+q\,u_k &= p\,u_{k+1}+q\,u_{k-1} \\ q(u_k-u_{k-1}) &= p(u_{k+1}-u_k) \\ q\,d_{k-1} &= p\,d_k \end{align*}$$

      We divide by ~p~, which is not zero: $d_k=r\,d_{k-1}$. The numbers $d_0$, $d_1$, …, $d_{N-1}$ are consecutive terms of a **geometric sequence** with common ratio ~r~, so $d_k=d_0\,r^k$.

   b. In the sum, each term $u_1$, …, $u_{k-1}$ is added once and subtracted once:

      $$\begin{align*} &d_0+d_1+\ldots+d_{k-1} \\ &=(u_1-u_0)+(u_2-u_1)+\ldots+(u_k-u_{k-1}) \\ &=u_k-u_0=u_k \end{align*}$$

      This sum is also the sum of ~k~ consecutive terms of a geometric sequence with common ratio $r\neq1$:

      $$\begin{align*} u_k &= d_0\left(1+r+\ldots+r^{k-1}\right) \\ &= d_0\times\dfrac{1-r^k}{1-r} \end{align*}$$

   c. Since ~r>0~ and $r\neq1$, we have $r^N\neq1$. For ~k=N~, the previous formula gives:

      $$1=d_0\times\dfrac{1-r^N}{1-r}\text{, so }d_0=\dfrac{1-r}{1-r^N}$$

      We substitute $d_0$ into the expression for $u_k$, and the factor ~1-r~ cancels:

      $$u_k=\dfrac{1-r}{1-r^N}\times\dfrac{1-r^k}{1-r}=\dfrac{1-r^k}{1-r^N}$$

      For ~k=0~, the formula does give $u_0=0$.

5.
   a. We have $q=1-\dfrac{18}{37}=\dfrac{19}{37}$, so $r=\dfrac{19}{37}\times\dfrac{37}{18}=\dfrac{19}{18}$.

   b. We apply the formula with ~N=2k~ and $r=\dfrac{19}{18}$. For example, for ~k=10~:

      $$u_{10}=\dfrac{1-r^{10}}{1-r^{20}}\approx0.368$$

      A fair game would give $\dfrac{k}{2k}=\dfrac{1}{2}$ in all three cases.

      | Start $k$ | Goal $N$ | Roulette | Fair game |
      | --- | --- | --- | --- |
      | $10$ | $20$ | $\approx0.368$ | $0.5$ |
      | $50$ | $100$ | $\approx0.063$ | $0.5$ |
      | $100$ | $200$ | $\approx0.0045$ | $0.5$ |

      At roulette, the probability of doubling one's money collapses as the starting amount increases: more and more games have to be played.

   c. By staking everything in one go, the gambler plays only one game: the probability of doubling is $\dfrac{18}{37}\approx0.486$. This is more than in the three previous cases, but still less than one chance in two.

      Starting with €100 and staking one euro at a time, the gambler is ruined with a probability of about $1-0.0045=0.9955$. In each game, the disadvantage is small ($\dfrac{18}{37}$ against $\dfrac{19}{37}$), but **a small disadvantage, repeated many times, becomes a near-certainty of ruin**. The only way to avoid this risk is not to play.

6. We carry on as long as the amount of money is strictly between ~0~ and ~N~:

   ```python
   from random import random

   def jeu(k, N, p):
       fortune = k
       while fortune > 0 and fortune < N:
           if random() < p:
               fortune = fortune + 1
           else:
               fortune = fortune - 1
       return fortune

   def frequence(k, N, p, n):
       buts = 0
       for i in range(n):
           if jeu(k, N, p) == N:
               buts = buts + 1
       return buts / n
   ```

   The result changes with each run. For example, `frequence(10, 20, 18 / 37, 1000)` returned ~0.372~, a value close to the probability we calculated, about ~0.368~.
