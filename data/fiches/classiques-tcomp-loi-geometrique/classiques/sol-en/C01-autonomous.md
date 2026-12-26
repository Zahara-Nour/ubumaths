We split the collection into stages: each new design requires a wait, which follows a geometric distribution.

1. Suppose he already has ~i~ different designs, where ~i~ is an integer between ~0~ and ~5~. Opening a packet is a trial with two outcomes: the design is new (success) or he already has it. There are ~6-i~ designs missing, so the probability of success is $\dfrac{6-i}{6}$. The trial is repeated identically and independently: the position of the first success follows the geometric distribution with parameter $\dfrac{6-i}{6}$. Its expected value is the reciprocal of the parameter, $\dfrac{6}{6-i}$.

   Let ~N~ be the total number of packets. It is the sum of the six waits, so its expected value is the sum of the expected values:

   $$\begin{align*} E(N) &= \dfrac{6}{6}+\dfrac{6}{5}+\dfrac{6}{4}+\dfrac{6}{3}+\dfrac{6}{2}+\dfrac{6}{1} \\ &= 1+1.2+1.5+2+3+6 \\ &= 14.7 \end{align*}$$

   **He must open ~14.7~ packets on average.** The first three designs require $1+1.2+1.5=3.7$, and the last three $2+3+6=11$: **the second half of the collection costs about three times as much as the first.**

2. Let ~Y~ be the number of packets to open, from the moment when only one design is missing, until he finds it. By question 1) with ~i=5~, ~Y~ follows the geometric distribution with parameter $\dfrac{1}{6}$. We know that ~Y>10~, and we want the probability that ~Y~ exceeds ~10+6=16~. A geometric distribution is memoryless:

   $$\begin{align*} P_{Y>10}(Y>16) &= P(Y>6) \\ &= \left(\dfrac{5}{6}\right)^6 \\ &\approx 0.3349 \end{align*}$$

   So he has about one chance in three of still needing more than ~6~ packets. The number of packets still to open follows the same distribution as ~Y~: **he still needs ~6~ on average, as before the ~10~ failures. His sentence is wrong**: the missing design is no more likely than at the start.

3. We use the reasoning of question 1) again with ~660~ stickers. When ~k~ are missing, $\dfrac{660}{k}$ purchases are needed on average to find a new one. So the average number of purchases for the last ~m~ stickers is:

   $$660\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{m}\right)$$

   For ~m=660~, we obtain the whole album.

   ```python
   def purchases(m):
       s = 0
       for k in range(1, m + 1):
           s = s + 1 / k
       return 660 * s

   print(round(purchases(660)))
   print(round(purchases(50)))
   share = purchases(50) / purchases(660)
   print(round(share, 3))
   ```

   The program displays `4666`, `2969`, then `0.636`. **On average, about ~4666~ purchases are needed, including ~2969~ for the last ~50~ stickers, that is about ~63.6~% of the total.** So it is better not to finish alone: swap duplicates with friends, or order the last stickers individually if possible.

4. We keep the list of the designs obtained, and open packets as long as it is not complete.

   ```python
   from random import randint

   def collection():
       found = []
       packets = 0
       while len(found) < 6:
           packets = packets + 1
           v = randint(1, 6)
           if v not in found:
               found.append(v)
       return packets

   total = 0
   for k in range(10000):
       total = total + collection()
   print(total / 10000)
   ```

   The result changes with each run, but it is almost always between ~14.4~ and ~15~. **The simulation agrees with the expected value calculated, ~14.7~.**
