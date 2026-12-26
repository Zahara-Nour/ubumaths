In 1693, Samuel Pepys asks Isaac Newton which of these three bets is the safest. The dice are fair and have six faces.

| Bet | Dice rolled | We win if we get |
| --- | --- | --- |
| I | $6$ | at least one six |
| II | $12$ | at least two sixes |
| III | $18$ | at least three sixes |

We might think: "Twice as many dice, twice as many sixes required: the chances are the same." Is this true? Round the probabilities to the nearest ~0.0001~.

1. Bet I. Let ~X~ be the number of sixes obtained with ~6~ dice.
   a. Explain why ~X~ follows a binomial distribution and give its parameters.
   b. Calculate the probability of winning bet I.
2. Bets II and III. Let ~Y~ be the number of sixes obtained with ~12~ dice, and ~Z~ the number of sixes obtained with ~18~ dice.
   a. Give the distributions of ~Y~ and ~Z~.
   b. Show that $P(Y\geqslant 2)=1-\left(\dfrac{5}{6}\right)^{12}-2\left(\dfrac{5}{6}\right)^{11}$, then give an approximate value.
   c. Calculate $P(Z=0)$, $P(Z=1)$ and $P(Z=2)$. Deduce the probability of winning bet III.
   d. Which bet is the safest? What can we say about the argument "the chances are the same"?
3. Exactly the number required. Calculate $P(X=1)$, $P(Y=2)$ and $P(Z=3)$. What do we notice?
4. Making bet II as safe. We now roll ~n~ dice, with $n\geqslant 2$, and we win if we get at least two sixes.
   a. Express the probability of winning in terms of ~n~.
   b. Explain why this probability cannot go down when one die is added.
   c. With a calculator, find the smallest number of dice for which this bet is at least as safe as bet I.
5. What about even more dice? Let ~N~ be an integer, $N\geqslant 1$. We roll ~6N~ dice and we win if we get at least ~N~ sixes.
   a. Complete the function `proba(n, k)`, which returns the probability of getting at least `k` sixes with `n` dice. The instruction `comb(n, j)` gives the binomial coefficient $\binom{n}{j}$.

      ```python
      from math import comb

      def proba(n, k):
          s = 0
          for j in range(k):
              s = s + .........
          return .........
      ```

   b. Use this function to calculate the probability of winning when ~N~ is ~1~, ~2~, ~3~, ~4~, ~5~, ~10~, then ~100~.
   c. What conjecture can we make about this probability as ~N~ increases?
