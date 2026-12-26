We toss a fair coin several times; the tosses are independent. We write the results one after another, with H for heads and T for tails: for example TTHHT. A probability is always written with brackets, such as $P(A=2)$.

We wait for one of the following two **patterns**: heads-tails (a head, then a tail on the next toss) or heads-heads (two heads in a row). Let ~A~ be the number of the toss on which the pattern heads-tails is complete for the first time, and ~B~ the number of the toss on which the pattern heads-heads is complete for the first time. With the series TTHHT, we have ~B=4~ and ~A=5~.

**Calculating a mean by following the first step.** Here is the method on another example. We roll a fair dice until the first 6. Let ~m~ be the mean number of rolls. The first roll leaves two cases.

- With probability $\dfrac{1}{6}$, we get a 6: we have made ~1~ roll.
- With probability $\dfrac{5}{6}$, we do not get a 6. One roll has been made, and everything starts again as at the beginning, because the rolls are independent. Another ~m~ rolls are needed on average, which makes ~1+m~ in total.

We multiply the mean of each case by the probability of that case, then we add:

$$m=\dfrac{1}{6}\times1+\dfrac{5}{6}\times(1+m)$$

We obtain $\dfrac{1}{6}m=1$, so ~m=6~. This is indeed the expected value $\dfrac{1}{p}$ of the geometric distribution with parameter $p=\dfrac{1}{6}$.

**What we accept without proof.** All the means in this exercise exist, this method is valid, and the expected value of a sum is the sum of the expected values.

1. **The race.** Ana bets on heads-tails, Bilal on heads-heads. A single coin is tossed for both players. The first player whose pattern is complete wins.
   a. For each of the series HHHT and THTHH, give ~A~, ~B~ and the name of the winner.
   b. Explain why the race is decided on the toss that follows the first head. Deduce each player's probability of winning.
   c. Without calculating, make a prediction: do the two patterns need, on average, the same number of tosses?
2. **Waiting for heads-tails.** Let ~X~ be the number of the toss that gives the first head, then let ~Y~ be the number of further tosses, after this first head, until the first tail.
   a. What is the distribution of ~X~? What is the distribution of ~Y~? Give their expected values.
   b. Explain why ~A=X+Y~, then calculate $E(A)$.
3. **Waiting for heads-heads.** Let ~b~ be the expected value of ~B~.
   a. We have just obtained the first head and we make one more toss. Describe the two possible cases: in each one, how many further tosses are needed, on average, after this extra toss?
   b. Deduce an equation satisfied by ~b~, then the value of ~b~. Look back at the prediction made in question 1) c).
4. **After the race.** Ana and Bilal run the race of question 1) again. When it is over, the loser goes on tossing the coin alone, until their own pattern is complete. The tosses made during the race can be used.
   a. How many tosses does the race last on average?
   b. How many further tosses must the loser make, on average, if it is Ana? If it is Bilal?
   c. Use this to find $E(A)$ and $E(B)$ again. Explain in words the part played by each pattern in this result.
5. **The distributions.**
   a. Write down all the series of ~4~ tosses for which ~A=4~. Show that, for every integer $n\geqslant2$, $P(A=n)=\dfrac{n-1}{2^n}$.
   b. For every integer $n\geqslant1$, let ~c_n~ be the number of series of ~n~ tosses that do not contain the pattern heads-heads. Calculate ~c_1~ and ~c_2~. By looking at the last toss, show that, for every integer $n\geqslant3$, $c_n=c_{n-1}+c_{n-2}$.
   c. Calculate $P(A>4)$ and $P(B>4)$, then compare.
6. **Penney's game.** In 1969, Walter Penney proposed this game: each player chooses a pattern, the two patterns have the same length, and the first complete pattern wins.
   a. Bilal keeps heads-heads. Ana now chooses tails-heads. Show that Bilal wins only if the first two tosses give heads. What is each player's probability of winning?
   b. Bilal chooses heads-heads-heads and Ana chooses tails-heads-heads. Calculate each player's probability of winning in the same way.
   c. The function `duel` simulates one game. It returns ~1~ if the pattern `s1` is complete first, and ~0~ if it is `s2`. The expression `s.endswith(s1)` is true when the text `s` ends with `s1`.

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

      Write a function `frequency(s1, s2)` that simulates ~10000~ games and returns the relative frequency of wins for the pattern `s1`. Which calls can be used to check questions 6) a) and 6) b)? What results do we expect?
