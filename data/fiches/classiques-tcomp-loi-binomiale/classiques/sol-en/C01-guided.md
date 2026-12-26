We compare what we observe with what a model predicts. If the model makes the observation almost impossible, we reject it. We must then look for a better one.

1.
   a. Each birth gives a boy or a girl with the same probability. If we swap the words "boy" and "girl", the model does not change: so the two events have **the same probability ~r~**. There remains the case of equality, whose probability is positive or zero. The total is ~1~, so $2r\leqslant1$, that is, **$r\leqslant\dfrac{1}{2}$**.
   b. We repeat the same trial, "observe a year", ~82~ times independently. It has two outcomes: the year is male (success, with probability ~r~) or not. ~S~ counts the successes, so **~S~ follows the distribution $\mathcal{B}(82\,;r)$**. The event $\{S=82\}$ requires ~82~ successes:

      $$P(S=82)=r^{82}\leqslant\left(\dfrac{1}{2}\right)^{82}$$

      With a calculator, **$\left(\dfrac{1}{2}\right)^{82}\approx2.07\times10^{-25}$**. With this model, what was observed is almost impossible.
   c. Each second is a success with probability $\left(\dfrac{1}{2}\right)^{82}$, and we repeat this trial $10^{18}$ times independently. The mean number of successes is the expected value of a binomial distribution, $np$:

      $$10^{18}\times\left(\dfrac{1}{2}\right)^{82}\approx2.07\times10^{-7}$$

      **On average, we do not even get one success: only about ~0.0000002~.** Tossing the coin since the beginning of the Universe would not be enough.

2.
   a. We have ~n=82~ and the probability of a success is $\dfrac{1}{2}$:

      $$E(S)=82\times\dfrac{1}{2}=41$$

      $$\sigma(S)=\sqrt{82\times\dfrac{1}{2}\times\dfrac{1}{2}}\approx4.53$$

      The difference is ~82-41=41~, and $\dfrac{41}{\sigma(S)}\approx9.1$. **The observed value is about ~9.1~ standard deviations away from the expected value.**
   b. The calculator gives:

      | $k$ | $P(S\leqslant k)$ |
      | --- | --- |
      | $31$ | $0.0176$ |
      | $32$ | $0.0299$ |
      | $49$ | $0.9701$ |
      | $50$ | $0.9824$ |

      **So ~a=32~ and ~b=50~**: with this model, there are between ~32~ and ~50~ male years with a probability of about ~0.965~. But ~82~ is very far from this interval. **We reject the "heads or tails" model.**

      ```barres
      titre: Distribution of S in the "heads or tails" model
      axes: number of male years ; probability (in %)
      29 = 0.3 %
      30 = 0.5 %
      31 = 0.8 %
      32 = 1.2 %
      33 = 1.9 %
      34 = 2.7 %
      35 = 3.7 %
      36 = 4.8 %
      37 = 6.0 %
      38 = 7.1 %
      39 = 8.0 %
      40 = 8.6 %
      41 = 8.8 %
      42 = 8.6 %
      43 = 8.0 %
      44 = 7.1 %
      45 = 6.0 %
      46 = 4.8 %
      47 = 3.7 %
      48 = 2.7 %
      49 = 1.9 %
      50 = 1.2 %
      51 = 0.8 %
      52 = 0.5 %
      53 = 0.3 %
      description: The bars form a bell shape, symmetrical about 41. They are already very small before 32 and after 50. The values from 0 to 28 and from 54 to 82, whose probability is almost zero, are not drawn.
      ```

   c. There are $5\,218+4\,683=9\,901$ births. We repeat the same trial $9\,901$ times independently, and ~G~ counts the boys: **~G~ follows the distribution $\mathcal{B}\left(9\,901\,;\dfrac{1}{2}\right)$**. So:

      $$E(G)=9\,901\times\dfrac{1}{2}=4\,950.5$$

      $$\sigma(G)=\sqrt{9\,901\times\dfrac{1}{2}\times\dfrac{1}{2}}\approx49.75$$

      Software gives:

      | $k$ | $P(G\leqslant k)$ |
      | --- | --- |
      | $4\,852$ | $0.0244$ |
      | $4\,853$ | $0.0256$ |
      | $5\,047$ | $0.9744$ |
      | $5\,048$ | $0.9756$ |

      The interval is $[4\,853\,;5\,048]$, and $5\,218$ is outside it, about ~5.4~ standard deviations away from the expected value. **A single year is enough to reject the model**, because the number of births is large.

3.
   a. We repeat the same trial, "roll the die", $14\,000$ times independently. The success is "boy", with probability $\dfrac{18}{35}\approx0.514$. ~X~ counts the successes: **~X~ follows the distribution $\mathcal{B}\left(14\,000\,;\dfrac{18}{35}\right)$**.

      $$E(X)=14\,000\times\dfrac{18}{35}=7\,200$$

      $$\sigma(X)=\sqrt{14\,000\times\dfrac{18}{35}\times\dfrac{17}{35}}\approx59.14$$

      On average, we expect $7\,200$ boys and $6\,800$ girls per year.
   b. The year is male if at least $7\,001$ boys are born, so:

      $$r=1-P(X\leqslant7\,000)\approx0.99963$$

      The years are independent. The probability that all ~82~ are male is:

      $$r^{82}\approx0.99963^{82}\approx0.97$$

      **What was almost impossible becomes almost certain.** A slightly unbalanced chance is enough: ~18~ faces against ~17~.
   c. **No.** The calculation only says that the probability $\dfrac{1}{2}$ is not suitable. It does not say what should replace it. The die with ~35~ faces also explains the observations, with chance alone.

4.
   a. ~Y~ follows the distribution $\mathcal{B}(20\,;0.512)$. More boys are born if $Y\geqslant11$, as many if ~Y=10~, more girls if $Y\leqslant9$. The calculator gives:

      | Event | Probability |
      | --- | --- |
      | $\{Y\geqslant11\}$ | $0.455$ |
      | $\{Y=10\}$ | $0.175$ |
      | $\{Y\leqslant9\}$ | $0.370$ |

      **Boys are in the majority less than one week in two**, even though each birth gives a boy more often than a girl. Weeks with equality and weeks with a majority of girls are common.
   b. More boys than girls are born when the number ~k~ of boys is greater than half of ~n~. So the loop starts at `n // 2 + 1`, and the function returns the sum `s`:

      ```python
      from math import comb

      def majority(n, p):
          s = 0
          for k in range(n // 2 + 1, n + 1):
              c = comb(n, k)
              s = s + c * p**k * (1 - p)**(n - k)
          return s

      print(majority(20, 0.512))
      print(majority(200, 0.512))
      ```

      **The program gives about ~0.455~ for ~20~ births and ~0.606~ for ~200~.**
   c. We obtain:

      | $n$ | More boys than girls |
      | --- | --- |
      | $20$ | $0.455$ |
      | $200$ | $0.606$ |
      | $2\,000$ | $0.853$ |
      | $14\,000$ | $0.998$ |

      The proportion ~0.512~ is only ~1.2~ percentage points above ~0.5~. **Such a small imbalance can only be seen in large numbers.** On the scale of a large city, it can be seen almost every year. On the scale of a maternity hospital, chance hides it.

5. For a proportion of boys of ~0.512~, the proportion of girls is ~0.488~:

   $$\dfrac{0.512}{0.488}\approx1.049$$

   In London:

   $$\dfrac{484\,382}{453\,841}\approx1.067$$

   **Today, about ~105~ boys are born for every ~100~ girls. In London, about ~107~ were recorded for every ~100~.**
