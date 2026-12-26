We count the choices made before the empty box is opened: the number of times the left pocket is chosen follows a binomial distribution.

1. Let us first suppose that the box found empty is the left one, and that ~k~ matches are left on the right. Before this opening, he has chosen the left pocket ~n~ times and the right pocket ~n-k~ times, that is, ~2n-k~ choices altogether.

   Let ~X~ be the number of times he chooses the left pocket in the first ~2n-k~ choices. We repeat the same trial, "choose a pocket", ~2n-k~ times independently, with two outcomes: the left one (success, with probability $\dfrac{1}{2}$) or the right one. ~X~ counts the successes, so ~X~ follows the distribution $\mathcal{B}\left(2n-k\,;\dfrac{1}{2}\right)$:

   $$\begin{align*} P(X=n) &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^n\left(\dfrac{1}{2}\right)^{n-k} \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

   He finds the left box empty, with ~k~ matches on the right, exactly when ~X=n~ and the next choice is the left pocket again. This choice is independent of the previous ones, so the probability is $P(X=n)\times\dfrac{1}{2}$.

   By symmetry, the probability is the same if the box found empty is the right one. These two cases cannot happen together, so we add:

   $$\begin{align*} P(K=k) &= 2\times P(X=n)\times\dfrac{1}{2} \\ &= \binom{2n-k}{n}\left(\dfrac{1}{2}\right)^{2n-k} \end{align*}$$

   **This is the required formula.** For example, here is the probability distribution of ~K~ for ~n=4~:

   | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
   | --- | --- | --- | --- | --- | --- |
   | $P(K=k)$ | $\dfrac{35}{128}$ | $\dfrac{35}{128}$ | $\dfrac{15}{64}$ | $\dfrac{5}{32}$ | $\dfrac{1}{16}$ |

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

2. These probabilities are strictly positive: we compare their quotient with ~1~. Let ~k~ be an integer such that $0\leqslant k\leqslant n-1$. We write the binomial coefficients with factorials:

   $$\begin{align*} \binom{2n-k-1}{n} &= \dfrac{(2n-k-1)!}{n!\,(n-k-1)!} \\ \binom{2n-k}{n} &= \dfrac{(2n-k)!}{n!\,(n-k)!} \end{align*}$$

   Their quotient is $\dfrac{n-k}{2n-k}$, and the quotient of the powers of $\dfrac{1}{2}$ is ~2~. So:

   $$\dfrac{P(K=k+1)}{P(K=k)}=\dfrac{2n-2k}{2n-k}$$

   For ~k=0~, this quotient is ~1~: $P(K=1)=P(K=0)$. For $k\geqslant 1$, the numerator is strictly less than the denominator: the probability decreases when we go from ~k~ to ~k+1~.

   **Whatever ~n~ is, the most likely values are ~0~ and ~1~, which are equally likely.**

3. We program the formula, then we add up: the products $k\times P(K=k)$ for the expected value, the probabilities until we reach ~c~ for the threshold.

   ```python
   from math import comb

   def proba(n, k):
       return comb(2*n - k, n) / 2**(2*n - k)

   def expected_value(n):
       s = 0
       for k in range(n + 1):
           s = s + k * proba(n, k)
       return s

   def threshold(n, c):
       k = 0
       s = proba(n, 0)
       while s < c:
           k = k + 1
           s = s + proba(n, k)
       return k

   print(round(expected_value(50), 2))
   print(threshold(50, 0.5))
   ```

   The program displays `7.04`, then `6`. **On average, there are about ~7~ matches left out of ~50~ in the other box, and a little more than half the time, there are at most ~6~ left.** If we also display the sums, we find $P(K\leqslant 5)\approx 0.4616$ and $P(K\leqslant 6)\approx 0.5295$.
