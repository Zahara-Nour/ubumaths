We act as if the people had been drawn at random, and we check whether the observed value is one of the usual results of such a draw.

1. We repeat the same trial, "choose a person at random", ~870~ times. It has two outcomes: the person is Mexican-American (success, with probability ~0.791~) or not. There are so many inhabitants that removing a few people hardly changes the proportions. So we act as if the draws were identical and independent. ~X~ counts the successes: **~X~ follows the distribution $\mathcal{B}(870\,;0.791)$**.

   $$E(X)=870\times0.791=688.17$$

   $$\sigma(X)=\sqrt{870\times0.791\times0.209}\approx11.99$$

   On average, we expect about ~688~ Mexican-American people. The difference is ~688.17-339=349.17~, and:

   $$\dfrac{349.17}{\sigma(X)}\approx29.1$$

   **The value ~339~ is about ~29.1~ standard deviations below the expected value.** The calculator gives:

   | $k$ | $P(X\leqslant k)$ |
   | --- | --- |
   | $663$ | $0.0210$ |
   | $664$ | $0.0255$ |
   | $710$ | $0.9702$ |
   | $711$ | $0.9756$ |

   The interval is $[664\,;711]$, and ~339~ is outside it. **We reject the model of a random draw.**

2. Let ~Y~ be the number of Mexican-American people in a jury of ~12~ people chosen at random. For the same reasons, ~Y~ follows the distribution $\mathcal{B}(12\,;0.791)$. The calculator gives:

   | $k$ | $P(Y\leqslant k)$ |
   | --- | --- |
   | $6$ | $0.0239$ |
   | $7$ | $0.0851$ |
   | $11$ | $0.940$ |
   | $12$ | $1$ |

   The interval is $[7\,;12]$. **We reject the model if the jury has at most ~6~ Mexican-American people.** We do not reject it if there are ~7~ out of ~12~, even though ~58~% seems far from ~79.1~%.

   Among ~870~ people, a proportion of ~58~% represents about ~505~ people. But ~505~ is outside $[664\,;711]$: **we would reject the model**. So the same percentage is much more surprising for a large number of people than for a small one.

3. The software gives:

   | | $p=0.5$ | $p=0.43$ | $p=0.42$ |
   | --- | --- | --- | --- |
   | $a$ | $406$ | $346$ | $337$ |
   | $b$ | $464$ | $403$ | $394$ |
   | $P(X\leqslant a-1)$ | $0.0227$ | $0.0248$ | $0.0232$ |
   | $P(X\leqslant a)$ | $0.0266$ | $0.0291$ | $0.0273$ |
   | $P(X\leqslant b-1)$ | $0.9734$ | $0.9739$ | $0.9729$ |
   | $P(X\leqslant b)$ | $0.9773$ | $0.9777$ | $0.9769$ |

   The number ~339~ is outside $[406\,;464]$ and $[346\,;403]$: we reject the model for ~p=0.5~ and for ~p=0.43~. It is in $[337\,;394]$: we do not reject it for ~p=0.42~. When ~p~ increases, the interval shifts towards the large numbers and moves away from ~339~.

   **The largest value, to the nearest hundredth, is ~p=0.42~.** So, for chance to explain the value ~339~, Mexican-American people would have to be at most about ~42~% of the eligible people, although they are ~79.1~% of the inhabitants.

4. **The calculations rule out a random draw from the population**, and even a draw among the eligible people if their proportion ~p~ is greater than about ~0.42~. **They do not say why the difference exists, who is responsible for it, or with what intention.** The Court ruled that it was up to the State to explain this difference.
