We calculate what chance alone would give: the rarer a result is by chance, the more convincing it is.

1. We assume that the lady answers at random, and we let ~X~ be the number of correct answers. The same trial, "give an answer for one cup", is repeated ~8~ times. Since the contents are decided by tossing a coin, the answer is correct (success) with probability $\dfrac{1}{2}$ and wrong otherwise, and the trials are independent. ~X~ counts the successes, so ~X~ follows the distribution $\mathcal{B}\left(8\,;\dfrac{1}{2}\right)$:

   $$\begin{align*} P(X=8) &= \dfrac{1}{256}\approx 0.0039 \\ P(X\geqslant 7) &= \dfrac{8+1}{256}=\dfrac{9}{256}\approx 0.0352 \\ P(X\geqslant 6) &= \dfrac{28+8+1}{256}=\dfrac{37}{256}\approx 0.1445 \end{align*}$$

   With ~7~ correct answers, the probability is less than ~0.05~; with ~6~, it is greater than ~0.05~. **At least ~7~ correct answers out of ~8~ are needed.**

2. **With ~8~ cups.** Let ~Y~ be the number of correct answers given by this lady. The same trial is repeated ~8~ times independently, with probability of success ~0.8~: ~Y~ follows the distribution $\mathcal{B}(8\,;0.8)$. We believe her if $Y\geqslant 7$:

   $$\begin{align*} P(Y\geqslant 7) &= 8\times0.8^7\times0.2+0.8^8 \\ &\approx 0.5033 \end{align*}$$

   **With ~20~ cups.** We first need a new threshold. If the lady were answering at random, the number ~S~ of correct answers would follow the distribution $\mathcal{B}\left(20\,;\dfrac{1}{2}\right)$, for the same reasons as in question 1). The calculator gives $P(S\geqslant 14)\approx 0.0577$ and $P(S\geqslant 15)\approx 0.0207$: at least ~15~ correct answers are needed.

   With her talent, the number ~T~ of correct answers follows the distribution $\mathcal{B}(20\,;0.8)$, as with ~8~ cups. The calculator gives $P(T\geqslant 15)\approx 0.8042$.

   **We believe the lady with a probability of about ~0.5033~ with ~8~ cups, and about ~0.8042~ with ~20~ cups.** With ~8~ cups, we miss her talent almost half the time. A longer experiment, just as strict with chance, recognises talent better.

3. There are $\binom{8}{4}=70$ ways to choose ~4~ cups out of ~8~. If the lady answers at random, they are equally likely. This is no longer a binomial distribution: the answers are not independent, since the lady must pick out exactly ~4~ cups.

   **She finds them all.** Only one way works, and it is impossible to do better. The probability is $\dfrac{1}{70}\approx 0.0143$, which is less than ~0.05~: **we believe the lady**.

   **She finds ~3~ out of ~4~.** She has chosen ~3~ of the ~4~ right cups and ~1~ of the ~4~ wrong ones: that makes $\binom{4}{3}\times\binom{4}{1}=16$ ways. The probability of doing as well or better is:

   $$\dfrac{16+1}{70}=\dfrac{17}{70}\approx 0.2429$$

   It is greater than ~0.05~: **we do not believe the lady**. With this design, she cannot afford a single mistake.

4. **No.** The number $\dfrac{1}{70}\approx 0.0143$ was calculated by **assuming** that the lady answers at random. It is the probability of getting everything right given that she answers at random. The journalist is talking about the probability that she answers at random given that she got everything right: he has swapped the two events of a conditional probability, and the experiment does not give that probability.

   He should have written: **"If she were answering at random, she would have only a ~1.4~% chance of getting everything right."**
