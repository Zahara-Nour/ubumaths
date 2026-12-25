The number of sixes follows a binomial distribution, and "at least" is calculated with the complementary event: getting too few sixes.

1. We roll dice: it is the same trial repeated independently, with two outcomes, getting a six (success, with probability $\dfrac{1}{6}$) or not. The number of sixes counts the successes. So it follows a binomial distribution: ~X~, with ~6~ dice, follows $\mathcal{B}\left(6\,;\dfrac{1}{6}\right)$; ~Y~, with ~12~ dice, follows $\mathcal{B}\left(12\,;\dfrac{1}{6}\right)$; ~Z~, with ~18~ dice, follows $\mathcal{B}\left(18\,;\dfrac{1}{6}\right)$.

   **Bet I.** We lose if we get no six:

   $$P(X\geqslant 1)=1-\left(\dfrac{5}{6}\right)^6\approx 0.6651$$

   **Bet II.** We lose if we get no six or only one:

   $$\begin{align*} P(Y\geqslant 2) &= 1-\left(\dfrac{5}{6}\right)^{12}-12\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{11} \\ &\approx 0.6187 \end{align*}$$

   **Bet III.** We lose if we get no six, one six or two sixes:

   $$\begin{align*} P(Z=0) &= \left(\dfrac{5}{6}\right)^{18}\approx 0.0376 \\ P(Z=1) &= 18\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{17}\approx 0.1352 \\ P(Z=2) &= \binom{18}{2}\left(\dfrac{1}{6}\right)^2\left(\dfrac{5}{6}\right)^{16}\approx 0.2299 \end{align*}$$

   We subtract these three probabilities from ~1~, without rounding them: $P(Z\geqslant 3)\approx 0.5973$.

   **Bet I is the safest, then bet II, then bet III.** The required proportion of sixes is the same, but the chances are not.

2. With ~n~ dice, the number of sixes follows the distribution $\mathcal{B}\left(n\,;\dfrac{1}{6}\right)$. The probability of getting at least two sixes is:

   $$1-\left(\dfrac{5}{6}\right)^n-\dfrac{n}{6}\left(\dfrac{5}{6}\right)^{n-1}$$

   It cannot go down when one die is added: if we already have two sixes, one more die changes nothing. So we only need to find the first number of dice that works. With a calculator, we find about ~0.6635~ with ~13~ dice, which is less than ~0.6651~, and about ~0.7040~ with ~14~ dice.

   **This bet is at least as safe as bet I from ~14~ dice onwards.**

3. The function `proba(n, k)` returns the probability of getting at least `k` sixes with `n` dice. It adds up the probabilities of getting ~0~ sixes, ~1~ six, and so on up to `k - 1` sixes, then subtracts this sum from ~1~. We use the equality $\left(\dfrac{1}{6}\right)^j\left(\dfrac{5}{6}\right)^{n-j}=\dfrac{5^{n-j}}{6^n}$.

   ```python
   from math import comb

   def proba(n, k):
       s = 0
       for j in range(k):
           s = s + comb(n, j) * 5**(n-j) / 6**n
       return 1 - s

   for N in [1, 2, 3, 4, 5, 10, 100]:
       print(N, round(proba(6 * N, N), 4))
   ```

   The program gives:

   | $N$ | dice | probability of winning |
   | --- | --- | --- |
   | $1$ | $6$ | $0.6651$ |
   | $2$ | $12$ | $0.6187$ |
   | $3$ | $18$ | $0.5973$ |
   | $4$ | $24$ | $0.5845$ |
   | $5$ | $30$ | $0.5757$ |
   | $10$ | $60$ | $0.5536$ |
   | $100$ | $600$ | $0.5170$ |

   **We conjecture that this probability decreases as ~N~ increases, and that it gets closer to ~0.5~.** These values are not a proof, but they all point the same way.
