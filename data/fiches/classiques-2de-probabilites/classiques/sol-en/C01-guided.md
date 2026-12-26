The idea is to check whether the cases we count all have the same probability. If they do not, counting is not enough.

1.
   a. The four outcomes are **HH, HT, TH and TT**. The coin is assumed to be fair: on each toss, neither side is favoured. So none of the four outcomes has any reason to be more likely than another. **We assume that they are equally likely: this is the hypothesis of the model.** Each one has probability $\dfrac{1}{4}$.
   b. Three outcomes out of four contain at least one head: HH, HT and TH. **The probability is $\dfrac{3}{4}$.**

2.
   a. After tails on the first toss, we toss a second time.

      ```probtree
      Heads:1/2
      Tails:1/2
        Heads:1/2
        Tails:1/2
      ```

   b. We multiply the probabilities along each path.

      - Case H: $\dfrac{1}{2}$.
      - Case TH: $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$.
      - Case TT: $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$.

      **The three cases are not equally likely**: H is twice as likely as each of the other two.

   c. The favourable paths are H and TH:

      $$\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}$$

      We find $\dfrac{3}{4}$ again. D'Alembert did find the three cases, but **he treated them as if they were equally likely**. In fact, case H brings together two outcomes of question 1): HH and HT.

3.
   a. Heads comes up at least once if the sum `a + b` is ~1~ or ~2~. We then add up the results of the games, and divide by the number of games.

      ```python
      from random import randint

      def game():
          a = randint(0, 1)
          b = randint(0, 1)
          if a + b >= 1:
              return 1
          return 0

      def frequency(n):
          total = 0
          for k in range(n):
              total = total + game()
          return total / n
      ```

      The condition can also be written `a == 1 or b == 1`.

   b. When ~n~ is large, the relative frequency is usually close to the probability. Here, ~0.7545~ is less than ~0.01~ away from ~0.75~, but more than ~0.08~ away from $\dfrac{2}{3}\approx0.667$. **We rule out the answer $\dfrac{2}{3}$.**
   c. No. With ~10~ games, the frequencies vary a lot from one call to the next. The value ~0.7~ is even closer to $\dfrac{2}{3}$ than to ~0.75~. **With ~n=10~, we cannot decide.**
   d. **No.** A frequency changes with each call, and it is only close to the probability: the simulation cannot tell ~0.75~ from ~0.751~, for example. It allows us to rule out an answer that is too far away. **It is the calculation in question 1) that proves the result.**

4.
   a. The three values are not equally likely. We go back to the four equally likely outcomes HH, HT, TH and TT.

      | Number of heads | $0$ | $1$ | $2$ |
      | --- | --- | --- | --- |
      | Outcomes | TT | HT, TH | HH |
      | Probability | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

      **Getting exactly one head is twice as likely as getting ~0~, or as getting ~2~.**

   b. The ~11~ totals are not equally likely: ~2~ can only be made with ~1+1~, whereas ~7~ can be made in several ways. We tell the two dice apart, for example one red and one blue. There are ~6*6=36~ pairs, equally likely because the dice are fair.

      The pairs with total ~7~ are $(1\,;6)$, $(2\,;5)$, $(3\,;4)$, $(4\,;3)$, $(5\,;2)$ and $(6\,;1)$: there are ~6~ of them. **The probability of getting ~7~ is $\dfrac{6}{36}=\dfrac{1}{6}$.**

5.
   a. The four cases are **H, TH, TTH and TTT**. Three cases out of four are favourable: d'Alembert would give **$\dfrac{3}{4}$**.
   b. The complementary event is "never getting heads", that is, TTT. Following the path, its probability is $\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{8}$. So the probability of getting heads is:

      $$1-\dfrac{1}{8}=\dfrac{7}{8}$$

      **The true probability is $\dfrac{7}{8}$, not $\dfrac{3}{4}$.**

   c. **The cases we count must be equally likely.** Otherwise, we add the probabilities of the favourable cases, which are not all equal.
