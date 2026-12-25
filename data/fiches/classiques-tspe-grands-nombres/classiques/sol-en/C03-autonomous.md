We write each total as a sum of independent variables: the expected values and the variances add up.

1. We number the baskets. Let $T_i$ be the random variable equal to ~1~ if basket number ~i~ falls, and ~0~ otherwise. Then $E(T_i)=0.1$ and $V(T_i)=0.1\times0.9=0.09$. Each basket contains $\dfrac{12}{k}$ eggs, so the number of broken eggs is $C_k=\dfrac{12}{k}(T_1+T_2+\ldots+T_k)$.

   By linearity of expectation, $E(C_k)=\dfrac{12}{k}\times k\times0.1=1.2$. The baskets are independent, so we can add the variances:

   $$V(C_k)=\left(\dfrac{12}{k}\right)^2\times k\times0.09=\dfrac{12.96}{k}$$

   **The expected value is ~1.2~ whatever ~k~ is, and the standard deviation is $\sqrt{\dfrac{12.96}{k}}=\dfrac{3.6}{\sqrt{k}}$.**

   All the eggs break if all ~k~ baskets fall. No egg breaks if no basket falls. The baskets are independent: **the probability of breaking everything is $0.1^k$, and that of breaking at least one egg is $1-0.9^k$.**

   | baskets | standard deviation | all broken | at least one |
   | --- | --- | --- | --- |
   | $1$ | $3.6$ | $0.1$ | $0.1$ |
   | $12$ | $\approx 1.04$ | $10^{-12}$ | $\approx 0.718$ |

   **With ~12~ baskets, losing everything becomes almost impossible, but we break a few eggs much more often. On average, we still break just as many.** Sharing does not remove the small losses: it keeps the big ones away.

2.
   a. Let ~X~ be the gain when we put the whole amount into a single investment. It is equal to ~150~ or ~-50~ with probability $\dfrac{1}{2}$ each:

      $$\begin{align*} E(X) &= \dfrac{150-50}{2}=50 \\ V(X) &= \dfrac{(150-50)^2+(-50-50)^2}{2} \\ &= 10\,000 \end{align*}$$

      The total gain $G_n$ is the mean $\dfrac{X_1+X_2+\ldots+X_n}{n}$ of a sample of size ~n~ from the distribution of ~X~. So $E(G_n)=50$ and, by independence, $V(G_n)=\dfrac{10\,000}{n}$.

      **The expected value of $G_n$ is ~50~ € and its standard deviation $\dfrac{100}{\sqrt{n}}$ €.**
   b. If $G_n\leqslant 0$, then $|G_n-50|\geqslant 50$. We apply the Bienaymé-Chebyshev inequality to $G_n$, with expected value ~50~ and variance $\dfrac{10\,000}{n}$, and $\delta=50$:

      $$\begin{align*} P(G_n\leqslant 0) &\leqslant P(|G_n-50|\geqslant 50) \\ &\leqslant \dfrac{10\,000}{n\times50^2} \\ &\leqslant \dfrac{4}{n} \end{align*}$$

      Now $\dfrac{4}{n}\leqslant 0.05$ when $n\geqslant 80$. **With ~80~ investments, we can be sure that $P(G_n\leqslant 0)\leqslant 0.05$.** The inequality is not precise: the number ~S~ of winning investments follows the distribution $\mathcal{B}\left(n\,;\dfrac{1}{2}\right)$ and $G_n=\dfrac{200S}{n}-50$. For ~n=20~, the calculator already gives $P(G_{20}\leqslant 0)=P(S\leqslant 5)\approx 0.0207$.
   c. If all the investments win or lose together, we have $X_1=X_2=\ldots=X_n$, so $G_n=X_1$. **The standard deviation is still ~100~ €, whatever ~n~ is**: sharing is no longer of any use. It is independence that protects us, not the number of investments.

3. Let ~Y~ and ~Z~ be the two gains, with standard deviations ~3~ and ~4~. We put a share ~t~ of our money into the first investment and ~1-t~ into the second, with $0\leqslant t\leqslant 1$. The expected value of the gain $tY+(1-t)Z$ does not depend on ~t~. The investments are independent, so its variance ~v(t)~ is:

   $$\begin{align*} v(t) &= t^2\times9+(1-t)^2\times16 \\ &= 25t^2-32t+16 \end{align*}$$

   This is a quadratic polynomial with a positive leading coefficient. It is smallest at $t=\dfrac{32}{50}=0.64$, which is indeed between ~0~ and ~1~:

   $$\begin{align*} v(0.64) &= 10.24-20.48+16 \\ &= 5.76 \end{align*}$$

   The standard deviation is the square root of the variance, so it is smallest at the same time. **We must put ~64~ % into the investment with standard deviation ~3~ and ~36~ % into the other. The standard deviation of the gain is then $\sqrt{5.76}=2.4$.**

   This is less than ~3~: this mixture is less risky than the safer of the two investments, with the same expected value.

   ```courbe
   x: 0 ; 1
   y: 0 ; 18
   grille: 0.2 ; 2
   axes: x = t ; y = variance
   v(x) = 25*x^2-32*x+16   bleu   nom=v
   taille: grande
   description: The curve of v goes down from 16, at t equal to 0, to a minimum of 5.76, at t equal to 0.64, then goes back up to 9, at t equal to 1.
   ```
