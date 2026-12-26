A decomposition is not an outcome: some decompositions are produced by more outcomes than others.

1. With dice of three colours, an outcome is a triple of numbers. There are ~6^3=216~ outcomes, equally likely because the dice are fair and independent.

   A decomposition into three different numbers corresponds to ~6~ outcomes (~3~ choices for the first die, then ~2~ for the second). With two equal numbers, it corresponds to ~3~ outcomes (we choose the die that gives the other number). With three equal numbers, to only one outcome.

   | Sum $9$ | Outcomes | Sum $10$ | Outcomes |
   | --- | --- | --- | --- |
   | $1+2+6$ | $6$ | $1+3+6$ | $6$ |
   | $1+3+5$ | $6$ | $1+4+5$ | $6$ |
   | $1+4+4$ | $3$ | $2+2+6$ | $3$ |
   | $2+2+5$ | $3$ | $2+3+5$ | $6$ |
   | $2+3+4$ | $6$ | $2+4+4$ | $3$ |
   | $3+3+3$ | $1$ | $3+3+4$ | $3$ |
   | Total | $25$ | Total | $27$ |

   So **$P(S=9)=\dfrac{25}{216}$** and **$P(S=10)=\dfrac{27}{216}=\dfrac{1}{8}$**. There are equally many decompositions, but they **are not equally likely**: ~3+3+3~ corresponds to only one outcome.

2. We go through all the outcomes and count those whose sum is ~s~.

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

   `total(9)` should give ~25~.

3. If the dice give ~a~, ~b~ and ~c~, the hidden faces show ~7-a~, ~7-b~ and ~7-c~: their sum is ~21-S~. They also give a roll of three fair dice, so ~21-S~ has the same probability distribution as ~S~. Now ~S=11~ when ~21-S=10~, and ~S=12~ when ~21-S=9~. So **$P(S=11)=\dfrac{1}{8}$** and **$P(S=12)=\dfrac{25}{216}$**.

   The expected value of the number on one die is $\dfrac{1+2+3+4+5+6}{6}=3.5$. By linearity, **$E(S)=3\times3.5=10.5$**.

4. ~Y~ is ~1~ with probability $\dfrac{1}{8}$, so $E(Y)=\dfrac{1}{8}$. Since ~Y^2=Y~:

   $$\begin{align*} V(Y) &= E(Y^2)-E(Y)^2 \\ &= \dfrac{1}{8}-\dfrac{1}{64} \\ &= \dfrac{7}{64} \end{align*}$$

   The difference between the two probabilities is $\dfrac{27}{216}-\dfrac{25}{216}=\dfrac{1}{108}$. We want $\dfrac{2\sigma}{\sqrt{n}}<\dfrac{1}{108}$, that is $\sqrt{n}>216\sigma$. Both sides are positive, so this amounts to:

   $$n>216^2\times\dfrac{7}{64}=5103$$

   **At least ~5104~ rolls** are needed. A thousand rolls are not enough: we would have $\dfrac{2\sigma}{\sqrt{1000}}\approx0.021$, more than twice $\dfrac{1}{108}\approx0.009$.
