A simple model, with two factors drawn at random, predicts a proportion of wrinkled seeds. We compare it with the harvests, remembering that a model that is not rejected is not a model that is proved.

1. On the tree, we write the factor received from the first parent, then the one received from the second.

   ```probtree
   R:1/2
     R:1/2
     r:1/2
   r:1/2
     R:1/2
     r:1/2
   ```

   Each of the four paths has probability $\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$. The seed is wrinkled only if it receives $\text{r}$ twice: **it is wrinkled with probability $\dfrac{1}{4}$**, and round with probability $\dfrac{3}{4}$.

   A round and pure seed has received $\text{R}$ twice, with probability $\dfrac{1}{4}$. So the probability that it is pure, given that it is round, is:

   $$\dfrac{1}{4}\div\dfrac{3}{4}=\dfrac{1}{3}$$

   **On average, one round seed in three is pure.**

2. We repeat the same trial, "observe a seed", $7\,324$ times independently. It has two outcomes: the seed is wrinkled (success) or not. ~X~ counts the successes. So, in the model, ~X~ follows the distribution $\mathcal{B}\left(7\,324\,;\dfrac{1}{4}\right)$. For the other value, we use the distribution $\mathcal{B}(7\,324\,;0.26)$. The software gives:

   | | $0.25$ | $0.26$ |
   | --- | --- | --- |
   | $a$ | $1\,759$ | $1\,831$ |
   | $b$ | $1\,904$ | $1\,978$ |
   | $P(X\leqslant a-1)$ | $0.0248$ | $0.0244$ |
   | $P(X\leqslant a)$ | $0.0265$ | $0.0260$ |
   | $P(X\leqslant b-1)$ | $0.9744$ | $0.9742$ |
   | $P(X\leqslant b)$ | $0.9760$ | $0.9757$ |

   The number $1\,850$ is in $[1\,759\,;1\,904]$: **the harvest is compatible with the probability $\dfrac{1}{4}$**. It is also in $[1\,831\,;1\,978]$: **it is compatible with ~0.26~ too**.

   **So the harvest does not prove that the probability is $\dfrac{1}{4}$**: it does not allow us to choose between these two values. What speaks for $\dfrac{1}{4}$ is that the model explains this value, whereas nothing explains ~0.26~.

3.
   a. A hybrid plant gives a seed of a tall plant with probability $\dfrac{3}{4}$, by question 1). It is classified as pure if its ~10~ seeds all give tall plants. The seeds are independent:

      $$\left(\dfrac{3}{4}\right)^{10}\approx0.0563$$

      **The error occurs with a probability of about ~0.056~**, that is, more than once in ~20~ times.

      With ~m~ seeds, this probability is $0.75^m$. The function $\ln$ is strictly increasing, so:

      $$\begin{align*} 0.75^m\leqslant0.01 &\iff m\ln(0.75)\leqslant\ln(0.01) \\ &\iff m\geqslant\dfrac{\ln(0.01)}{\ln(0.75)} \end{align*}$$

      We divided by $\ln(0.75)$, which is strictly negative because ~0.75<1~: the direction of the inequality changes. And $\dfrac{\ln(0.01)}{\ln(0.75)}\approx16.008$. **At least ~17~ seeds must be sown.**
   b. By question 1), the plant is pure with probability $\dfrac{1}{3}$ and hybrid with probability $\dfrac{2}{3}$. A pure plant gives only tall plants: it is always classified as pure. Let ~C~ be the event "the plant is classified as pure". By the law of total probability:

      $$\begin{align*} P(C) &= \dfrac{1}{3}\times1+\dfrac{2}{3}\times\left(\dfrac{3}{4}\right)^{10} \\ &\approx 0.3709 \end{align*}$$

      **A tall plant is classified as pure with a probability of about ~0.3709~**, and not $\dfrac{1}{3}$.

4.
   a. We repeat the same trial, "test a plant", ~600~ times independently. The success is "the plant is classified as pure". ~Y~ counts the successes: ~Y~ follows the distribution $\mathcal{B}(600\,;0.3709)$.

      $$E(Y)=600\times0.3709=222.54$$

      **On average, Mendel should have expected about ~223~ plants classified as pure, and not ~200~**, because some hybrid plants are wrongly classified as pure. The software gives:

      | $k$ | $P(Y\leqslant k)$ |
      | --- | --- |
      | $198$ | $0.0205$ |
      | $199$ | $0.0251$ |
      | $245$ | $0.9733$ |
      | $246$ | $0.9780$ |

      The interval is $[199\,;246]$. **The value ~201~ is inside it, but only just: we do not reject the model.**
   b. With the probability ~0.3709~:

      $$\begin{align*} &P(199\leqslant Y\leqslant201) \\ &= P(Y\leqslant201)-P(Y\leqslant198) \\ &\approx 0.0370-0.0205 \\ &\approx 0.0165 \end{align*}$$

      With the probability $\dfrac{1}{3}$, we find about ~0.103~, that is, six times as much. **The result is very close to what Mendel expected, and rather far from what he should have observed.** This is what may have surprised Fisher.

      **This single experiment proves nothing**: the value ~201~ is not rejected. Fisher relied on all of Mendel's experiments, whose results seemed to him too close to the theory. Historians have discussed this at length. Mendel's laws themselves have been confirmed since then.
