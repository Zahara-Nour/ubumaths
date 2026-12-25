A decomposition is not an outcome: some decompositions are produced by more outcomes than others.

1.
   a. We write the numbers in increasing order so as not to forget any: ~1+2+6~; ~1+3+5~; ~1+4+4~; ~2+2+5~; ~2+3+4~; ~3+3+3~. There are **~6~ ways**.
   b. Similarly: ~1+3+6~; ~1+4+5~; ~2+2+6~; ~2+3+5~; ~2+4+4~; ~3+3+4~. There are also **~6~ ways**.

2.
   a. Each die gives ~6~ results, so there are ~6^3=216~ outcomes. The dice are fair and independent: each triple has probability $\left(\dfrac{1}{6}\right)^3=\dfrac{1}{216}$. The outcomes are **equally likely**.
   b. For ~1+2+6~, there are ~3~ choices for the red die, then ~2~ for the green die, and the last number goes to the blue die: **~6~ outcomes**. For ~1+4+4~, we only have to choose the die that gives ~1~: **~3~ outcomes**. For ~3+3+3~, all three dice give ~3~: **only one outcome**.
   c. We count the outcomes of each decomposition.

      | Sum $9$ | Outcomes | Sum $10$ | Outcomes |
      | --- | --- | --- | --- |
      | $1+2+6$ | $6$ | $1+3+6$ | $6$ |
      | $1+3+5$ | $6$ | $1+4+5$ | $6$ |
      | $1+4+4$ | $3$ | $2+2+6$ | $3$ |
      | $2+2+5$ | $3$ | $2+3+5$ | $6$ |
      | $2+3+4$ | $6$ | $2+4+4$ | $3$ |
      | $3+3+3$ | $1$ | $3+3+4$ | $3$ |
      | Total | $25$ | Total | $27$ |

      The outcomes are equally likely, so **$P(S=9)=\dfrac{25}{216}$** and **$P(S=10)=\dfrac{27}{216}=\dfrac{1}{8}$**.

      There are equally many decompositions, but they **are not equally likely**: ~3+3+3~ corresponds to only one outcome, whereas all the decompositions of ~10~ have at least ~3~.

3. We test whether the sum of the three numbers is ~s~.

   ```python
   def total(s):
       t = 0
       for a in range(1, 7):
           for b in range(1, 7):
               for c in range(1, 7):
                   if a + b + c == s:
                       t = t + 1
       return t
   ```

   `total(9)` should return ~25~ and `total(10)` should return ~27~.

4.
   a. The hidden faces show the numbers ~7-a~, ~7-b~ and ~7-c~. Their sum is ~21-(a+b+c)~, that is **~21-S~**.
   b. The hidden faces also give a roll of three fair dice: so ~21-S~ has the same probability distribution as ~S~. Now ~S=11~ when ~21-S=10~, and ~S=12~ when ~21-S=9~. So **$P(S=11)=\dfrac{27}{216}=\dfrac{1}{8}$** and **$P(S=12)=\dfrac{25}{216}$**.
   c. For one die, the expected value is:

      $$\dfrac{1+2+3+4+5+6}{6}=\dfrac{21}{6}=3.5$$

      ~S~ is the sum of the three numbers. By linearity of the expected value, **$E(S)=3\times3.5=10.5$**. This is indeed halfway between ~10~ and ~11~.

5.
   a. The difference is $\dfrac{27}{216}-\dfrac{25}{216}=\dfrac{1}{108}$, about ~0.009~: **less than ~1~%**.

      $E(Y)=1\times\dfrac{1}{8}+0\times\dfrac{7}{8}=\dfrac{1}{8}$. Since ~Y^2=Y~, we also have $E(Y^2)=\dfrac{1}{8}$, so:

      $$\begin{align*} V(Y) &= E(Y^2)-E(Y)^2 \\ &= \dfrac{1}{8}-\dfrac{1}{64} \\ &= \dfrac{7}{64} \end{align*}$$

   b. $\sigma=\sqrt{\dfrac{7}{64}}=\dfrac{\sqrt{7}}{8}$. For ~n=1000~:

      $$\dfrac{2\sigma}{\sqrt{1000}}\approx0.021$$

      This is more than twice the difference $\dfrac{1}{108}\approx0.009$. **A thousand rolls are not enough**: the variations due to chance can hide the difference.

   c. We look for the integers ~n~ such that $\dfrac{2\sigma}{\sqrt{n}}<\dfrac{1}{108}$, that is $\sqrt{n}>216\sigma$. Both sides are positive, so this amounts to:

      $$n>216^2\times\dfrac{7}{64}=5103$$

      **At least ~5104~ rolls** are needed. The gamblers who noticed the difference had played a great deal!
