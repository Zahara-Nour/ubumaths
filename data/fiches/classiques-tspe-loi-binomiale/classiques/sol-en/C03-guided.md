We count the choices made before the empty box is opened: the number of times the left pocket is chosen follows a binomial distribution.

1.
   a. The first three choices, L, R and L, empty the left box and leave one match on the right. At the fourth choice, he opens the left box: it is empty. One match is left in the other box, so **~K=1~**.
   b. ~2~ matches are left in the other box if it has never been used. The sequences are **LLL and RRR**: two choices empty the box, the third one finds it empty. The choices are independent, so each sequence has probability $\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$:

      $$P(K=2)=2\times\dfrac{1}{8}=\dfrac{1}{4}$$

   c. If the box found empty is the left one, the first three choices contain two Ls and one R, and then comes an L: **LLRL, LRLL, RLLL**. If it is the right one, we swap the roles: **RRLR, RLRR, LRRR**. That makes ~6~ sequences of ~4~ choices, each with probability $\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$:

      $$P(K=1)=6\times\dfrac{1}{16}=\dfrac{3}{8}$$

      ~K~ can only be ~0~, ~1~ or ~2~, so:

      $$P(K=0)=1-\dfrac{1}{4}-\dfrac{3}{8}=\dfrac{3}{8}$$

2.
   a. The left box has been emptied: he has chosen the left pocket **~n~ times**. There are ~k~ matches left on the right: he has chosen the right pocket **~n-k~ times**. Altogether, he has made **~2n-k~ choices**.
   b. We repeat the same trial, "choose a pocket", ~2n-k~ times independently. Each trial has two outcomes: the left pocket (success, with probability $\dfrac{1}{2}$) or the right one. ~X~ counts the successes, so **~X~ follows the distribution $\mathcal{B}\left(2n-k\,;\dfrac{1}{2}\right)$**. Therefore:

      $$\begin{align*} P(X=n) &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^n\left(\dfrac{1}{2}\right)^{n-k} \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

   c. He finds the left box empty, with ~k~ matches on the right, exactly when two events happen: ~X=n~, then the next choice is the left pocket. This choice is independent of the previous ones and has probability $\dfrac{1}{2}$. So the probability we want is $P(X=n)\times\dfrac{1}{2}$.

      The two pockets play the same role: the probability is the same for the right box. These two cases cannot happen together, so we add:

      $$\begin{align*} P(K=k) &= 2\times P(X=n)\times\dfrac{1}{2} \\ &= P(X=n) \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

      For ~n=2~, we do find $\dfrac{6}{16}=\dfrac{3}{8}$ again, then $\dfrac{3}{8}$ and $\dfrac{1}{4}$.

3.
   a. We take ~n=4~. For example, $P(K=0)=\binom{8}{4}\left(\dfrac{1}{2}\right)^8=\dfrac{70}{256}=\dfrac{35}{128}$. The other values are found in the same way:

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(K=k)$ | $\dfrac{35}{128}$ | $\dfrac{35}{128}$ | $\dfrac{15}{64}$ | $\dfrac{5}{32}$ | $\dfrac{1}{16}$ |

      We write everything with the denominator ~256~:

      $$\dfrac{70+70+60+40+16}{256}=\dfrac{256}{256}=1$$

      ```barres
      titre: Distribution of K for n = 4
      axes: matches left ; probability (in %)
      0 = 27.3 %
      1 = 27.3 %
      2 = 23.4 %
      3 = 15.6 %
      4 = 6.3 %
      valeurs: oui
      ```

   b. We multiply each value by its probability:

      $$\begin{align*} E(K) &= \dfrac{0\times70+1\times70+2\times60}{256} \\ &+\dfrac{3\times40+4\times16}{256} \\ &= \dfrac{374}{256} \\ &= \dfrac{187}{128}\approx 1.46 \end{align*}$$

      **If we repeat the experiment a large number of times with boxes of ~4~ matches, there are about ~1.46~ matches left in the other box on average.**

4.
   a. We replace ~k~ with ~k+1~ in the formula: the exponent becomes ~2n-k-1~. So the quotient of the powers of $\dfrac{1}{2}$ is ~2~. For the binomial coefficients:

      $$\begin{align*} \binom{2n-k-1}{n} &= \dfrac{(2n-k-1)!}{n!\,(n-k-1)!} \\ \binom{2n-k}{n} &= \dfrac{(2n-k)!}{n!\,(n-k)!} \end{align*}$$

      Now $(n-k)!=(n-k)\times(n-k-1)!$ and $(2n-k)!=(2n-k)\times(2n-k-1)!$. So the quotient of the coefficients is $\dfrac{n-k}{2n-k}$. **We multiply by ~2~**:

      $$\dfrac{P(K=k+1)}{P(K=k)}=\dfrac{2(n-k)}{2n-k}$$

   b. We compare the numerator ~2n-2k~ with the denominator ~2n-k~, which is strictly positive. For ~k=0~, they are equal: the quotient is ~1~, so $P(K=1)=P(K=0)$. For $k\geqslant 1$, we have ~2n-2k<2n-k~: the quotient is strictly less than ~1~, and the probability decreases when we go from ~k~ to ~k+1~.

      **Whatever ~n~ is, the most likely values are ~0~ and ~1~, which are equally likely.**

5.
   a. We apply the formula of question 2) c):

      ```python
      from math import comb

      def proba(n, k):
          return comb(2*n - k, n) / 2**(2*n - k)

      print(round(proba(50, 0), 4))
      ```

      The program displays `0.0796`: **$P(K=0)\approx 0.0796$**. This is one of the two most likely values, and yet it is rare.
   b. We add up the probabilities from ~k=0~, until we reach ~c~:

      ```python
      def threshold(n, c):
          k = 0
          s = proba(n, 0)
          while s < c:
              k = k + 1
              s = s + proba(n, k)
          return k

      print(threshold(50, 0.5), threshold(50, 0.95))
      ```

      The program displays `6 17`. If we also display the sums, we find $P(K\leqslant 5)\approx 0.4616$ and $P(K\leqslant 6)\approx 0.5295$, then $P(K\leqslant 16)\approx 0.9370$ and $P(K\leqslant 17)\approx 0.9525$.

      **A little more than half the time, there are at most ~6~ matches left in the other box; in more than ~95~% of cases, there are at most ~17~ left.**
   c. We add up the products $k\times P(K=k)$:

      ```python
      def expected_value(n):
          s = 0
          for k in range(n + 1):
              s = s + k * proba(n, k)
          return s

      print(round(expected_value(50), 2))
      ```

      The program displays `7.04`. **On average, there are about ~7~ matches left out of ~50~.**
