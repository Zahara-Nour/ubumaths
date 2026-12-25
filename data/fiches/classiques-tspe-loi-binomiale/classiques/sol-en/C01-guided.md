"At least" is calculated with the complementary event: we subtract from ~1~ the probabilities of getting too few sixes.

1.
   a. We repeat the same trial, "roll a die", ~6~ times independently. Each trial has two outcomes: getting a six (success, with probability $\dfrac{1}{6}$) or not. ~X~ counts the successes, so **~X~ follows the distribution $\mathcal{B}\left(6\,;\dfrac{1}{6}\right)$**.
   b. We win bet I if $X\geqslant 1$. The complementary event is $\{X=0\}$: no die shows a six.

      $$\begin{align*} P(X\geqslant 1) &= 1-\left(\dfrac{5}{6}\right)^6 \\ &= \dfrac{31\,031}{46\,656} \\ &\approx 0.6651 \end{align*}$$

      **We win bet I with a probability of about ~0.6651~.**

2.
   a. It is the same trial, repeated ~12~ times or ~18~ times independently, and we count the successes. So **~Y~ follows the distribution $\mathcal{B}\left(12\,;\dfrac{1}{6}\right)$ and ~Z~ follows the distribution $\mathcal{B}\left(18\,;\dfrac{1}{6}\right)$**.
   b. The complementary event of $\{Y\geqslant 2\}$ is made up of $\{Y=0\}$ and $\{Y=1\}$. Now:

      $$\begin{align*} P(Y=0) &= \left(\dfrac{5}{6}\right)^{12} \\ P(Y=1) &= \binom{12}{1}\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{11} \\ &= 2\left(\dfrac{5}{6}\right)^{11} \end{align*}$$

      We subtract these two probabilities from ~1~:

      $$P(Y\geqslant 2)=1-\left(\dfrac{5}{6}\right)^{12}-2\left(\dfrac{5}{6}\right)^{11}$$

      **We win bet II with a probability of about ~0.6187~.**
   c. We apply the formula of the binomial distribution, then use a calculator:

      $$\begin{align*} P(Z=0) &= \left(\dfrac{5}{6}\right)^{18}\approx 0.0376 \\ P(Z=1) &= 18\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^{17}\approx 0.1352 \\ P(Z=2) &= \binom{18}{2}\left(\dfrac{1}{6}\right)^2\left(\dfrac{5}{6}\right)^{16}\approx 0.2299 \end{align*}$$

      We subtract these three probabilities from ~1~, without rounding them: $P(Z\geqslant 3)\approx 0.5973$. **We win bet III with a probability of about ~0.5973~.**
   d. **Bet I is the safest**, then comes bet II, then bet III. The argument is wrong: the required proportion of sixes is the same, but the chances are not.

3. We use the formula of the binomial distribution again:

   $$\begin{align*} P(X=1) &= 6\times\dfrac{1}{6}\times\left(\dfrac{5}{6}\right)^5\approx 0.4019 \\ P(Y=2) &= \binom{12}{2}\left(\dfrac{1}{6}\right)^2\left(\dfrac{5}{6}\right)^{10}\approx 0.2961 \\ P(Z=3) &= \binom{18}{3}\left(\dfrac{1}{6}\right)^3\left(\dfrac{5}{6}\right)^{15}\approx 0.2452 \end{align*}$$

   **These probabilities go down too**: the more dice there are, the rarer it is to get exactly one six for every six dice.

4.
   a. The number of sixes obtained with ~n~ dice follows the distribution $\mathcal{B}\left(n\,;\dfrac{1}{6}\right)$, for the same reasons. We lose if we get no six or only one. So the probability of winning is:

      $$1-\left(\dfrac{5}{6}\right)^n-\dfrac{n}{6}\left(\dfrac{5}{6}\right)^{n-1}$$

   b. If the first ~n~ dice already give at least two sixes, one more die changes nothing: we still win. So adding a die keeps all the winning cases: **the probability of winning cannot go down**.
   c. We need a probability of at least $P(X\geqslant 1)\approx 0.6651$. With a calculator, we find about ~0.6635~ with ~13~ dice: this is not enough, and fewer dice cannot do better, by question b). With ~14~ dice, we find about ~0.7040~. **We need ~14~ dice.**

5.
   a. In `s`, we add up the probabilities of getting ~0~ sixes, ~1~ six, and so on up to `k - 1` sixes, then we subtract this sum from ~1~:

      ```python
      from math import comb

      def proba(n, k):
          s = 0
          for j in range(k):
              s = s + comb(n, j) * 5**(n-j) / 6**n
          return 1 - s
      ```

      Indeed, $\left(\dfrac{1}{6}\right)^j\left(\dfrac{5}{6}\right)^{n-j}=\dfrac{5^{n-j}}{6^n}$. We can also write `comb(n, j) * (1/6)**j * (5/6)**(n-j)`.
   b. We call the function for each value of ~N~:

      ```python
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

   c. **We conjecture that this probability decreases as ~N~ increases, and that it gets closer to ~0.5~.** Seven values are not a proof, but they all point the same way: Pepys's bet with ~6~ dice seems to be the safest of all.
