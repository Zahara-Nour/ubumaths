In 1693, Samuel Pepys asks Isaac Newton which of these three bets is the safest. The dice are fair and have six faces.

| Bet | Dice rolled | We win if we get |
| --- | --- | --- |
| I | $6$ | at least one six |
| II | $12$ | at least two sixes |
| III | $18$ | at least three sixes |

We might think: "Twice as many dice, twice as many sixes required: the chances are the same."

1. Calculate the probability of winning each of the three bets, to the nearest ~0.0001~. Which one is the safest?
2. We keep the rule of bet II, "at least two sixes", but we may roll more than ~12~ dice. From how many dice is this bet at least as safe as bet I?
3. Let ~N~ be an integer, $N\geqslant 1$. We roll ~6N~ dice and we win if we get at least ~N~ sixes. Write a Python program that calculates the probability of winning, and use it for several values of ~N~, including ~10~ and ~100~. What conjecture can we make? After `from math import comb`, the instruction `comb(n, j)` gives the binomial coefficient $\binom{n}{j}$.
