The roulette wheel has no memory: black does not catch up. Over time, red's lead simply becomes negligible compared with the number of spins.

1.
   a. The spins are independent, so this probability is:

      $$p^{10}=\left(\dfrac{18}{37}\right)^{10}\approx 0.00074$$

      **This is about one chance in $1\,350$.**
   b. The eleventh spin is independent of the first ten. **So the probability that it is black is still $\dfrac{18}{37}\approx 0.4865$.**
   c. The spins are independent, and red and black have the same probability ~p~. So the two sequences of eleven spins have the same probability:

      $$p^{10}\times p=p^{11}\approx 0.00036$$

      **The player is wrong: after ten reds, an eleventh red is exactly as likely as a black.** What was rare was getting ten reds in a row, and that has already happened.

2.
   a. $Y_i$ is equal to ~1~ with probability $p^{10}$ and to ~0~ otherwise, so $E(Y_i)=p^{10}$. By linearity of expectation:

      $$E(N)=991\times p^{10}\approx 0.74$$

      **On average, there are about ~0.74~ runs of ten reds per evening**, where a sequence of eleven reds counts as two runs.
   b. We have $P(Y_1=1)\times P(Y_2=1)=p^{10}\times p^{10}=p^{20}$. The variables $Y_1$ and $Y_2$ are both equal to ~1~ if the first eleven spins are red: the probability is $p^{11}$. Now $p^{11}\neq p^{20}$, because ~0<p<1~. **So $Y_1$ and $Y_2$ are not independent.** The calculation of $E(N)$ is still right, because linearity of expectation does not need independence.
   c. If red comes up, the current run gets longer by ~1~; otherwise, it starts again from ~0~:

      ```python
      from random import random

      def run():
          reds = 0
          for i in range(1000):
              if random() < 18/37:
                  reds = reds + 1
                  if reds == 10:
                      return 1
              else:
                  reds = 0
          return 0

      s = 0
      for j in range(10000):
          s = s + run()
      print(s / 10000)
      ```

      One run of the program displayed `0.3151`; the value changes every time, but stays close to ~0.32~. **So in almost one evening out of three, red comes up ten times in a row at least once: it is not so rare.**

      The program estimates the probability $P(N\geqslant 1)$, not $E(N)$. The runs often come in clusters: if red comes up twelve times in a row, ~N~ increases by ~3~. So on the evenings when there are some, we often count several, which explains why $E(N)$ is larger than this probability.

3.
   a. We repeat the same trial ~n~ times independently and $R_n$ counts the reds: $R_n$ follows the distribution $\mathcal{B}(n\,;p)$, with expected value ~np~. By linearity of expectation:

      $$E(T_n)=\dfrac{10+np}{n+10}=\dfrac{10+\dfrac{18n}{37}}{n+10}$$

      | $n$ | $E(T_n)$ |
      | --- | --- |
      | $100$ | $\approx 0.5332$ |
      | $1\,000$ | $\approx 0.4916$ |
      | $10\,000$ | $\approx 0.4870$ |

   b. We divide the numerator and the denominator by ~n~:

      $$E(T_n)=\dfrac{\dfrac{10}{n}+p}{1+\dfrac{10}{n}}$$

      Now $\lim\limits_{n \to +\infty} \dfrac{10}{n} = 0$. By the limits of a sum and of a quotient, **the limit of $E(T_n)$ is $p=\dfrac{18}{37}$.**
   c. Among the next ~n~ spins, there are on average ~np~ reds and ~np~ blacks, because the two colours have the same probability. **So on average, red stays ~10~ ahead**: black does not catch up. If the frequency of red gets closer to ~p~, it is because this lead is divided by a larger and larger number of spins: **it is not caught up, it is diluted.**

4.
   a. $S_n$ follows the distribution $\mathcal{B}(n\,;p)$, so $V(S_n)=np(1-p)$. Moreover, $V(F_n)=\dfrac{1}{n^2}\times V(S_n)=\dfrac{p(1-p)}{n}$. We have:

      $$p(1-p)=\dfrac{18}{37}\times\dfrac{19}{37}=\dfrac{342}{1\,369}\approx 0.2498$$

      **The standard deviation of $S_n$ is $\sqrt{n}\times\sqrt{p(1-p)}$ and that of $F_n$ is $\dfrac{\sqrt{p(1-p)}}{\sqrt{n}}$.** Now $\sqrt{n}$ tends to $+\infty$ as ~n~ tends to $+\infty$, and $\sqrt{p(1-p)}$ is a strictly positive number that does not depend on ~n~. **So the standard deviation of $S_n$ tends to $+\infty$, and that of $F_n$ tends to ~0~.**
   b. The difference $|k-np|$ is at most ~10~ when $d\leqslant 370$. The difference in frequency $\left|\dfrac{k}{n}-p\right|$ is at least ~0.01~ when $|k-np|\geqslant 0.01n$, that is, when $100d\geqslant 37n$:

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
              if d <= 370:
                  s = s + proba(n, k)
              if 100 * d >= 37 * n:
                  t = t + proba(n, k)
          return s, t

      for n in [100, 1000]:
          s, t = gaps(n)
          print(n, round(s, 3), round(t, 3))
      ```

      The program gives the first two rows of the table, and the question gives the third:

      | $n$ | number: difference of at most $10$ | frequency: difference of at least $0.01$ |
      | --- | --- | --- |
      | $100$ | $0.955$ | $0.842$ |
      | $1\,000$ | $0.473$ | $0.527$ |
      | $10\,000$ | $0.159$ | $0.045$ |

   c. **The law of large numbers is about the frequency**: the probability that it differs from ~p~ by at least ~0.01~ tends to ~0~. **It says nothing of the kind about the number of reds**: on the contrary, it is less and less common for it to stay within ~10~ of ~np~. So nothing forces black to "catch up".

5.
   a. We apply the Bienaymé-Chebyshev inequality to $S_n$, with expected value ~np~ and variance $np(1-p)$, and $\delta=\sqrt{n}$:

      $$P(|S_n-np|\geqslant\sqrt{n})\leqslant\dfrac{np(1-p)}{n}=p(1-p)$$

      Now $p(1-p)=\dfrac{342}{1\,369}$ and $4\times342=1\,368<1\,369$. **So this probability is strictly less than $\dfrac{1}{4}$.** The values calculated by the program are more than five times smaller: the inequality is true for all distributions, but it is far from precise.
   b. We apply the same inequality to $F_n$, with expected value ~p~ and variance $\dfrac{p(1-p)}{n}$, and $\delta=0.01$:

      $$P(|F_n-p|\geqslant 0.01)\leqslant\dfrac{p(1-p)}{0.0001n}$$

      It is enough for this upper bound to be less than or equal to ~0.05~, that is:

      $$n\geqslant\dfrac{p(1-p)}{0.0001\times0.05}\approx 49\,963.5$$

      **The inequality guarantees the result from $n=49\,964$ onwards.** This is only a sufficient condition: according to the table, ~0.045~ is already less than ~0.05~ for $n=10\,000$.

6. Ten reds in a row are rare with a fair wheel. **So they might lead us to suspect that the wheel favours red**, and that would be a reason to bet on red, not on black.
