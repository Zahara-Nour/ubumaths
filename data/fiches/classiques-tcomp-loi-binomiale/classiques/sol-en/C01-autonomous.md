We compare what we observe with what a model predicts. If the model makes the observation almost impossible, we reject it. We must then look for a better one.

1. In this model, boys and girls play the same role. So "more boys than girls" and "more girls than boys" have the same probability ~r~. There remains the case of equality, whose probability is positive or zero. The total is ~1~, so $2r\leqslant1$: **$r\leqslant\dfrac{1}{2}$**.

   The ~82~ years are independent, so the probability that they are all male is:

   $$r^{82}\leqslant\left(\dfrac{1}{2}\right)^{82}\approx2.07\times10^{-25}$$

   **This probability is less than $10^{-24}$.** With this model, what was observed is almost impossible.

2.
   a. We repeat the same trial, "observe a year", ~82~ times independently. It has two outcomes: the year is male (success, with probability $\dfrac{1}{2}$) or not. ~S~ counts the successes: ~S~ follows the distribution $\mathcal{B}\left(82\,;\dfrac{1}{2}\right)$. The calculator gives:

      | $k$ | $P(S\leqslant k)$ |
      | --- | --- |
      | $31$ | $0.0176$ |
      | $32$ | $0.0299$ |
      | $49$ | $0.9701$ |
      | $50$ | $0.9824$ |

      So ~a=32~ and ~b=50~. The observed value, ~82~, is outside $[32\,;50]$: **we reject the model**.

      We can also count the difference in standard deviations. We have $E(S)=41$ and $\sigma(S)=\sqrt{82\times\dfrac{1}{4}}\approx4.53$. The difference ~82-41=41~ is about ~9.1~ standard deviations: this is huge.
   b. There are $5\,218+4\,683=9\,901$ births. ~G~ counts the boys among $9\,901$ identical and independent births: ~G~ follows the distribution $\mathcal{B}\left(9\,901\,;\dfrac{1}{2}\right)$. Software gives:

      | $k$ | $P(G\leqslant k)$ |
      | --- | --- |
      | $4\,852$ | $0.0244$ |
      | $4\,853$ | $0.0256$ |
      | $5\,047$ | $0.9744$ |
      | $5\,048$ | $0.9756$ |

      The interval is $[4\,853\,;5\,048]$, and $5\,218$ is outside it. **A single year is enough to reject the model**, because the number of births is large. The difference from the expected value, $5\,218-4\,950.5=267.5$, is about ~5.4~ standard deviations.
   c. **The calculations only say that the probability $\dfrac{1}{2}$ is not suitable.** They do not say what should replace it, so they do not prove Arbuthnot's conclusion.

3. We repeat the same trial, "roll the die", $14\,000$ times independently. The success is "boy", with probability $\dfrac{18}{35}\approx0.514$. ~X~ counts the successes: **~X~ follows the distribution $\mathcal{B}\left(14\,000\,;\dfrac{18}{35}\right)$**.

   A year is male if at least $7\,001$ boys are born. With this model:

   $$r=1-P(X\leqslant7\,000)\approx0.99963$$

   The years are independent. The probability that all ~82~ are male is:

   $$r^{82}\approx0.99963^{82}\approx0.97$$

   **What was almost impossible becomes almost certain.** Chance is enough to explain the observations, if it is slightly unbalanced: ~18~ faces against ~17~.

4. ~Y~ counts the boys among ~n~ identical and independent births: ~Y~ follows the distribution $\mathcal{B}(n\,;0.512)$. More boys than girls are born if $Y\geqslant11$ for ~n=20~, and if $Y\geqslant101$ for ~n=200~. The calculator gives the first two rows:

   | $n$ | More boys than girls |
   | --- | --- |
   | $20$ | $0.455$ |
   | $200$ | $0.606$ |
   | $2\,000$ | $0.853$ |
   | $14\,000$ | $0.998$ |

   **With ~20~ births, boys are in the majority less than one week in two.** In the other weeks, there is equality (probability ~0.175~) or a majority of girls (probability ~0.370~). The proportion ~0.512~ is only ~1.2~ percentage points above ~0.5~: such a small imbalance can only be seen in large numbers.
