In roulette, the ball stops at random on one of the ~37~ pockets: ~18~ red, ~18~ black and one green, the zero. The spins are independent. Let $p=\dfrac{18}{37}\approx 0.4865$ be the probability that red comes up.

Red has just come up ten times in a row. A player then bets on black: "Black is late, it is bound to come up in the end!" Is he right?

1. The eleventh spin.
   a. Calculate the probability that ten given spins are all red.
   b. Given that the first ten spins are red, what is the probability that the eleventh is black?
   c. Compare the probability of getting ten reds then a black with that of getting eleven reds. What should we answer to the player?
2. Such a rare event? In one evening, there are $1\,000$ spins. For ~i~ from ~1~ to ~991~, let $Y_i$ be the random variable equal to ~1~ if the ten spins number ~i~ to ~i+9~ are all red, and ~0~ otherwise. Let $N=Y_1+Y_2+\ldots+Y_{991}$.
   a. Calculate $E(N)$.
   b. Calculate $P(Y_1=1)\times P(Y_2=1)$, then the probability that $Y_1$ and $Y_2$ are both equal to ~1~. Are these variables independent? Does this cast doubt on the calculation of $E(N)$?
   c. The function `run()` simulates an evening and returns `1` if red comes up ten times in a row at least once, and `0` otherwise. Complete the program and run it. Why is the result not close to $E(N)$?

      ```python
      from random import random

      def run():
          reds = 0
          for i in range(1000):
              if random() < 18/37:
                  reds = .........
                  if reds == 10:
                      return 1
              else:
                  reds = .........
          return 0

      s = 0
      for j in range(10000):
          s = s + run()
      print(s / 10000)
      ```

3. "The law of large numbers says that black must catch up." After the ten reds, there are ~n~ more spins. Let $R_n$ be the number of reds among these ~n~ spins, and $T_n=\dfrac{10+R_n}{n+10}$ the frequency of red since the beginning.
   a. Express $E(T_n)$ in terms of ~n~, then calculate it for ~n=100~, $n=1\,000$ and $n=10\,000$.
   b. Find the limit of $E(T_n)$ as ~n~ tends to $+\infty$.
   c. At the end of the ten reds, red is ~10~ ahead of black. How far ahead is it, on average, after ~n~ more spins? Does black catch up?
4. Difference in number, difference in frequency. We forget the ten reds and spin ~n~ times. Let $S_n$ be the number of reds and $F_n=\dfrac{S_n}{n}$ their frequency.
   a. Express in terms of ~n~ the standard deviation of $S_n$ and that of $F_n$. Find their limits as ~n~ tends to $+\infty$.
   b. The function `gaps(n)` returns the probability that $S_n$ differs from ~np~ by at most ~10~, and the probability that $F_n$ differs from ~p~ by at least ~0.01~. We use the integer `d`, equal to $|37k-18n|$, that is, to $37\times|k-np|$. Complete the two conditions, then run the program for ~n=100~ and $n=1\,000$.

      ```python
      from math import comb

      def proba(n, k):
          a = comb(n, k) * 18**k * 19**(n-k)
          return a / 37**n

      def gaps(n):
          s = 0
          t = 0
          for k in range(n + 1):
              d = abs(37*k - 18*n)
              if .........:
                  s = s + proba(n, k)
              if .........:
                  t = t + proba(n, k)
          return s, t
      ```

   c. For $n=10\,000$, we find about ~0.159~ and ~0.045~. What does the law of large numbers really say?
5. With the Bienaymé-Chebyshev inequality.
   a. Show that $P(|S_n-np|\geqslant\sqrt{n})<\dfrac{1}{4}$ for every $n\geqslant 1$. A program gives between ~0.042~ and ~0.046~ for ~n=100~, $n=1\,000$ and $n=10\,000$. Comment.
   b. From which value of ~n~ onwards does this inequality guarantee that $P(|F_n-p|\geqslant 0.01)\leqslant 0.05$?
6. What if we are not sure that the roulette wheel is fair? What might ten reds in a row lead us to suspect? Should we then bet on black?
