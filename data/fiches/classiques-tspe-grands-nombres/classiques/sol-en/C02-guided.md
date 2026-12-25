We count the outcomes, then we encode each die as a polynomial: multiplying two polynomials amounts to adding two dice.

1.
   a. The faces of the red die are in columns, those of the blue die in rows:

      | blue / red | $1$ | $2$ | $2$ | $3$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $1$ | $2$ | $3$ | $3$ | $4$ | $4$ | $5$ |
      | $3$ | $4$ | $5$ | $5$ | $6$ | $6$ | $7$ |
      | $4$ | $5$ | $6$ | $6$ | $7$ | $7$ | $8$ |
      | $5$ | $6$ | $7$ | $7$ | $8$ | $8$ | $9$ |
      | $6$ | $7$ | $8$ | $8$ | $9$ | $9$ | $10$ |
      | $8$ | $9$ | $10$ | $10$ | $11$ | $11$ | $12$ |

      The ~36~ cells are equally likely. We count those that give each sum:

      | sum | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | cells | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |

      | sum | $8$ | $9$ | $10$ | $11$ | $12$ |
      | --- | --- | --- | --- | --- | --- |
      | cells | $5$ | $4$ | $3$ | $2$ | $1$ |

      **We divide these numbers by ~36~ to get the distribution of ~R+B~.** For example, $P(R+B=7)=\dfrac{6}{36}=\dfrac{1}{6}$.
   b. With two ordinary dice, there are also ~36~ equally likely cells, and we find the same numbers: a single cell for ~2~, two for ~3~, and so on up to six for ~7~, then fewer and fewer down to one for ~12~. **The two sums have the same distribution.**

2.
   a. The six faces of a die are equally likely:

      $$\begin{align*} E(R) &= \dfrac{1+2+2+3+3+4}{6}=\dfrac{5}{2} \\ E(B) &= \dfrac{1+3+4+5+6+8}{6}=\dfrac{9}{2} \end{align*}$$

      We then use the König-Huygens formula:

      $$\begin{align*} V(R) &= \dfrac{1+4+4+9+9+16}{6}-\left(\dfrac{5}{2}\right)^2 \\ &= \dfrac{43}{6}-\dfrac{25}{4} \\ &= \dfrac{11}{12} \end{align*}$$

      $$\begin{align*} V(B) &= \dfrac{1+9+16+25+36+64}{6}-\left(\dfrac{9}{2}\right)^2 \\ &= \dfrac{151}{6}-\dfrac{81}{4} \\ &= \dfrac{59}{12} \end{align*}$$

   b. By linearity of expectation, $E(R+B)=\dfrac{5}{2}+\dfrac{9}{2}=7$. The two dice are rolled independently, so we can add the variances:

      $$V(R+B)=\dfrac{11}{12}+\dfrac{59}{12}=\dfrac{70}{12}=\dfrac{35}{6}$$

      For an ordinary die, the expected value is $\dfrac{21}{6}=\dfrac{7}{2}$ and the variance is $\dfrac{91}{6}-\dfrac{49}{4}=\dfrac{35}{12}$. So with two independent ordinary dice, we find $2\times\dfrac{7}{2}=7$ and $2\times\dfrac{35}{12}=\dfrac{35}{6}$. **These are indeed the same values.**
   c. **No: two different distributions can have the same expected value and the same variance.** For example, a variable equal to ~-1~ or ~1~, with probability $\dfrac{1}{2}$ each, has expected value ~0~ and variance ~1~. A variable equal to ~-2~, ~0~ or ~2~, with probabilities $\dfrac{1}{8}$, $\dfrac{3}{4}$ and $\dfrac{1}{8}$, also has expected value ~0~ and variance $\dfrac{4}{8}+\dfrac{4}{8}=1$. It is the table of question 1) a) that proves that the distributions are equal.

3.
   a. **No, it is impossible.** The two sums have the same distribution: the observed frequencies get closer to the same probabilities, whichever pair is used. Even a million rolls tell us nothing.
   b. With two ordinary dice, ~6~ cells out of ~36~ give a double: the probability is $\dfrac{6}{36}=\dfrac{1}{6}$.

      With the Sicherman dice, only the numbers ~1~, ~3~ and ~4~ are on both dice. Double ~1~ can be obtained in only one way, double ~3~ in two ways, because the red die has two faces ~3~, and double ~4~ in only one way:

      $$\dfrac{1+2+1}{36}=\dfrac{4}{36}=\dfrac{1}{9}$$

      **The probability of a double is $\dfrac{1}{6}$ with the ordinary dice, and $\dfrac{1}{9}$ with the Sicherman dice.**
   c. **Yes, after a large number of rolls.** By the law of large numbers, the frequency of doubles is very rarely far from their probability when the number of rolls is large. So it will be close to $\dfrac{1}{6}\approx 0.167$ or to $\dfrac{1}{9}\approx 0.111$, and we will know almost surely which of the two pairs is being used.

4.
   a. The red die has one face ~1~, two faces ~2~, two faces ~3~ and one face ~4~, so $r(x)=x+2x^2+2x^3+x^4$. The blue die has a single face for each of its numbers: **$b(x)=x+x^3+x^4+x^5+x^6+x^8$**.
   b. When we expand, we multiply each term $x^i$ of a red face by each term $x^j$ of a blue face. We get $x^i\times x^j=x^{i+j}$: the exponent is the sum of the two numbers. So each pair of faces whose sum is ~5~ gives a term $x^5$, and the other pairs give none. **The coefficient of $x^5$ counts these pairs of faces.**

      Here, we find $x\times x^4$ once, $2x^2\times x^3$ and $x^4\times x$ once: the coefficient is ~1+2+1=4~, as in question 1) a).
   c. We expand the two products:

      $$\begin{align*} r(x)\times q(x) &= (x+2x^2+2x^3+x^4) \\ &-(x^2+2x^3+2x^4+x^5) \\ &+(x^3+2x^4+2x^5+x^6) \\ &= x+x^2+x^3+x^4+x^5+x^6 \end{align*}$$

      $$\begin{align*} d(x)\times q(x) &= (x+x^2+x^3+x^4+x^5+x^6) \\ &-(x^2+x^3+x^4+x^5+x^6+x^7) \\ &+(x^3+x^4+x^5+x^6+x^7+x^8) \\ &= x+x^3+x^4+x^5+x^6+x^8 \end{align*}$$

      **We do recognise ~d(x)~, then ~b(x)~.**
   d. We replace ~b(x)~, then regroup:

      $$\begin{align*} r(x)\times b(x) &= r(x)\times d(x)\times q(x) \\ &= d(x)\times r(x)\times q(x) \\ &= d(x)\times d(x) \end{align*}$$

      The reasoning of question 4) b) holds for every sum and for all dice. The coefficient of $x^s$ in $r(x)\times b(x)$ is the number of ways of getting the sum ~s~ with the Sicherman dice; in $d(x)\times d(x)$, it is the number of ways of getting it with two ordinary dice. **These numbers are equal, so the two sums have the same distribution.** To make his dice, it is enough to move a factor ~q(x)~ from one ordinary die to the other.

5.
   a. With two ordinary dice, only one outcome out of ~36~ gives the sum ~2~. The same must be true here. The numbers are greater than or equal to ~1~, so the sum ~2~ can only be obtained as ~1+1~. The number of ways is the product of the number of faces ~1~ on the first die and that on the second. This product is ~1~, so both numbers are too: **each die has exactly one face ~1~.**
   b. The largest possible sum is obtained when each die shows its largest number. This largest sum is ~12~, and only one outcome gives it. **So the sum of the two largest numbers is ~12~, and each of them appears on only one face**, for the same reason as in the previous question.
   c. If the largest number on the first die is `m`, the largest on the second is `12 - m`. We call "first die" the one whose largest number is the smaller: it is enough to try `m` up to `6`. We compare the ~36~ sums, sorted in increasing order, with those of two ordinary dice:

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
      target = sums(ordinary, ordinary)
      for m in range(2, 7):
          for u in dice(m):
              for v in dice(12 - m):
                  if sums(u, v) == target:
                      print(u, v)
      ```

      The program displays two lines: `[1, 2, 2, 3, 3, 4] [1, 3, 4, 5, 6, 8]`, then `[1, 2, 3, 4, 5, 6] [1, 2, 3, 4, 5, 6]`.

      By questions 5) a) and 5) b), it has tried all the possible pairs. **There are only two pairs: the ordinary dice and the Sicherman dice.**
