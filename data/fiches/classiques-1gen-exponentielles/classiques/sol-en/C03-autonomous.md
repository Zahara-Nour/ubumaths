The idea: over equal lengths of time, the caffeine is always multiplied by the same number. This is exponential decay.

1. We make a power ~t~ appear, using the property $\left(a^x\right)^y=a^{xy}$:

   $$Q(t)=100\times0.5^{t/4}=100\times\left(0.5^{1/4}\right)^t$$

   So every hour, the amount is multiplied by $0.5^{1/4}\approx0.841$. Now ~1-0.841=0.159~. **Every hour, about ~15.9~ % of the remaining caffeine is removed.**

   Dividing ~50~ % by ~4~ means acting as if the body removed the same amount every hour, ~12.5~ % of the **starting** amount. **But every hour it removes ~15.9~ % of what is left**, and there is less and less left. Successive decreases do not add up.

2.
   a. Since ~0<0.5<1~, the function ~Q~ is decreasing. We look for two values of ~t~ on either side of the change:

      $$\begin{align*} Q(6.9) &\approx 30.25 \\ Q(7) &\approx 29.73 \end{align*}$$

      **Nina goes below ~30~ mg between ~6.9~ and ~7~ hours after her coffee, so a little before 11 pm.**

   b. She needs about ~7~ hours to go below ~30~ mg. **To sleep well from 10 pm, she should have drunk her coffee at 3 pm at the latest.**

3. In ~Q(t)~, the number ~4~ is Nina's half-life. We replace it with ~2~ for Paul and with ~8~ for Rose:

   $$\begin{align*} P(t) &= 100\times0.5^{t/2} \\ R(t) &= 100\times0.5^{t/8} \end{align*}$$

   At 10 pm, ~t=6~:

   $$\begin{align*} P(6) &= 100\times0.5^3=12.5 \\ Q(6) &= 100\times0.5^{1.5}\approx35.4 \\ R(6) &= 100\times0.5^{0.75}\approx59.5 \end{align*}$$

   **At 10 pm, Paul has ~12.5~ mg left, Nina has about ~35.4~ mg and Rose has about ~59.5~ mg.** Rose has almost ~5~ times as much caffeine left as Paul. The same coffee does not last as long for everyone.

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

4.
   a. Between two coffees, one half-life goes by: the amount is divided by ~2~. Then the new coffee adds ~100~ mg.

      $$\begin{align*} 100\div2+100 &= 150 \\ 150\div2+100 &= 175 \\ 175\div2+100 &= 187.5 \\ 187.5\div2+100 &= 193.75 \end{align*}$$

      **Just after the first five coffees, Nina has ~100~, ~150~, ~175~, ~187.5~, then ~193.75~ mg of caffeine in her body.**

   b. Just after a coffee, the amount is ~200-d~. It is divided by ~2~, then ~100~ is added:

      $$\begin{align*} \dfrac{200-d}{2}+100 &= 100-\dfrac{d}{2}+100 \\ &= 200-\dfrac{d}{2} \end{align*}$$

      **So just after the next coffee, the amount is $\dfrac{d}{2}$ mg short.** The gap to ~200~ mg is divided by ~2~ with each coffee.

      After the first coffee, ~100~ mg are missing. Then ~50~ mg, ~25~ mg, ~12.5~ mg are missing, and so on. Half of a positive number is still a positive number: something is always missing. **The amount gets closer to ~200~ mg, but it never reaches it.**
