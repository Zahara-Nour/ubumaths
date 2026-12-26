The idea: over equal lengths of time, the caffeine is always multiplied by the same number. This is exponential decay.

1.
   a. From 4 pm to 8 pm, one half-life goes by: the amount is divided by ~2~. Then it is divided by ~2~ every ~4~ hours. **There are ~50~ mg left at 8 pm, ~25~ mg at midnight and ~12.5~ mg at 4 am.**
   b. The second half-life does not remove ~50~ mg: it removes half of what is **left**, so ~25~ mg. **After two half-lives, there are still ~25~ mg left**, a quarter of the starting amount.
   c. With each half-life, the amount is multiplied by ~0.5~: ~u(n+1)=0.5*u(n)~. **The sequence ~u~ is geometric, with common ratio ~0.5~ and first term ~u(0)=100~.** So:

      $$u(n)=100\times0.5^n$$

      In this model, ~u(n)~ is always a strictly positive number: there is always a little caffeine left.

2.
   a. We replace ~t~ with ~2~:

      $$Q(2)=100\times0.5^{2/4}=100\times0.5^{0.5}\approx70.7$$

      **At 6 pm, there are about ~70.7~ mg left. Nina is wrong.** Taking the halfway value means assuming a steady decrease, as with a linear function. But the caffeine decreases faster at the beginning.

   b. Since $\dfrac{t}{4}=\dfrac{1}{4}\times t$, we use the property $\left(a^x\right)^y=a^{xy}$:

      $$Q(t)=100\times0.5^{t/4}=100\times\left(0.5^{1/4}\right)^t$$

      So every hour, the amount is multiplied by $0.5^{1/4}\approx0.841$. Now ~1-0.841=0.159~. **Every hour, about ~15.9~ % of the remaining caffeine is removed.** This rate is constant: the decay is indeed exponential.

   c. Tom divides ~50~ by ~4~. He acts as if the body removed ~12.5~ % of the **starting** amount every hour. **But every hour the body removes ~15.9~ % of what is left**, and there is less and less left. Successive decreases do not add up.

3.
   a. We get:

      | $t$ | $0$ | $2$ | $4$ | $6$ | $8$ | $12$ |
      | --- | --- | --- | --- | --- | --- | --- |
      | $Q(t)$ | $100$ | $70.7$ | $50$ | $35.4$ | $25$ | $12.5$ |

      ```courbe
      x: 0 ; 13
      y: 0 ; 110
      grille: 1 ; 10
      axes: x = time since 4 pm (h) ; y = caffeine (mg)
      Q(x) = 100*0.5^(x/4) sur [0 ; 12]   bleu   nom=Q
      points: A(0 ; Q(0)), B(2 ; Q(2)), C(4 ; Q(4)), D(6 ; Q(6)), E(8 ; Q(8)), F(12 ; Q(12))
      taille: moyenne
      description: The curve of Q goes down more and more slowly. It passes through the six points of the table, from 100 mg at the start to 12.5 mg after 12 hours.
      ```

   b. From 4 pm to 10 pm, there are ~6~ hours. According to the table, there are about ~35.4~ mg left. Now ~35.4>30~. **Nina still has too much caffeine to sleep well at 10 pm.**
   c. Since ~0<0.5<1~, the function ~Q~ is decreasing. We know that ~Q(6)>30~ and ~Q(8)<30~. We try values in between:

      $$\begin{align*} Q(6.9) &\approx 30.25 \\ Q(7) &\approx 29.73 \end{align*}$$

      **Nina goes below ~30~ mg between ~6.9~ and ~7~ hours after her coffee, so a little before 11 pm.**

      So she needs about ~7~ hours. **To sleep well from 10 pm, she should have drunk her coffee at 3 pm at the latest.**

4.
   a. Between two coffees, ~4~ hours go by: the amount is divided by ~2~. Then the new coffee adds ~100~ mg.

      - Just after the 8 am coffee: ~100~ mg.
      - Just after the 12 noon coffee: ~50+100=150~ mg.
      - Just after the 4 pm coffee: ~75+100=175~ mg.

      **So Nina has ~100~ mg, then ~150~ mg, then ~175~ mg of caffeine in her body.**

   b. At 4 pm, she starts from ~175~ mg instead of ~100~ mg. At 10 pm, ~6~ hours have gone by, and $6\div4=1.5$:

      $$175\times0.5^{1.5}\approx61.9$$

      **At 10 pm, she has about ~61.9~ mg of caffeine left.**

   c. At 10 pm, the 8 am coffee was ~14~ hours ago, the 12 noon coffee ~10~ hours ago and the 4 pm coffee ~6~ hours ago. We divide each length of time by ~4~:

      $$\begin{align*} 100\times0.5^{3.5} &\approx 8.8 \\ 100\times0.5^{2.5} &\approx 17.7 \\ 100\times0.5^{1.5} &\approx 35.4 \end{align*}$$

      We add: ~8.8+17.7+35.4=61.9~. **We do find ~61.9~ mg again.**

5.
   a. In ~Q(t)~, the number ~4~ is Nina's half-life. We replace it with ~2~ for Paul and with ~8~ for Rose:

      $$\begin{align*} P(t) &= 100\times0.5^{t/2} \\ R(t) &= 100\times0.5^{t/8} \end{align*}$$

   b. At 10 pm, ~t=6~:

      $$\begin{align*} P(6) &= 100\times0.5^3=12.5 \\ R(6) &= 100\times0.5^{0.75}\approx59.5 \end{align*}$$

      **At 10 pm, Paul has ~12.5~ mg left and Rose has about ~59.5~ mg.**

      ```courbe
      x: 0 ; 18
      y: 0 ; 110
      grille: 2 ; 10
      axes: x = time since 4 pm (h) ; y = caffeine (mg)
      R(x) = 100*0.5^(x/8) sur [0 ; 12]   violet pointillé   nom=R
      Q(x) = 100*0.5^(x/4) sur [0 ; 12]   bleu   nom=Q
      P(x) = 100*0.5^(x/2) sur [0 ; 12]   orange   nom=P
      taille: moyenne
      description: Three curves going down from 100 mg. Paul's curve, P, goes down the fastest. Nina's curve, Q, is in the middle. Rose's curve, R, dashed, goes down the most slowly.
      ```

   c. **With just one coffee, Rose has ~59.5~ mg of caffeine at 10 pm, almost as much as Nina with three coffees (~61.9~ mg).** So the same coffee does not last as long for everyone: it all depends on the half-life.
