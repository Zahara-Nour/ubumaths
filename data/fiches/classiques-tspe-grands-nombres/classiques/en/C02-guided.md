In 1978, George Sicherman invented two strange dice. They are fair and have six faces:

| die | faces |
| --- | --- |
| red | $1$ ; $2$ ; $2$ ; $3$ ; $3$ ; $4$ |
| blue | $1$ ; $3$ ; $4$ ; $5$ ; $6$ ; $8$ |

We roll these two dice together, independently. Let ~R~ be the number shown by the red die and ~B~ the number shown by the blue die. An **ordinary** die is fair and has the numbers from ~1~ to ~6~.

1. The sum of the two dice.
   a. Draw up the two-way table of the sum ~R+B~, then give its distribution.
   b. Compare with the distribution of the sum of two ordinary dice.
2. A check.
   a. Calculate $E(R)$ and $E(B)$, then $V(R)$ and $V(B)$.
   b. Deduce $E(R+B)$ and $V(R+B)$. Check that we find the same values for the sum of two ordinary dice.
   c. Would this check be enough, on its own, to prove that the two sums have the same distribution?
3. Guessing the dice. Behind a screen, a player always rolls the same pair of dice: either two ordinary dice, or the two Sicherman dice.
   a. The player only announces the sum, at each roll. Can we guess which pair is being used, even after a million rolls?
   b. Calculate the probability of getting a double, that is, the same number on both dice, with each of the two pairs.
   c. The player now also says, at each roll, whether it was a double. Can we guess which pair is being used?
4. Where do these dice come from? We encode a die as a polynomial function: we add up the $x^k$, where ~k~ is the number on each of the six faces. An ordinary die is encoded as $d(x)=x+x^2+x^3+x^4+x^5+x^6$. Let ~r(x)~ be the code of the red die and ~b(x)~ the code of the blue die.
   a. Check that $r(x)=x+2x^2+2x^3+x^4$ and write down ~b(x)~.
   b. We expand $r(x)\times b(x)$. Explain why the coefficient of $x^5$ is the number of ways of getting the sum ~5~ with the two dice.
   c. Let $q(x)=1-x+x^2$. Check that $d(x)=r(x)\times q(x)$ and that $b(x)=d(x)\times q(x)$.
   d. Deduce that $r(x)\times b(x)=d(x)\times d(x)$, and find the result of question 1) b) again.
5. Are there any other pairs? We look for all the pairs of fair six-sided dice, numbered with integers greater than or equal to ~1~, whose sum has the same distribution as that of two ordinary dice.
   a. How many outcomes give the sum ~2~? Deduce that each die has exactly one face ~1~.
   b. Show that the largest number on each die appears on only one face, and that the sum of these two largest numbers is ~12~.
   c. In the program below, `dice(m)` returns the list of the dice that have a single face `1` and a single face `m`, their largest number. The instruction `pick(range(2, m), 4)` gives all the ways of choosing the other four numbers, from `2` to `m - 1`, with repetition allowed. Complete the program, run it and conclude.

      ```python
      import itertools as it

      pick = it.combinations_with_replacement

      def dice(m):
          result = []
          for c in pick(range(2, m), 4):
              result.append([1] + list(c) + [m])
          return result

      def sums(u, v):
          s = [a + b for a in u for b in v]
          return sorted(s)

      ordinary = [1, 2, 3, 4, 5, 6]
      target = .........
      for m in range(2, 7):
          for u in dice(m):
              for v in dice(.........):
                  if sums(u, v) == target:
                      print(u, v)
      ```
