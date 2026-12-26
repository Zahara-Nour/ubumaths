We calculate what chance alone would give: the rarer a result is by chance, the more convincing it is.

1.
   a. We repeat the same trial, "give an answer for one cup", ~8~ times. Since the contents are decided by tossing a coin, the answer is correct with probability $\dfrac{1}{2}$, whatever it is. So each trial has two outcomes: a correct answer (success, with probability $\dfrac{1}{2}$) or a wrong one. The coin tosses are independent, so the trials are too. ~X~ counts the successes: **~X~ follows the distribution $\mathcal{B}\left(8\,;\dfrac{1}{2}\right)$**.
   b. For every integer ~k~ from ~0~ to ~8~, $P(X=k)=\binom{8}{k}\left(\dfrac{1}{2}\right)^8=\dfrac{1}{256}\binom{8}{k}$. So:

      $$\begin{align*} P(X=8) &= \dfrac{1}{256}\approx 0.0039 \\ P(X\geqslant 7) &= \dfrac{8+1}{256}=\dfrac{9}{256}\approx 0.0352 \\ P(X\geqslant 6) &= \dfrac{28+8+1}{256}=\dfrac{37}{256}\approx 0.1445 \end{align*}$$

   c. With ~7~ correct answers, chance would do as well or better with a probability of about ~3.5~%, which is less than ~5~%: we believe the lady. With ~6~ correct answers, this probability is about ~14.5~%: we do not believe her. **At least ~7~ correct answers out of ~8~ are needed.**

2.
   a. Let ~Y~ be the number of correct answers given by this lady. The same trial is repeated ~8~ times independently, with probability of success ~0.8~: ~Y~ follows the distribution $\mathcal{B}(8\,;0.8)$. We believe the lady if $Y\geqslant 7$:

      $$\begin{align*} P(Y\geqslant 7) &= 8\times0.8^7\times0.2+0.8^8 \\ &\approx 0.5033 \end{align*}$$

      **We believe the lady with a probability of about ~0.5033~.** She has a real talent, and yet the experiment misses it almost half the time: ~8~ cups are too few.
   b. As in question 1) a), ~S~ follows the distribution $\mathcal{B}\left(20\,;\dfrac{1}{2}\right)$. The calculator gives $P(S\geqslant 14)\approx 0.0577$ and $P(S\geqslant 15)\approx 0.0207$. The first probability is greater than ~0.05~, the second is not. **At least ~15~ correct answers out of ~20~ are needed.**
   c. Let ~T~ be the number of correct answers given by the lady who has this talent. As in question 2) a), ~T~ follows the distribution $\mathcal{B}(20\,;0.8)$. The calculator gives $P(T\geqslant 15)\approx 0.8042$.

      **We now believe the lady about ~80~% of the time, instead of ~50~%.** The rule is just as strict with chance, but a longer experiment recognises talent better.

3.
   a. In a binomial distribution, the trials are independent. Here, there are ~4~ cups of each kind and the lady picks out ~4~. If we know that ~7~ cups are correctly classified, **the eighth must be too**. The trials are not independent: these are not repeated Bernoulli trials.
   b. Picking out ~4~ cups from ~8~ means choosing a combination:

      $$\binom{8}{4}=\dfrac{8\times7\times6\times5}{4\times3\times2\times1}=70$$

      **There are ~70~ ways.** If the lady answers at random, they are equally likely, and only one is entirely correct. **The probability is $\dfrac{1}{70}\approx 0.0143$.**
   c. We must choose ~3~ of the ~4~ right cups, and ~1~ of the ~4~ wrong ones: that makes $\binom{4}{3}\times\binom{4}{1}=4\times4=16$ ways. **The probability is $\dfrac{16}{70}\approx 0.2286$.**

      To apply the rule, we need the probability of doing **as well or better**, that is, of having ~3~ or ~4~ right cups:

      $$\dfrac{16+1}{70}=\dfrac{17}{70}\approx 0.2429$$

      It is much greater than ~0.05~: **we do not believe the lady**. One cup wrongly chosen also leaves out a right one: that makes two cups wrongly classified. With this design, the lady cannot afford a single mistake.

4. If there are ~m~ cups of each kind, a person who answers at random gets everything right with probability $\dfrac{1}{\binom{2m}{m}}$. We try the small values:

   | cups | possible choices | all correct by chance |
   | --- | --- | --- |
   | $2$ | $2$ | $0.5$ |
   | $4$ | $6$ | $\dfrac{1}{6}\approx 0.1667$ |
   | $6$ | $20$ | $\dfrac{1}{20}=0.05$ |

   With ~2~ or ~4~ cups, the probability is greater than ~5~%. With ~6~ cups, it is exactly ~5~%, which the rule accepts. **At least ~6~ cups are needed**, ~3~ of each kind, and this is right on the threshold.

5. The number $\dfrac{1}{70}\approx 0.0143$ was calculated by **assuming** that the lady answers at random. It is the probability of getting everything right given that she answers at random. The journalist is talking about the probability that she answers at random given that she got everything right: he has swapped the two events of a conditional probability. The experiment does not give that probability.

   **Correct sentence: "If she were answering at random, she would have only a ~1.4~% chance of getting everything right."** We decide to believe her because chance would be a poor explanation of this result, but it is not a proof.
