We act as if the people had been drawn at random, and we check whether the observed value is one of the usual results of such a draw.

1.
   a. We repeat the same trial, "choose a person at random", ~870~ times. It has two outcomes: the person is Mexican-American (success, with probability ~0.791~) or not. There are so many inhabitants that removing a few people hardly changes the proportions. So we act as if the draws were identical and independent (drawing with replacement). ~X~ counts the successes: **~X~ follows the distribution $\mathcal{B}(870\,;0.791)$**.
   b. We calculate:

      $$E(X)=870\times0.791=688.17$$

      $$\sigma(X)=\sqrt{870\times0.791\times0.209}\approx11.99$$

      **If we drew many groups of ~870~ people at random, they would contain about ~688~ Mexican-American people on average.**
   c. The observed frequency is $\dfrac{339}{870}\approx0.390$, that is, about ~39~%, instead of ~79.1~%. The difference from the expected value is ~688.17-339=349.17~, and:

      $$\dfrac{349.17}{\sigma(X)}\approx29.1$$

      **The value ~339~ is about ~29.1~ standard deviations below the expected value.** This is a huge difference.

2.
   a. The calculator gives:

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $663$ | $0.0210$ |
      | $664$ | $0.0255$ |
      | $710$ | $0.9702$ |
      | $711$ | $0.9756$ |

      So ~a=664~ and ~b=711~: a random draw gives between ~664~ and ~711~ Mexican-American people with a probability of about ~0.955~. But ~339~ is outside this interval. **We reject the model of a random draw.**
   b. With the new values, we read:

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $647$ | $0.00046$ |
      | $648$ | $0.00061$ |
      | $726$ | $0.99948$ |
      | $727$ | $0.99962$ |

      The interval is $[648\,;727]$. It is a little wider, but ~339~ is still very far away. **The decision is the same**, with a much smaller risk of error.

3.
   a. **No.** The event $\{X=0\}$ is contained in $\{X\leqslant339\}$, and its probability is not zero:

      $$P(X=0)=0.209^{870}>0$$

      So $P(X\leqslant339)>0$. The calculator displays ~0~ because this number is too small for it.
   b. We have $0.791=\dfrac{791}{1000}$ and $0.209=\dfrac{209}{1000}$. The formula of the binomial distribution gives, for every ~k~ from ~0~ to ~870~:

      $$P(X=k)=\binom{870}{k}\dfrac{791^k\times209^{870-k}}{1000^{870}}$$

      Indeed, the two powers of ~1000~ have exponents ~k~ and ~870-k~, whose sum is ~870~. The loop adds the numerators for ~k~ from ~0~ to ~339~. **So we obtain $P(X\leqslant339)=\dfrac{N}{1000^{870}}$.**
   c. The `while` loop increases ~m~ as long as $N\times10^{m+1}\leqslant1000^{870}$. **So the program displays the largest integer ~m~ such that $N\times10^m\leqslant1000^{870}$.** We divide this inequality by $1000^{870}\times10^m$:

      $$\dfrac{N}{1000^{870}}\leqslant\dfrac{1}{10^m}$$

      For ~m=144~, we obtain **$P(X\leqslant339)\leqslant10^{-144}$**. And $10^{-144}<10^{-140}$: **what the Court wrote is correct**. The event is not impossible, but we do not expect to observe it one day.

4.
   a. We have $E(Y)=12\times0.791=9.492$: a jury drawn at random has about ~9.5~ Mexican-American people on average. The calculator gives:

      | $k$ | $P(Y\leqslant k)$ |
      | --- | --- |
      | $6$ | $0.0239$ |
      | $7$ | $0.0851$ |
      | $11$ | $0.940$ |
      | $12$ | $1$ |

      **The interval is $[7\,;12]$.**

      ```barres
      titre: Distribution of Y for a jury of 12 people
      axes: Mexican-American people ; probability (in %)
      4 = 0.1 %
      5 = 0.4 %
      6 = 1.9 %
      7 = 6.1 %
      8 = 14.5 %
      9 = 24.3 %
      10 = 27.6 %
      11 = 19.0 %
      12 = 6.0 %
      valeurs: oui
      description: The highest bar is that of 10, with 27.6 %. The bars decrease quickly towards the left, and the sum of the probabilities up to 6 is about 2.4 %. The values from 0 to 3, whose probability is almost zero, are not drawn.
      ```

   b. The number ~7~ is in the interval: **with ~7~ people out of ~12~, we do not reject the model**. Yet ~7~ out of ~12~ is only about ~58~%, far from ~79.1~%. The number ~5~ is outside the interval: **with ~5~ people out of ~12~, we reject the model**. Indeed, $P(Y\leqslant5)\approx0.0051$: this happens about once in ~200~ times.
   c. The people are chosen at random, so we use the distributions $\mathcal{B}(5\,;0.791)$, $\mathcal{B}(10\,;0.791)$ and $\mathcal{B}(20\,;0.791)$. The calculator gives:

      | At most | Probability |
      | --- | --- |
      | $2$ out of $5$ | $0.065$ |
      | $4$ out of $10$ | $0.0080$ |
      | $8$ out of $20$ | $0.00016$ |

      **The same percentage is more and more surprising as the number of people increases.** With ~870~ people, a proportion of ~39~% can no longer be explained by the chance of the draw.

5.
   a. For ~p=0.65~:

      $$E(X)=870\times0.65=565.5$$

      $$\sigma(X)=\sqrt{870\times0.65\times0.35}\approx14.07$$

      The difference is ~565.5-339=226.5~, that is, about ~16.1~ standard deviations: **the value ~339~ is still very far from what chance gives**.

      For ~p=0.5~, we have $E(X)=435$ and $\sigma(X)\approx14.75$. The software gives:

      | $k$ | $P(X\leqslant k)$ |
      | --- | --- |
      | $405$ | $0.0227$ |
      | $406$ | $0.0266$ |
      | $463$ | $0.9734$ |
      | $464$ | $0.9773$ |

      The interval is $[406\,;464]$, and ~339~ is outside it: **we still reject the model**.
   b. The software gives:

      | | $p=0.42$ | $p=0.43$ |
      | --- | --- | --- |
      | $a$ | $337$ | $346$ |
      | $b$ | $394$ | $403$ |
      | $P(X\leqslant a-1)$ | $0.0232$ | $0.0248$ |
      | $P(X\leqslant a)$ | $0.0273$ | $0.0291$ |
      | $P(X\leqslant b-1)$ | $0.9729$ | $0.9739$ |
      | $P(X\leqslant b)$ | $0.9769$ | $0.9777$ |

      The number ~339~ is in $[337\,;394]$, but not in $[346\,;403]$. When ~p~ increases further, the interval shifts towards the large numbers and moves away from ~339~. **The largest value, to the nearest hundredth, is ~p=0.42~.** So, for chance to explain the value ~339~, Mexican-American people would have to be at most about ~42~% of the eligible people, although they are ~79.1~% of the inhabitants.
   c. **The calculations rule out a random draw from the population**, and even a draw among the eligible people if their proportion ~p~ is greater than about ~0.42~. **They do not say why the difference exists, who is responsible for it, or with what intention.** The Court ruled that it was up to the State to explain this difference.
