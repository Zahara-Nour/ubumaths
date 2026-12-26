We count the children up to the first girl: this is the wait for a first success.

1.
   a. Each birth is a trial with two outcomes: a girl (success, with probability $\dfrac{1}{2}$) or a boy. It is repeated identically and independently, and ~X~ is the position of the first girl. **So ~X~ follows the geometric distribution with parameter $\dfrac{1}{2}$**, written $\mathcal{G}\left(\dfrac{1}{2}\right)$.
   b. The event $\{X=k\}$ means: ~k-1~ boys, then a girl.

      $$\begin{align*} P(X=1) &= \dfrac{1}{2} \\ P(X=2) &= \dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4} \\ P(X=3) &= \left(\dfrac{1}{2}\right)^2\times\dfrac{1}{2}=\dfrac{1}{8} \end{align*}$$

      The event $\{X>4\}$ means that the first ~4~ children are boys:

      $$P(X>4)=\left(\dfrac{1}{2}\right)^4=\dfrac{1}{16}$$

      On the chart, each bar is half as tall as the previous one. We stop at ~6~ children, but the bars go on. The percentages are rounded to one decimal place.

      ```barres
      titre: Distribution of X
      axes: number of children ; probability (in %)
      1 = 50 %
      2 = 25 %
      3 = 12.5 %
      4 = 6.3 %
      5 = 3.1 %
      6 = 1.6 %
      valeurs: oui
      ```

2.
   a. The expected value is the reciprocal of the parameter, so $E(X)=2$. **A family has ~2~ children on average.**
   b. Each family has exactly one girl, the last born. The other children are boys, so **~G=X-1~**. Hence $E(G)=E(X)-1=1$: **a family has ~1~ boy on average.**
   c. **No: on average there are as many boys as girls, one girl and one boy per family.** This could be predicted without any calculation: at each birth in the country, there is one chance in two that it is a girl, whatever the rule. The rule decides when a family stops, not the outcome of the births.

3.
   a. For ~1~, ~2~ or ~3~ children, nothing changes compared with question 1) b). The family has ~4~ children when the first three are boys, with probability $\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$.

      | $k$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- |
      | $P(Y=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{8}$ |

      $$\begin{align*} E(Y) &= 1\times\dfrac{1}{2}+2\times\dfrac{1}{4}+3\times\dfrac{1}{8}+4\times\dfrac{1}{8} \\ &= \dfrac{4+4+3+4}{8} \\ &= \dfrac{15}{8} \end{align*}$$

      **A family has $\dfrac{15}{8}=1.875$ children on average.**

   b. A family has no girl if its four children are boys, with probability $\dfrac{1}{16}$. Otherwise, it has one. So $P(F=0)=\dfrac{1}{16}$, $P(F=1)=\dfrac{15}{16}$ and **$E(F)=\dfrac{15}{16}$**.

      For the boys: if ~k~ is ~0~, ~1~, ~2~ or ~3~, the event $\{H=k\}$ means ~k~ boys, then a girl. The event $\{H=4\}$ means four boys.

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(H=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{16}$ | $\dfrac{1}{16}$ |

      $$\begin{align*} E(H) &= 1\times\dfrac{1}{4}+2\times\dfrac{1}{8}+3\times\dfrac{1}{16}+4\times\dfrac{1}{16} \\ &= \dfrac{4+4+3+4}{16} \\ &= \dfrac{15}{16} \end{align*}$$

      **With this rule too, there are on average as many boys as girls.** The sum of the two means does give $E(Y)=\dfrac{15}{8}$ again.

4.
   a. The proportion of girls is $1$ for a girl alone, then $\dfrac{1}{2}$, $\dfrac{1}{3}$, $\dfrac{1}{4}$ when the girl comes after one, two or three boys. It is ~0~ for four boys.

      | proportion | $1$ | $\dfrac{1}{2}$ | $\dfrac{1}{3}$ | $\dfrac{1}{4}$ | $0$ |
      | --- | --- | --- | --- | --- | --- |
      | probability | $\dfrac{1}{2}$ | $\dfrac{1}{4}$ | $\dfrac{1}{8}$ | $\dfrac{1}{16}$ | $\dfrac{1}{16}$ |

      $$\begin{align*} E(R) &= \dfrac{1}{2}+\dfrac{1}{2}\times\dfrac{1}{4}+\dfrac{1}{3}\times\dfrac{1}{8}+\dfrac{1}{4}\times\dfrac{1}{16} \\ &= \dfrac{1}{2}+\dfrac{1}{8}+\dfrac{1}{24}+\dfrac{1}{64} \\ &= \dfrac{131}{192} \end{align*}$$

      **The mean of the proportions is about ~0.68~.**

   b. By question 3) b), girls make up half of the children in the country. **The mean of the proportions, about ~0.68~, is clearly greater than this proportion of ~0.5~.**

      Imagine ~16~ families shared out exactly according to these probabilities. Eight have a girl alone. Only two have four children: together, they have ~7~ boys and ~1~ girl. In total, there are ~30~ children: ~15~ girls and ~15~ boys.

      In the mean of the proportions, every family counts equally, whether it has one child or four. **Families with many boys are few, but they have many children.** The mean of the proportions is not the proportion in the whole population: this may be where the impression that there are more girls comes from.

5.
   a. Out of ~205~ births, there are about ~100~ girls: the probability of a girl is $\dfrac{100}{205}=\dfrac{20}{41}\approx 0.4878$. The number of children follows the geometric distribution with this parameter. Its expected value is $\dfrac{41}{20}=2.05$: **a family has ~2.05~ children on average.**
   b. Each family still has exactly one girl, so on average $2.05-1=1.05$ boys. This makes ~105~ boys for ~100~ girls: **it is the ratio observed at birth. The rule does not change it.**

6.
   a. After the first child, each birth is a trial with two outcomes: a child of the opposite sex to the first (success, with probability $\dfrac{1}{2}$ in both cases) or of the same sex. The births are independent and the family stops at the first success. **So ~W~ follows the geometric distribution with parameter $\dfrac{1}{2}$.**
   b. We have ~Z=1+W~, so $E(Z)=1+E(W)=1+2=3$. Moreover, ~Z>4~ is equivalent to ~W>3~:

      $$P(Z>4)=P(W>3)=\left(\dfrac{1}{2}\right)^3=\dfrac{1}{8}$$

      **With this rule, a family has ~3~ children on average, and one family in eight has more than ~4~.**
