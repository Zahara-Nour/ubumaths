A simple model, with two factors drawn at random, predicts a proportion of wrinkled seeds. We compare it with the harvests, remembering that a model that is not rejected is not a model that is proved.

1.
   a. On the tree, we write the factor received from the first parent, then the one received from the second.

      ```probtree
      R:1/2
        R:1/2
        r:1/2
      r:1/2
        R:1/2
        r:1/2
      ```

      The seed is wrinkled only if it receives $\text{r}$ twice:

      $$\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{4}$$

      **A seed is wrinkled with probability $\dfrac{1}{4}$**, and round with probability $\dfrac{3}{4}$. The model explains why the wrinkled seeds reappear: the factor $\text{r}$ was present, but it could not be seen.
   b. A round and pure seed has received $\text{R}$ twice, with probability $\dfrac{1}{4}$. So the probability that it is pure, given that it is round, is:

      $$\dfrac{1}{4}\div\dfrac{3}{4}=\dfrac{1}{3}$$

      **On average, one round seed in three is pure.** The other two are hybrid.

2.
   a. We repeat the same trial, "observe a seed", $7\,324$ times independently. It has two outcomes: the seed is wrinkled (success, with probability $\dfrac{1}{4}$) or not. ~X~ counts the successes: **~X~ follows the distribution $\mathcal{B}\left(7\,324\,;\dfrac{1}{4}\right)$**.

      $$E(X)=7\,324\times\dfrac{1}{4}=1\,831$$

      $$\sigma(X)=\sqrt{7\,324\times\dfrac{1}{4}\times\dfrac{3}{4}}\approx37.06$$

      On average, we expect $1\,831$ wrinkled seeds. Mendel counted ~19~ more, a difference of about half a standard deviation.
   b. The software gives:

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $1\,758$ | $0.0248$ |
      | $1\,759$ | $0.0265$ |
      | $1\,903$ | $0.9744$ |
      | $1\,904$ | $0.9760$ |

      The interval is $[1\,759\,;1\,904]$, with a probability of about ~0.951~, and $1\,850$ is inside it. **We do not reject the model: the harvest is compatible with the probability $\dfrac{1}{4}$.**

3.
   a. The software gives:

      | | $0.24$ | $0.26$ | $0.27$ |
      | --- | --- | --- | --- |
      | $a$ | $1\,686$ | $1\,831$ | $1\,903$ |
      | $b$ | $1\,830$ | $1\,978$ | $2\,052$ |
      | $P(X\leqslant a-1)$ | $0.0236$ | $0.0244$ | $0.0239$ |
      | $P(X\leqslant a)$ | $0.0252$ | $0.0260$ | $0.0254$ |
      | $P(X\leqslant b-1)$ | $0.9748$ | $0.9742$ | $0.9740$ |
      | $P(X\leqslant b)$ | $0.9763$ | $0.9757$ | $0.9755$ |

      The number $1\,850$ is outside $[1\,686\,;1\,830]$ and $[1\,903\,;2\,052]$: we reject ~0.24~ and ~0.27~. But it is in $[1\,831\,;1\,978]$: we do not reject ~0.26~. **The harvest alone does not allow us to choose between ~0.25~ and ~0.26~.**
   b. There are $6\,022+2\,001=8\,023$ seeds, which we assume to be independent. ~Z~ counts the green seeds, so ~Z~ follows the distribution $\mathcal{B}\left(8\,023\,;\dfrac{1}{4}\right)$. We have $E(Z)=2\,005.75$ and $\sigma(Z)\approx38.79$. The software gives:

      | $k$ | $P(Z\leqslant k)$ |
      | --- | --- |
      | $1\,929$ | $0.0243$ |
      | $1\,930$ | $0.0258$ |
      | $2\,081$ | $0.9742$ |
      | $2\,082$ | $0.9757$ |

      The interval is $[1\,930\,;2\,082]$, and $2\,001$ is inside it: **we do not reject the model**.

      This is still not a proof. But the value $\dfrac{1}{4}$ was not chosen to fit the wrinkled seeds: it comes from an explanation. **This explanation predicted another result, and the observation agrees with it.** On the other hand, nothing explains the value ~0.26~.

4.
   a. The plant is classified as pure if its ~10~ seeds all give tall plants. For a hybrid plant, the seeds are independent:

      $$\left(\dfrac{3}{4}\right)^{10}\approx0.0563$$

      **A hybrid plant is wrongly classified as pure with a probability of about ~0.056~**, that is, more than once in ~20~ times.
   b. With ~m~ seeds, the probability of error is $0.75^m$. The function $\ln$ is strictly increasing, so:

      $$\begin{align*} 0.75^m\leqslant0.01 &\iff m\ln(0.75)\leqslant\ln(0.01) \\ &\iff m\geqslant\dfrac{\ln(0.01)}{\ln(0.75)} \end{align*}$$

      We divided by $\ln(0.75)$, which is strictly negative because ~0.75<1~: the direction of the inequality changes. And $\dfrac{\ln(0.01)}{\ln(0.75)}\approx16.008$. **At least ~17~ seeds must be sown.** With ~16~ seeds, the probability of error is still just above ~1~%, about ~0.01002~.
   c. Let ~A~ be the event "the plant is pure" and ~C~ the event "the plant is classified as pure". A pure plant is always classified as pure. By the law of total probability:

      $$\begin{align*} P(C) &= P(A)\times1+P(\overline{A})\times\left(\dfrac{3}{4}\right)^{10} \\ &= \dfrac{1}{3}\times1+\dfrac{2}{3}\times\left(\dfrac{3}{4}\right)^{10} \\ &\approx 0.3709 \end{align*}$$

      **A tall plant is classified as pure with a probability of about ~0.3709~**, and not $\dfrac{1}{3}$.

5.
   a. Some hybrid plants are wrongly classified as pure. **So the number of plants classified as pure must exceed, on average, one third of the plants.** We repeat the same trial, "test a plant", ~600~ times independently. The success is "the plant is classified as pure". ~Y~ counts the successes: ~Y~ follows the distribution $\mathcal{B}(600\,;0.3709)$.

      $$E(Y)=600\times0.3709=222.54$$

      $$\sigma(Y)=\sqrt{600\times0.3709\times0.6291}\approx11.83$$

      **On average, Mendel should have expected about ~223~ plants classified as pure, and not ~200~.**
   b. The software gives:

      | $k$ | $P(Y\leqslant k)$ |
      | --- | --- |
      | $198$ | $0.0205$ |
      | $199$ | $0.0251$ |
      | $245$ | $0.9733$ |
      | $246$ | $0.9780$ |

      The interval is $[199\,;246]$. **The value ~201~ is inside it, but only just: we do not reject the model.** Indeed, $P(Y\leqslant201)\approx0.037$.
   c. With the probability ~0.3709~:

      $$\begin{align*} &P(199\leqslant Y\leqslant201) \\ &= P(Y\leqslant201)-P(Y\leqslant198) \\ &\approx 0.0370-0.0205 \\ &\approx 0.0165 \end{align*}$$

      With the probability $\dfrac{1}{3}$, we find about ~0.103~, that is, six times as much. **The result is very close to what Mendel expected, and rather far from what he should have observed.** This is what may have surprised Fisher.

      **This single experiment proves nothing**: the value ~201~ is not rejected. Fisher relied on all of Mendel's experiments, whose results seemed to him too close to the theory. Historians have discussed this at length. Mendel's laws themselves have been confirmed since then.
