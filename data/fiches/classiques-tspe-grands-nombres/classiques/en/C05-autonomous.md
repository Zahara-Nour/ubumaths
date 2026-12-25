In roulette, the ball stops at random on one of the ~37~ pockets: ~18~ red, ~18~ black and one green, the zero. The spins are independent. Let $p=\dfrac{18}{37}\approx 0.4865$ be the probability that red comes up.

Red has just come up ten times in a row.

1. A player then bets on black: "Eleven reds in a row is almost impossible!" Calculate the probability of getting ten reds in a row, then compare that of getting ten reds followed by a black with that of getting eleven reds. What should we answer to the player?
2. He insists: "By the law of large numbers, black must catch up." After the ten reds, there are ~n~ more spins. Let $T_n$ be the frequency of red since the beginning, including the first ten spins. Express $E(T_n)$ in terms of ~n~ and find its limit as ~n~ tends to $+\infty$. On average, does red's lead over black, which is ~10~, decrease?
3. We forget the ten reds and spin ~n~ times. Let $S_n$ be the number of reds and $F_n$ their frequency. A program gave the following probabilities:

   | $n$ | $S_n$ differs from $np$ by at most $10$ | $F_n$ differs from $p$ by at least $0.01$ |
   | --- | --- | --- |
   | $100$ | $0.955$ | $0.842$ |
   | $1\,000$ | $0.473$ | $0.527$ |
   | $10\,000$ | $0.159$ | $0.045$ |

   a. Explain how the two columns change, using the standard deviations of $S_n$ and $F_n$. What does the law of large numbers really say?
   b. From which value of ~n~ onwards does the Bienaymé-Chebyshev inequality guarantee that $P(|F_n-p|\geqslant 0.01)\leqslant 0.05$? Compare with the table.
