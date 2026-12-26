Everything is decided after the first head. The two patterns then have the same chance of arriving on the next toss, but a failure does not cost each of them the same.

1.
   a. **Series HHHT.** The pattern heads-heads is complete on toss ~2~ and heads-tails on toss ~4~: ~B=2~ and ~A=4~. **Bilal wins.**

      **Series THTHH.** The pattern heads-tails is complete on toss ~3~ and heads-heads on toss ~5~: ~A=3~ and ~B=5~. **Ana wins.**

   b. Both patterns begin with a head: neither can be complete before the toss that follows the first head. This toss gives tails, and heads-tails is complete, or heads, and heads-heads is complete: the race is over in both cases.

      The first head comes in the end: the probability of having no head in ~n~ tosses is $\left(\dfrac{1}{2}\right)^n$, which tends to ~0~. The next toss is independent of the previous ones and gives heads or tails with probability $\dfrac{1}{2}$. **Each player wins with probability $\dfrac{1}{2}$**: the game is fair.

   c. Any answer supported by a reason is acceptable. As the race is fair, people often think that the two waits are equal on average. The next questions allow us to check.

2.
   a. On each toss, we look at whether we get heads (success, with probability $\dfrac{1}{2}$) or not. The tosses are identical and independent, and ~X~ is the position of the first success: **~X~ follows the geometric distribution with parameter $\dfrac{1}{2}$**.

      After the first head, we start counting again, and success is now “getting tails”, with probability $\dfrac{1}{2}$. The tosses are still identical and independent: **~Y~ also follows the geometric distribution with parameter $\dfrac{1}{2}$**.

      The expected value of a geometric distribution with parameter ~p~ is $\dfrac{1}{p}$, so **$E(X)=2$ and $E(Y)=2$**.

   b. Before the first head, there are only tails: the pattern heads-tails cannot be there. From the first head to the first tail that follows it, there are only heads. So this tail comes just after a head, and the pattern is complete on this toss, for the first time. Its number is ~X+Y~, so ~A=X+Y~. Then:

      $$E(A)=E(X)+E(Y)=2+2=4$$

      **On average, ~4~ tosses are needed to see heads-tails.**

3.
   a. **The extra toss gives heads** (probability $\dfrac{1}{2}$). The pattern heads-heads is complete: ~0~ further tosses are needed.

      **The extra toss gives tails** (probability $\dfrac{1}{2}$). This tail cannot begin the pattern: everything starts again as at the beginning. Another ~b~ tosses are needed on average.

   b. The first head takes ~2~ tosses on average, by question 2) a). We then make ~1~ extra toss, which makes ~3~ tosses on average. We then follow the two cases:

      $$\begin{align*} b &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times b \\ \dfrac{1}{2}b &= 3 \\ b &= 6 \end{align*}$$

      **On average, ~6~ tosses are needed to see heads-heads**, compared with ~4~ for heads-tails. So the two mean waiting times are different, even though the race is fair: a prediction that they are equal is wrong.

4.
   a. The race ends one toss after the first head. It lasts ~X+1~ tosses, so on average ~2+1=3~ tosses.

   b. **If Ana loses**, the race has just ended with heads-heads. The last toss is a head, and Ana only has to wait for a tail: the number of tosses follows the geometric distribution with parameter $\dfrac{1}{2}$. She needs another **~2~ tosses on average**.

      **If Bilal loses**, the race has just ended with heads-tails. The last toss is a tail, which is of no use to him. He starts again from nothing: he needs another **~6~ tosses on average**.

   c. Each player wins with probability $\dfrac{1}{2}$; a winner has no further tosses to make. To the mean length of the race, we add the mean wait that follows:

      $$\begin{align*} E(A) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times2=4 \\ E(B) &= 3+\dfrac{1}{2}\times0+\dfrac{1}{2}\times6=6 \end{align*}$$

      We find the results of questions 2) b) and 3) b) again. **The difference comes from the failures.** When Ana misses her pattern, she has just obtained a head, and this head can still be used. When Bilal misses his, he has just obtained a tail and he loses everything he had built up. Bilal wins as often as Ana, but his failures cost more.

5.
   a. There are three series: **TTHT, THHT and HHHT**.

      In the general case, ~A=n~ means that the series ends with heads-tails and that this pattern does not appear earlier. So, once the first head has been obtained, there are only heads until the last toss, which is a tail. The series is made up of tails (perhaps none), then one or more heads, then one tail. It is determined by the number of tails at the start, which goes from ~0~ to ~n-2~: there are ~n-1~ series.

      There are ~2^n~ series of ~n~ tosses, all equally likely. So:

      $$P(A=n)=\dfrac{n-1}{2^n}$$

   b. For one toss, the series H and T are both suitable: **~c_1=2~**. For two tosses, all the series are suitable except HH: **~c_2=3~**.

      Let ~n~ be an integer, $n\geqslant3$. We count the series of ~n~ tosses without heads-heads according to their last toss.

      **The last toss is a tail.** The first ~n-1~ tosses form any series without heads-heads: there are $c_{n-1}$ of them.

      **The last toss is a head.** The one before it is then a tail. The first ~n-2~ tosses form any series without heads-heads: there are $c_{n-2}$ of them.

      Adding these, we obtain **$c_n=c_{n-1}+c_{n-2}$**. Each term is the sum of the two previous ones, as in the Fibonacci sequence.

   c. By question 5) a), using the complementary event:

      $$\begin{align*} P(A>4) &= 1-\left(\dfrac{1}{4}+\dfrac{2}{8}+\dfrac{3}{16}\right) \\ &= 1-\dfrac{11}{16}=\dfrac{5}{16} \end{align*}$$

      By question 5) b), ~c_3=3+2=5~ and ~c_4=5+3=8~. The event $\{B>4\}$ means that the first ~4~ tosses do not contain heads-heads. There are ~16~ series of ~4~ tosses, all equally likely:

      $$P(B>4)=\dfrac{8}{16}=\dfrac{1}{2}$$

      **After ~4~ tosses, we are still waiting for heads-heads one time in two, but for heads-tails less than one time in three.** This is consistent with the mean waiting times ~4~ and ~6~.

6.
   a. **If the first two tosses give heads**, heads-heads is complete on toss ~2~ and Bilal wins.

      **Otherwise**, the first two tosses are not HH. Let us look at the first heads-heads in the series, if it comes later. The toss just before these two heads is a tail: if it were a head, a heads-heads would be complete one toss earlier. This tail and the first of the two heads form tails-heads: Ana has already won. So Bilal never wins in this case.

      It remains to see that the game ends. We group the tosses in pairs: each pair gives TH with probability $\dfrac{1}{4}$. The probability that ~k~ pairs in a row do not give TH is $\left(\dfrac{3}{4}\right)^k$, which tends to ~0~. So we are almost certain that the game ends, and Ana wins whenever Bilal does not win.

      ```probtree
      H:1/2
        H:1/2
        T:1/2
      T:1/2
        H:1/2
        T:1/2
      ```

      On this tree of the first two tosses, only the path heads, heads makes Bilal win. Its probability is $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$. **Bilal wins with probability $\dfrac{1}{4}$, Ana with probability $\dfrac{3}{4}$.**

   b. If the first three tosses give heads, Bilal wins on toss ~3~. Otherwise, the first heads-heads-heads in the series, if it comes, is preceded by a tail, for the same reason as in question 6) a). This tail and the two heads that follow it form tails-heads-heads, complete one toss before heads-heads-heads: Ana has already won.

      The game is almost certain to end: we group the tosses in threes, and ~k~ groups in a row are all different from THH with probability $\left(\dfrac{7}{8}\right)^k$, which tends to ~0~. So:

      $$\begin{align*} P(\text{Bilal wins}) &= \left(\dfrac{1}{2}\right)^3=\dfrac{1}{8} \\ P(\text{Ana wins}) &= 1-\dfrac{1}{8}=\dfrac{7}{8} \end{align*}$$

      **Ana wins ~7~ times out of ~8~ on average**, even though each pattern has the same probability $\dfrac{1}{8}$ of appearing on three given tosses.

   c. We add up the values ~1~ returned by `duel`, which counts the wins of `s1`, then we divide by the number of games:

      ```python
      def frequency(s1, s2):
          v = 0
          for i in range(10000):
              v = v + duel(s1, s2)
          return v / 10000
      ```

      For question 6) a), we call `frequency("TH", "HH")`: we expect a result close to ~0.75~. For question 6) b), we call `frequency("THH", "HHH")`: we expect a result close to ~0.875~. The result changes each time the program is run, but, with ~10000~ games, it rarely differs from the probability by more than ~0.01~. **A simulation proves nothing, but it confirms both calculations.**
