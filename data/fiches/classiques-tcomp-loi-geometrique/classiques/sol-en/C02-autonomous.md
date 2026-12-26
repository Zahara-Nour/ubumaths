We count the children up to the first girl: this is the wait for a first success.

1. Each birth is a trial with two outcomes: a girl (success, with probability $\dfrac{1}{2}$) or a boy. It is repeated identically and independently, and ~X~ is the position of the first girl. **So ~X~ follows the geometric distribution with parameter $\dfrac{1}{2}$**: for every integer $k\geqslant 1$, $P(X=k)=\left(\dfrac{1}{2}\right)^{k-1}\times\dfrac{1}{2}=\left(\dfrac{1}{2}\right)^k$. On the chart, the percentages are rounded to one decimal place.

   ```barres
   titre: Distribution of X (first six values)
   axes: number of children ; probability (in %)
   1 = 50 %
   2 = 25 %
   3 = 12.5 %
   4 = 6.3 %
   5 = 3.1 %
   6 = 1.6 %
   valeurs: oui
   ```

   The expected value is the reciprocal of the parameter: $E(X)=2$. Each family has exactly one girl, the last born, and ~X-1~ boys, that is $2-1=1$ boy on average. **The country will not have more girls than boys: on average there are as many of each.**

   Without any calculation: at each birth in the country, there is one chance in two that it is a girl, whatever the rule. The rule decides when a family stops, not the outcome of the births.

2.
   a. A family has no girl if its four children are boys, with probability $\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$. Otherwise, it has one. **So the average number of girls is $\dfrac{15}{16}$.**

      Let ~H~ be the number of boys. If ~k~ is ~0~, ~1~, ~2~ or ~3~, the event $\{H=k\}$ means ~k~ boys, then a girl. The event $\{H=4\}$ means four boys.

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(H=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{16}$ | $\dfrac{1}{16}$ |

      $$\begin{align*} E(H) &= 1\times\dfrac{1}{4}+2\times\dfrac{1}{8}+3\times\dfrac{1}{16}+4\times\dfrac{1}{16} \\ &= \dfrac{4+4+3+4}{16} \\ &= \dfrac{15}{16} \end{align*}$$

      **The average number of boys is also $\dfrac{15}{16}$**: the equality remains.

   b. The proportion of girls is $1$, $\dfrac{1}{2}$, $\dfrac{1}{3}$ or $\dfrac{1}{4}$ when the girl comes after ~0~, ~1~, ~2~ or ~3~ boys, and ~0~ for four boys. The probabilities are those in the table:

      $$\begin{align*} E(R) &= \dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{8}+\dfrac{1}{4}\times\dfrac{1}{16} \\ &= \dfrac{1}{2}+\dfrac{1}{8}+\dfrac{1}{24}+\dfrac{1}{64} \\ &= \dfrac{131}{192} \end{align*}$$

      **The mean of the proportions is about ~0.68~, whereas girls make up half of the children in the country**, by question 2) a).

      In the mean of the proportions, every family counts equally, whether it has one child or four. Yet families with many boys are few, but they have many children. **The mean of the proportions is not the proportion in the whole population.**

3. Out of ~205~ births, there are about ~100~ girls: the probability of a girl is $\dfrac{100}{205}=\dfrac{20}{41}$. The number of children follows the geometric distribution with this parameter, whose expected value is $\dfrac{41}{20}=2.05$. Each family has exactly one girl, so $2.05-1=1.05$ boys on average.

   **A family has ~2.05~ children on average, including ~1.05~ boys.** This makes ~105~ boys for ~100~ girls: the rule does not change the ratio observed at birth.

4. Let ~W~ be the number of children born after the first one. Each of these births is a trial with two outcomes: a child of the opposite sex to the first (success, with probability $\dfrac{1}{2}$ in both cases) or of the same sex. The births are independent and the family stops at the first success: ~W~ follows the geometric distribution with parameter $\dfrac{1}{2}$.

   The family has ~1+W~ children, that is $1+2=3$ children on average. It has more than ~4~ when ~W>3~:

   $$P(W>3)=\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$$

   **With this rule, a family has ~3~ children on average, and one family in eight has more than ~4~.**
