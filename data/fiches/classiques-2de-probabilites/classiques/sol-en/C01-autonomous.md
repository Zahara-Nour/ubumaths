The idea is to check whether the cases we count all have the same probability. If they do not, counting is not enough.

1. **With two tosses.** The outcomes are HH, HT, TH and TT. The coin is fair: we assume that these four outcomes are equally likely. Three of them contain at least one head. **The probability is $\dfrac{3}{4}$.**

   **With the tree of the game that stops.** After tails on the first toss, we toss a second time.

   ```probtree
   Heads:1/2
   Tails:1/2
     Heads:1/2
     Tails:1/2
   ```

   Case H has probability $\dfrac{1}{2}$. Cases TH and TT each have probability $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$. The favourable paths are H and TH:

   $$\dfrac{1}{2}+\dfrac{1}{4}=\dfrac{3}{4}$$

   We find the same result again. **D'Alembert treated his three cases as if they were equally likely**, whereas H is twice as likely as TH or TT.

2. We represent heads by ~1~ and tails by ~0~. Heads comes up at least once if the sum of the two tosses is at least ~1~.

   ```python
   from random import randint

   def frequency(n):
       total = 0
       for k in range(n):
           a = randint(0, 1)
           b = randint(0, 1)
           if a + b >= 1:
               total = total + 1
       return total / n
   ```

   For example, three calls to `frequency(10)` returned ~0.8~, ~0.7~ and ~1~: the frequencies vary too much. **With ~n=10~, we cannot decide.**

   A call to `frequency(10000)` returned ~0.7545~. This is less than ~0.01~ away from ~0.75~, but more than ~0.08~ away from $\dfrac{2}{3}\approx0.667$. **With ~n=10000~, we can rule out $\dfrac{2}{3}$.**

   **This is not a proof**: a frequency changes with each call, and it is only close to the probability. It is the calculation in question 1) that proves the result.

3.
   a. The three values are not equally likely. We go back to the four equally likely outcomes HH, HT, TH and TT.

      | Number of heads | $0$ | $1$ | $2$ |
      | --- | --- | --- | --- |
      | Outcomes | TT | HT, TH | HH |
      | Probability | $\dfrac{1}{4}$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ |

      **The correct probabilities are $\dfrac{1}{4}$, $\dfrac{1}{2}$ and $\dfrac{1}{4}$.**

   b. The ~11~ totals are not equally likely: ~2~ can only be made with ~1+1~, whereas ~7~ can be made in several ways. We tell the two dice apart. There are ~6*6=36~ pairs, equally likely because the dice are fair.

      The pairs with total ~7~ are $(1\,;6)$, $(2\,;5)$, $(3\,;4)$, $(4\,;3)$, $(5\,;2)$ and $(6\,;1)$: there are ~6~ of them. **The probability of getting ~7~ is $\dfrac{6}{36}=\dfrac{1}{6}$.**

4. The cases are H, TH, TTH and TTT. Three cases out of four are favourable: **d'Alembert would give $\dfrac{3}{4}$**.

   But these cases are not equally likely. The complementary event is "never getting heads", that is, TTT, with probability $\dfrac{1}{2}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{8}$. So the probability of getting heads is:

   $$1-\dfrac{1}{8}=\dfrac{7}{8}$$

   **The true probability is $\dfrac{7}{8}$.** Counting cases is not enough: the cases must be equally likely.
