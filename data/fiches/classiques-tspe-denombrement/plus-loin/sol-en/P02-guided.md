We count everything, then correct what has been counted too many times, then correct the correction, and so on. The inclusion–exclusion principle says that these corrections end up giving exactly the right number.

1.
   a. In the sum $|A|+|B|$, an element that belongs to only one of the two sets is counted once. An element of $A\cap B$ is counted twice. By subtracting $|A\cap B|$, each element of the union is counted exactly once: **$|A\cup B|=|A|+|B|-|A\cap B|$**.

   b. We apply the formula to the two sets $A\cup B$ and ~C~:

      $$\begin{align*} |A\cup B\cup C| &= |A\cup B|+|C| \\ &-|(A\cup B)\cap C| \end{align*}$$

      The set $(A\cup B)\cap C$ is the union of $A\cap C$ and $B\cap C$. The intersection of these two sets is $A\cap B\cap C$. So:

      $$\begin{align*} |(A\cup B)\cap C| &= |A\cap C|+|B\cap C| \\ &-|A\cap B\cap C| \end{align*}$$

      We substitute, with $|A\cup B|=|A|+|B|-|A\cap B|$. Subtracting the last equality changes its signs:

      $$\begin{align*} |A\cup B\cup C| &= |A|+|B|+|C| \\ &-|A\cap B|-|A\cap C|-|B\cap C| \\ &+|A\cap B\cap C| \end{align*}$$

   c. The number of multiples of ~2~ from ~1~ to $1\,000$ is the integer part of $\dfrac{1\,000}{2}$. We do the same for the others.

      | Multiples of | $2$ | $3$ | $5$ |
      | --- | --- | --- | --- |
      | Number | $500$ | $333$ | $200$ |

      | Multiples of | $6$ | $10$ | $15$ | $30$ |
      | --- | --- | --- | --- | --- |
      | Number | $166$ | $100$ | $66$ | $33$ |

      The formula gives:

      $$\begin{align*} |A\cup B\cup C| &= 500+333+200 \\ &-166-100-66+33 \\ &= 734 \end{align*}$$

      **~734~ integers are multiples of ~2~, of ~3~ or of ~5~.** There remain $1\,000-734=266$: **~266~ integers are not multiples of any of the three.**

2.
   a. The element ~x~ belongs to ~3~ sets, so it is counted ~3~ times in the single sets. It belongs to an intersection of two sets when these two sets are chosen from those ~3~: this makes $\dbinom{3}{2}=3$ intersections. It belongs to only one intersection of three sets, and to no intersection of four sets or more.

      The overall count is ~3-3+1=1~: **~x~ is counted exactly once**.

   b. The element ~x~ belongs to the intersection of ~k~ sets if, and only if, these ~k~ sets are chosen from the ~r~ sets that contain it. So there are $\dbinom{r}{k}$ intersections of ~k~ sets that contain ~x~, and none if ~k>r~. The formula adds these numbers when ~k~ is odd and subtracts them when ~k~ is even. **The overall count is indeed $\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$.**

   c. Changing the presence of ~s~ increases or decreases the number of elements by ~1~. So a subset with an even number of elements is associated with a subset with an odd number of elements, and vice versa.

      Moreover, if we change the presence of ~s~ twice, we return to the subset we started from. The subsets are therefore grouped in pairs, each made of one subset with an even number of elements and one with an odd number of elements. **There are as many subsets with an even number of elements as with an odd number of elements.**

   d. The set ~S~ has $\dbinom{r}{k}$ subsets with ~k~ elements. By question 2) c), the sum of these numbers for even ~k~ is equal to their sum for odd ~k~:

      $$\dbinom{r}{0}+\dbinom{r}{2}+\ldots=\dbinom{r}{1}+\dbinom{r}{3}+\ldots$$

      We move all the terms on the left, except the first, to the right-hand side:

      $$\dbinom{r}{0}=\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$$

      But $\dbinom{r}{0}=1$: **~x~ is counted exactly once**.

      This result is true for each element of the union. An element that is in none of the sets is never counted. **The total is therefore the number of elements of the union: the inclusion–exclusion principle is proved.**

3.
   a. For each of the ~5~ presents, we choose the child who receives it. A distribution is a ~5~-tuple of elements of a set with ~3~ elements: there are **$3^5=243$** of them.

   b. If child ~1~ receives nothing, each present goes to one of the ~2~ others: **$|A_1|=2^5=32$**. If children ~1~ and ~2~ receive nothing, all the presents go to child ~3~: **$|A_1\cap A_2|=1$**. The presents have to be given to someone: **$|A_1\cap A_2\cap A_3|=0$**.

   c. The three children play the same role: the three sets have ~32~ elements each, and the three intersections of two sets have ~1~ each. The number of distributions in which at least one child receives nothing is:

      $$|A_1\cup A_2\cup A_3|=3\times32-3\times1+0=93$$

      The other distributions are suitable: $243-93=150$. **There are ~150~ distributions in which each child receives at least one present.**

   d. There are $4^6=4\,096$ distributions altogether. If ~k~ chosen children receive nothing, each present goes to one of the ~4-k~ others: there are $(4-k)^6$ distributions. These ~k~ children can be chosen in $\dbinom{4}{k}$ ways, that is in ~4~, ~6~, ~4~ and ~1~ ways for ~k~ equal to ~1~, ~2~, ~3~ and ~4~. The number of distributions in which at least one child receives nothing is:

      $$\begin{align*} & 4\times3^6-6\times2^6+4\times1^6-0 \\ &= 2\,916-384+4 \\ &= 2\,536 \end{align*}$$

      Since $4\,096-2\,536=1\,560$, **there are $1\,560$ distributions in which each child receives at least one present**.

4.
   a. The sample space is the set of ~10~-tuples of integers from ~1~ to ~6~. It contains **$6^{10}=60\,466\,176$ outcomes**, which are equally likely because the die is fair and the rolls are independent.

   b. At each roll, there remain ~6-k~ possible faces. **There are $(6-k)^{10}$ outcomes** that contain none of the ~k~ chosen faces.

   c. For each face ~j~, let $B_j$ be the set of outcomes in which face ~j~ does not appear. We want the number of outcomes that are in none of the sets $B_1$, …, $B_6$.

      There are $\dbinom{6}{k}$ ways to choose ~k~ faces, so $\dbinom{6}{k}$ intersections of ~k~ sets, each of which has $(6-k)^{10}$ elements. The coefficients are ~6~, ~15~, ~20~, ~15~, ~6~ and ~1~. By the inclusion–exclusion principle, the number of elements of the union is:

      $$\begin{align*} &6\times5^{10}-15\times4^{10}+20\times3^{10} \\ &-15\times2^{10}+6\times1^{10}-0 \end{align*}$$

      We subtract this number from $6^{10}$:

      $$\begin{align*} &6^{10}-6\times5^{10}+15\times4^{10} \\ &-20\times3^{10}+15\times2^{10}-6 \\ &= 16\,435\,440 \end{align*}$$

      The outcomes are equally likely. The required probability is therefore:

      $$\dfrac{16\,435\,440}{60\,466\,176}\approx0.272$$

      **With ten rolls, there is only about a ~27~% chance of seeing all six faces.**

5.
   a. As in question 4), with ~m~ rolls, the term of rank ~k~ is $\dbinom{6}{k}(6-k)^m$. The term of rank ~0~ is $6^m$, the total number of outcomes.

      ```python
      from math import comb

      def proba(m):
          total = 0
          for k in range(0, 7):
              signe = (-1) ** k
              nombre = comb(6, k) * (6 - k) ** m
              total = total + signe * nombre
          return total / 6 ** m

      m = 6
      while proba(m) <= 0.5:
          m = m + 1
      print(m, proba(m))
      ```

   b. The program displays ~13~ and a probability of about ~0.514~. For ~12~ rolls, the probability is only about ~0.438~. **It takes ~13~ rolls to have more than one chance in two of seeing all six faces.**
