Sharing does not change what we lose or gain on average: it reduces the standard deviation, provided that the risks are independent.

1.
   a. With a single basket, we break all ~12~ eggs or none: $P(C_1=12)=0.1$ and $P(C_1=0)=0.9$. So:

      $$\begin{align*} E(C_1) &= 12\times0.1=1.2 \\ V(C_1) &= 12^2\times0.1-1.2^2 \\ &= 14.4-1.44 \\ &= 12.96 \end{align*}$$

      **The expected value is ~1.2~, the variance ~12.96~ and the standard deviation $\sqrt{12.96}=3.6$.**
   b. Each basket contains $\dfrac{12}{k}$ eggs, so $C_k=\dfrac{12}{k}(T_1+T_2+\ldots+T_k)$. Each $T_i$ is equal to ~1~ with probability ~0.1~ and to ~0~ otherwise: $E(T_i)=0.1$ and $V(T_i)=0.1\times0.9=0.09$. By linearity of expectation:

      $$E(C_k)=\dfrac{12}{k}\times k\times0.1=1.2$$

      The baskets fall independently of one another, so we can add the variances of the $T_i$. Moreover, $V(aX)=a^2V(X)$:

      $$\begin{align*} V(C_k) &= \left(\dfrac{12}{k}\right)^2\times k\times0.09 \\ &= \dfrac{144\times0.09}{k} \\ &= \dfrac{12.96}{k} \end{align*}$$

      **We do obtain $E(C_k)=1.2$ and $V(C_k)=\dfrac{12.96}{k}$.**
   c. We take ~k=2~, then ~k=12~:

      $$\begin{align*} \sqrt{V(C_2)} &= \sqrt{6.48}\approx 2.55 \\ \sqrt{V(C_{12})} &= \sqrt{1.08}\approx 1.04 \end{align*}$$

      **The mean number of broken eggs does not change, but it varies much less around this mean when there are more baskets.**

2.
   a. All the eggs break if all the baskets fall. The baskets are independent, so this probability is ~0.1~ with one basket, $0.1^2=0.01$ with two, and $0.1^{12}=10^{-12}$ with twelve. **Losing everything becomes almost impossible.**
   b. The complementary event is "no basket falls", with probability $0.9^k$. So the probability of breaking at least one egg is $1-0.9^k$: ~0.1~ with one basket, ~0.19~ with two, and about ~0.718~ with twelve.

      **What we gain is almost never losing everything; in exchange, we break a few eggs more often.** Sharing does not remove the small losses: it keeps the big ones away.

3.
   a. ~X~ is equal to ~150~ or ~-50~, with probability $\dfrac{1}{2}$ each:

      $$\begin{align*} E(X) &= \dfrac{150-50}{2}=50 \\ V(X) &= \dfrac{(150-50)^2+(-50-50)^2}{2} \\ &= 10\,000 \end{align*}$$

      **The mean gain is ~50~ €, with a standard deviation of $\sqrt{10\,000}=100$ €.**
   b. $G_n$ is the mean of a sample of size ~n~ from the distribution of ~X~. By linearity, $E(G_n)=\dfrac{1}{n}\times n\times50=50$. The investments are independent, so the variances add up:

      $$V(G_n)=\dfrac{1}{n^2}\times n\times10\,000=\dfrac{10\,000}{n}$$

      **The expected value of $G_n$ is ~50~, its variance $\dfrac{10\,000}{n}$ and its standard deviation $\dfrac{100}{\sqrt{n}}$.** Once again, only the spread decreases.

4.
   a. ~S~ investments earn ~150~ and the other ~n-S~ earn ~-50~:

      $$\begin{align*} G_n &= \dfrac{150S-50(n-S)}{n} \\ &= \dfrac{200S-50n}{n} \\ &= \dfrac{200S}{n}-50 \end{align*}$$

      We lose money when $G_n<0$, that is, $\dfrac{200S}{n}<50$. **This is equivalent to $S<\dfrac{n}{4}$.**
   b. We repeat the same trial, "make an investment", ~n~ times independently, and ~S~ counts the successes, "the investment wins", with probability $\dfrac{1}{2}$. So ~S~ follows the distribution $\mathcal{B}\left(n\,;\dfrac{1}{2}\right)$.

      For ~n=1~, ~n=2~ and ~n=4~, the condition $S<\dfrac{n}{4}$ becomes ~S=0~:

      $$\begin{align*} \dfrac{1}{2} &= 0.5 \\ \left(\dfrac{1}{2}\right)^2 &= 0.25 \\ \left(\dfrac{1}{2}\right)^4 &= 0.0625 \end{align*}$$

      With ~4~ investments of which only one wins, the gain is exactly zero: this is not a loss. For ~n=20~, the condition is ~S<5~, and the calculator gives $P(S\leqslant 4)\approx 0.0059$.

      **The probability of losing money is ~0.5~ with one investment, ~0.25~ with two, ~0.0625~ with four and about ~0.0059~ with twenty.**
   c. If $G_n\leqslant 0$, then $G_n$ differs from its expected value ~50~ by at least ~50~. So $P(G_n\leqslant 0)\leqslant P(|G_n-50|\geqslant 50)$. We apply the Bienaymé-Chebyshev inequality to $G_n$, with expected value ~50~ and variance $\dfrac{10\,000}{n}$, and $\delta=50$:

      $$P(|G_n-50|\geqslant 50)\leqslant\dfrac{10\,000}{n\times50^2}=\dfrac{4}{n}$$

      We have $\dfrac{4}{n}\leqslant 0.05$ when $n\geqslant\dfrac{4}{0.05}=80$. **The inequality guarantees the result from ~80~ investments onwards.** It only gives a sufficient condition: by the previous question, far fewer investments are enough.

5.
   a. The two investments are independent, so the variances add up. Moreover, $V(Y)=3^2=9$ and $V(Z)=4^2=16$:

      $$\begin{align*} v(t) &= t^2V(Y)+(1-t)^2V(Z) \\ &= 9t^2+16(1-2t+t^2) \\ &= 25t^2-32t+16 \end{align*}$$

   b. The function ~v~ is a quadratic polynomial with leading coefficient ~25~, which is positive. It is smallest at:

      $$t=\dfrac{32}{2\times25}=0.64$$

      This value is indeed between ~0~ and ~1~. We calculate the variance:

      $$\begin{align*} v(0.64) &= 25\times0.64^2-32\times0.64+16 \\ &= 10.24-20.48+16 \\ &= 5.76 \end{align*}$$

      **We must put ~64~ % of our money into the first investment and ~36~ % into the second. The standard deviation of the gain is then $\sqrt{5.76}=2.4$.**

      This is less than ~3~: this mixture is less risky than the safer of the two investments, with the same expected value! Adding a little of the riskier investment reduces the risk.

      ```courbe
      x: 0 ; 1
      y: 0 ; 18
      grille: 0.2 ; 2
      axes: x = t ; y = variance
      v(x) = 25*x^2-32*x+16   bleu   nom=v
      taille: grande
      description: The curve of v goes down from 16, at t equal to 0, to a minimum of 5.76, at t equal to 0.64, then goes back up to 9, at t equal to 1.
      ```

6. If $X_1=X_2=\ldots=X_n$, then $G_n=\dfrac{nX_1}{n}=X_1$. **So $V(G_n)=V(X_1)=10\,000$, whatever ~n~ is**: sharing was useless. We could not add the variances, because these variables are not independent.

   **It is independence that protects us, not the number of baskets.** The proverb is right if the baskets are not likely to fall all together.
