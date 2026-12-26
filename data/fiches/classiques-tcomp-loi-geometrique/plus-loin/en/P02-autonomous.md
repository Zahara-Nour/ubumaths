We toss a fair coin several times; the tosses are independent. We write the results one after another, with H for heads and T for tails: for example TTHHT. A probability is always written with brackets, such as $P(A=2)$.

We wait for one of the following two **patterns**: heads-tails (a head, then a tail on the next toss) or heads-heads (two heads in a row). Let ~A~ be the number of the toss on which the pattern heads-tails is complete for the first time, and ~B~ the number of the toss on which the pattern heads-heads is complete for the first time. With the series TTHHT, we have ~B=4~ and ~A=5~.

**Calculating a mean by following the first step.** Here is the method on another example. We roll a fair dice until the first 6. Let ~m~ be the mean number of rolls. The first roll leaves two cases.

- With probability $\dfrac{1}{6}$, we get a 6: we have made ~1~ roll.
- With probability $\dfrac{5}{6}$, we do not get a 6. One roll has been made, and everything starts again as at the beginning, because the rolls are independent. Another ~m~ rolls are needed on average, which makes ~1+m~ in total.

We multiply the mean of each case by the probability of that case, then we add:

$$m=\dfrac{1}{6}\times1+\dfrac{5}{6}\times(1+m)$$

We obtain $\dfrac{1}{6}m=1$, so ~m=6~. This is indeed the expected value $\dfrac{1}{p}$ of the geometric distribution with parameter $p=\dfrac{1}{6}$.

**What we accept without proof.** All the means in this exercise exist, this method is valid, and the expected value of a sum is the sum of the expected values.

1. **The race.** Ana bets on heads-tails, Bilal on heads-heads. A single coin is tossed for both players. The first player whose pattern is complete wins. Calculate each player's probability of winning. Then make a prediction, without calculating: do the two patterns need, on average, the same number of tosses?
2. **The mean waiting times.** Calculate $E(A)$ and $E(B)$. A possible method: first wait for the first head. Compare with the prediction, then explain the result in words: for each pattern, what happens when the toss that follows the first head does not complete it?
3. **The distributions.**
   a. Show that, for every integer $n\geqslant2$, $P(A=n)=\dfrac{n-1}{2^n}$.
   b. For every integer $n\geqslant1$, let ~c_n~ be the number of series of ~n~ tosses that do not contain the pattern heads-heads. Find a relation between ~c_n~, $c_{n-1}$ and $c_{n-2}$ for $n\geqslant3$, by looking at the last toss. Then compare $P(A>4)$ and $P(B>4)$.
4. **Penney's game.** In 1969, Walter Penney proposed this game: each player chooses a pattern, the two patterns have the same length, and the first complete pattern wins.
   a. Bilal keeps heads-heads. Ana now chooses tails-heads. Calculate each player's probability of winning. Same question if Bilal chooses heads-heads-heads and Ana tails-heads-heads.
   b. The function `duel` simulates one game. It returns ~1~ if the pattern `s1` is complete first, and ~0~ if it is `s2`. The expression `s.endswith(s1)` is true when the text `s` ends with `s1`.

      ```python
      from random import choice

      def duel(s1, s2):
          s = ""
          while True:
              s = s + choice("HT")
              if s.endswith(s1):
                  return 1
              if s.endswith(s2):
                  return 0
      ```

      Write a program that uses ~10000~ games to check each of the results of question 4) a).
