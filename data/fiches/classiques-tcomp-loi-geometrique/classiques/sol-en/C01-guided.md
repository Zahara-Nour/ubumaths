We split the collection into stages: each new design requires a wait, which follows a geometric distribution.

1.
   a. Opening a packet is a trial with two outcomes: the design is new (success) or he already has it. There are ~2~ designs missing out of ~6~, so the probability of success is $\dfrac{2}{6}=\dfrac{1}{3}$. This trial is repeated identically and independently, and ~X~ is the position of the first success. **So ~X~ follows the geometric distribution with parameter $\dfrac{1}{3}$**, written $\mathcal{G}\left(\dfrac{1}{3}\right)$.
   b. The event $\{X=2\}$ means: a failure, then a success.

      $$P(X=2)=\dfrac{2}{3}\times\dfrac{1}{3}=\dfrac{2}{9}\approx 0.2222$$

      The event $\{X>5\}$ means: the first ~5~ packets are failures.

      $$P(X>5)=\left(\dfrac{2}{3}\right)^5=\dfrac{32}{243}\approx 0.1317$$

   c. The expected value of a geometric distribution is the reciprocal of its parameter, so $E(X)=3$. **When he already has ~4~ designs, he must open ~3~ packets on average to get a new one.**

2.
   a. He is missing ~6-i~ designs: each packet is a success with probability $\dfrac{6-i}{6}$. As in question 1) a), the wait follows a geometric distribution, with parameter $\dfrac{6-i}{6}$. **The average number of packets is the reciprocal: $\dfrac{6}{6-i}$.** For ~i=0~, it is ~1~: the first packet always gives a new design.
   b. ~N~ is the sum of the six waits, for ~i~ from ~0~ to ~5~. The expected value of this sum is the sum of the expected values:

      $$\begin{align*} E(N) &= \dfrac{6}{6}+\dfrac{6}{5}+\dfrac{6}{4}+\dfrac{6}{3}+\dfrac{6}{2}+\dfrac{6}{1} \\ &= 1+1.2+1.5+2+3+6 \\ &= 14.7 \end{align*}$$

      **He must open ~14.7~ packets on average to have all ~6~ designs.**

   c. The first three designs require $1+1.2+1.5=3.7$ packets on average, and the last three $2+3+6=11$ packets. **The second half of the collection costs about three times as much as the first**, and the last design alone requires ~6~ packets on average.

3.
   a. By question 2) a) with ~i=5~, ~Y~ follows the geometric distribution with parameter $\dfrac{1}{6}$. We know that ~Y>10~, and we want the probability that ~Y~ exceeds ~10+6=16~. A geometric distribution is memoryless:

      $$\begin{align*} P_{Y>10}(Y>16) &= P(Y>6) \\ &= \left(\dfrac{5}{6}\right)^6 \\ &\approx 0.3349 \end{align*}$$

      **He will still need more than ~6~ packets with a probability of about ~0.3349~**, that is about one chance in three.

   b. The ~10~ past failures change nothing: the number of packets still to open follows the same geometric distribution with parameter $\dfrac{1}{6}$. **He must still open ~6~ on average, exactly as before his ~10~ failures.** His sentence is wrong: the missing design is not "overdue", it is no more likely than at the start.

4.
   a. When we already have ~i~ different stickers, ~n-i~ are missing: each purchase is a success with probability $\dfrac{n-i}{n}$, and $\dfrac{n}{n-i}$ purchases are needed on average. We add up, for ~i~ from ~0~ to ~n-1~:

      $$\dfrac{n}{n}+\dfrac{n}{n-1}+\ldots+\dfrac{n}{2}+\dfrac{n}{1}$$

      **So the average number of purchases is:**

      $$n\left(1+\dfrac{1}{2}+\dfrac{1}{3}+\ldots+\dfrac{1}{n}\right)$$

   b. We calculate the sum of the reciprocals, then multiply it by ~n~.

      ```python
      def mean(n):
          s = 0
          for k in range(1, n + 1):
              s = s + 1 / k
          return n * s

      for n in [6, 50, 100, 660]:
          print(n, round(mean(n), 1))
      ```

      For ~n=6~, we find ~14.7~ again. **On average, about ~225~ purchases are needed for ~n=50~, ~518.7~ for ~n=100~ and ~4666~ for ~n=660~.**

   c. When ~50~ stickers are missing, then ~49~, and so on down to the last one, the average number needed is:

      $$\dfrac{660}{50}+\dfrac{660}{49}+\ldots+\dfrac{660}{1}$$

      We take ~660~ out as a factor:

      $$660\left(1+\dfrac{1}{2}+\ldots+\dfrac{1}{50}\right)\approx 2969$$

      We obtain this number with `660 / 50 * mean(50)`. It represents $\dfrac{2969}{4666}\approx 63.6$% of the total.

      For the second half, the same calculation with ~330~ stickers missing gives `660 / 330 * mean(330)`, that is about ~4209~ purchases. This leaves about $4666-4209=457$ purchases for the first half.

      **The first half of the album requires about ~457~ purchases, the last ~50~ stickers about ~2969~.** So it is better not to finish alone: swap duplicates with friends, or order the last stickers individually if possible.

5.
   a. We keep the list of the designs obtained, and open packets as long as it is not complete.

      ```python
      from random import randint

      def collection(n):
          found = []
          packets = 0
          while len(found) < n:
              packets = packets + 1
              v = randint(1, n)
              if v not in found:
                  found.append(v)
          return packets
      ```

   b. We add up the results of ~10000~ collections, then divide.

      ```python
      total = 0
      for k in range(10000):
          total = total + collection(6)
      print(total / 10000)
      ```

      The result changes with each run, but it is almost always between ~14.4~ and ~15~. **The simulation agrees with the expected value calculated, ~14.7~.**
