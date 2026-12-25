We count everything, then correct the repetitions, then correct the correction, and so on. We have to prove that these corrections give exactly the right number, then use them.

1. **The formula.** We apply the formula for two sets to $A\cup B$ and ~C~:

   $$\begin{align*} |A\cup B\cup C| &= |A\cup B|+|C| \\ &-|(A\cup B)\cap C| \end{align*}$$

   The set $(A\cup B)\cap C$ is the union of $A\cap C$ and $B\cap C$, whose intersection is $A\cap B\cap C$. So:

   $$\begin{align*} |(A\cup B)\cap C| &= |A\cap C|+|B\cap C| \\ &-|A\cap B\cap C| \end{align*}$$

   We substitute, with $|A\cup B|=|A|+|B|-|A\cap B|$:

   $$\begin{align*} |A\cup B\cup C| &= |A|+|B|+|C| \\ &-|A\cap B|-|A\cap C|-|B\cap C| \\ &+|A\cap B\cap C| \end{align*}$$

   **The integers from ~1~ to $1\,000$.** Let ~A~, ~B~ and ~C~ be the sets of multiples of ~2~, of ~3~ and of ~5~. The number of multiples of ~2~ is the integer part of $\dfrac{1\,000}{2}$, and similarly for the others. We obtain ~500~, ~333~ and ~200~ elements, then ~166~ multiples of ~6~, ~100~ multiples of ~10~, ~66~ multiples of ~15~ and ~33~ multiples of ~30~.

   $$\begin{align*} |A\cup B\cup C| &= 500+333+200 \\ &-166-100-66+33 \\ &= 734 \end{align*}$$

   But $1\,000-734=266$. **~266~ integers are not multiples of any of the three numbers.**

2. **As many even subsets as odd subsets.** Removing or adding ~s~ changes the number of elements by ~1~: a subset with an even number of elements is associated with a subset with an odd number of elements, and vice versa. If we do it again, we return to the subset we started from. The subsets of ~S~ are therefore grouped in pairs, each made of one subset with an even number of elements and one with an odd number of elements. **There are as many of each kind.**

   Since ~S~ has $\dbinom{r}{k}$ subsets with ~k~ elements:

   $$\dbinom{r}{0}+\dbinom{r}{2}+\ldots=\dbinom{r}{1}+\dbinom{r}{3}+\ldots$$

   **The inclusion–exclusion principle.** Let ~x~ be an element of the union, which belongs to exactly ~r~ sets, with $r\geqslant1$. It belongs to the intersection of ~k~ sets if, and only if, these ~k~ sets are chosen from the ~r~ sets that contain it: this makes $\dbinom{r}{k}$ intersections, and none if ~k>r~. The formula adds these numbers if ~k~ is odd, and subtracts them if ~k~ is even. The total count for the element ~x~ is therefore:

   $$\dbinom{r}{1}-\dbinom{r}{2}+\dbinom{r}{3}-\ldots\pm\dbinom{r}{r}$$

   By the previous equality, in which we move all the terms on the left except the first to the right-hand side, this number is equal to $\dbinom{r}{0}=1$. **Each element of the union is counted exactly once**, and an element that is in none of the sets is never counted. The total is therefore the number of elements of the union.

3. **Five presents, three children.** A distribution is a ~5~-tuple: for each present, we choose the child who receives it. There are $3^5=243$ of them altogether. Let $A_i$ be the set of distributions in which child ~i~ receives nothing.

   If one given child receives nothing, each present goes to one of the two others: $2^5=32$ distributions. If two given children receive nothing, everything goes to the third: ~1~ distribution. It is impossible for all three children to receive nothing. So:

   $$|A_1\cup A_2\cup A_3|=3\times32-3\times1+0=93$$

   Since $243-93=150$, **there are ~150~ suitable distributions**.

   **Six presents, four children.** There are $4^6=4\,096$ distributions altogether. We choose ~k~ children who receive nothing in $\dbinom{4}{k}$ ways, and there are then $(4-k)^6$ distributions. The number of distributions in which at least one child receives nothing is:

   $$\begin{align*} & 4\times3^6-6\times2^6+4\times1^6-0 \\ &= 2\,916-384+4 \\ &= 2\,536 \end{align*}$$

   Since $4\,096-2\,536=1\,560$, **there are $1\,560$ suitable distributions**.

4. **Ten rolls.** The sample space is the set of ~10~-tuples of integers from ~1~ to ~6~: it has $6^{10}=60\,466\,176$ outcomes, which are equally likely because the die is fair and the rolls are independent. For each face ~j~, let $B_j$ be the set of outcomes in which face ~j~ does not appear.

   We choose ~k~ faces in $\dbinom{6}{k}$ ways, and $(6-k)^{10}$ outcomes contain none of these faces. By the inclusion–exclusion principle, the number of elements of the union of the sets $B_j$ is:

   $$\begin{align*} &6\times5^{10}-15\times4^{10}+20\times3^{10} \\ &-15\times2^{10}+6\times1^{10}-0 \end{align*}$$

   We subtract this number from $6^{10}$ to obtain the outcomes in which all six faces appear:

   $$\begin{align*} &6^{10}-6\times5^{10}+15\times4^{10} \\ &-20\times3^{10}+15\times2^{10}-6 \\ &= 16\,435\,440 \end{align*}$$

   The required probability is therefore:

   $$\dfrac{16\,435\,440}{60\,466\,176}\approx0.272$$

   **There is about a ~27~% chance of seeing all six faces in ten rolls.**

   **The number of rolls.** For ~m~ rolls, we replace the exponent ~10~ by ~m~. The following program looks for the first suitable ~m~; `comb(6, k)` returns $\dbinom{6}{k}$.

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

   The probability is about ~0.438~ for ~12~ rolls and ~0.514~ for ~13~ rolls. **It takes ~13~ rolls.**
