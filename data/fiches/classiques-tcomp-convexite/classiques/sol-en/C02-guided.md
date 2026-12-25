We first compare wealth on average, then satisfaction. Since the function ~u~ is concave, risk lowers the average satisfaction: the merchant is willing to pay to avoid it.

1.
   a. If the ship arrives, the final wealth is ~36+64=100~. Otherwise, it is ~36~. The distribution of ~X~ is:

      | Final wealth | $36$ | $100$ |
      | --- | --- | --- |
      | Probability | $0.05$ | $0.95$ |

      So $E(X)=36\times0.05+100\times0.95=1.8+95$, that is **$E(X)=96.8$**. Over a large number of voyages, the merchant would end up with ~96.8~ thousand roubles on average.

   b. Without a shipwreck, he would have ~100~. So he loses on average ~100-96.8=3.2~, which is also ~64*0.05~. **The average loss is ~3.2~; the premium is ~3.6~, so ~0.4~ more.**
   c. The merchant pays ~3.6~. Whether the ship arrives or not, he gets back the value of his cargo. **His final wealth is certain: ~100-3.6=96.4~.** It is less than ~96.8~. **On average, it is not in his interest to take out insurance**: the contract costs him ~0.4~ thousand roubles. There must be another reason to accept it.

2.
   a. For ~x>0~, $u'(x)=\dfrac{1}{2\sqrt{x}}>0$: **~u~ is strictly increasing**. We differentiate $\dfrac{1}{2}\times\dfrac{1}{\sqrt{x}}$ using the derivative of a reciprocal:

      $$\begin{align*} u''(x) &= \dfrac{1}{2}\times\dfrac{-\frac{1}{2\sqrt{x}}}{\left(\sqrt{x}\right)^2} \\ &= -\dfrac{1}{4x\sqrt{x}} \end{align*}$$

      For ~x>0~, this number is strictly negative: **~u~ is concave on $]0\,;+\infty[$**.

   b. Someone who owns ~36~ goes to ~100~: the satisfaction increases by $\sqrt{100}-\sqrt{36}=10-6$, that is **~4~**. Someone who owns ~100~ goes to ~164~: it increases by **$\sqrt{164}-10\approx2.81$**. **The same gain brings less satisfaction to someone who is already richer.**
   c. The gradient is $\dfrac{10-6}{100-36}=\dfrac{4}{64}=\dfrac{1}{16}$. The ~y~-intercept is $6-\dfrac{36}{16}=\dfrac{15}{4}$. An equation of $(AB)$ is **$y=\dfrac{x}{16}+\dfrac{15}{4}$**.
   d. The final satisfaction ~S~ is equal to ~6~ with probability ~0.05~ and to ~10~ with probability ~0.95~. So $E(S)=6\times0.05+10\times0.95=0.3+9.5$, that is **$E(S)=9.8$**.

      The point ~K~ has coordinates $(96.8\,;9.8)$. Now:

      $$\dfrac{96.8}{16}+\dfrac{15}{4}=6.05+3.75=9.8$$

      So ~K~ is on the line $(AB)$. Since ~36<=96.8<=100~, **~K~ is on the segment $[AB]$**.

   e. The curve of a concave function is above its chords. At ~x~-coordinate ~96.8~, the curve is therefore above the point ~K~ of the chord $[AB]$: ~u(96.8)>=9.8~, that is **$u(E(X))\geqslant E(S)$**.

      A certain wealth of ~96.8~ gives at least as much satisfaction as the wealth ~X~, which is ~96.8~ on average but depends on the shipwreck. **For the same average wealth, the merchant prefers certainty to risk.**

      ```courbe
      x: 0 ; 120
      y: 0 ; 12
      grille: 20 ; 2
      u(x) = sqrt(x) sur ]0 ; 120]   bleu
      w(x) = x/16+15/4 sur [36 ; 100]   orange
      points: A(36 ; 6), B(100 ; 10), K(96.8 ; 9.8)
      taille: grande
      description: The curve of the square root function, in blue, is above the chord joining A(36 ; 6) to B(100 ; 10), in orange. The point K(96.8 ; 9.8) is on the chord, very close to B and almost on the curve.
      ```

      In the figure, ~K~ seems to be almost on the curve: the gap is small, because a shipwreck is unlikely. The calculator confirms it: $u(96.8)\approx9.84$.

3.
   a. If he is insured for a premium ~z~, his final wealth is certain and equal to ~100-z~. **His satisfaction is $\sqrt{100-z}$.** He accepts if $\sqrt{100-z}\geqslant9.8$. Both sides are positive and the square function is increasing on $[0\,;+\infty[$. So this is equivalent to ~100-z>=9.8^2~, with ~9.8^2=96.04~. We obtain ~z<=3.96~. **The highest premium is ~3.96~ thousand roubles.**
   b. Since ~3.6<=3.96~, **he accepts the contract**. He pays more than his average loss, but he gains in satisfaction: $\sqrt{96.4}\approx9.82$ instead of ~9.8~.
   c. The insurer receives ~z~ and pays out ~3.2~ on average. He makes money on average if ~z>3.2~. The merchant accepts if ~z<=3.96~. **All the premiums ~z~ such that ~3.2<z<=3.96~ are suitable.** The insurer then makes money on average, and the merchant does not lose any satisfaction.

4.
   a. The satisfaction is ~6~ with probability ~p~ and ~10~ with probability ~1-p~. So $E(S)=6p+10(1-p)$, that is **$E(S)=10-4p$**.
   b. As in question 3) a), the merchant accepts the premium ~z~ if $\sqrt{100-z}\geqslant10-4p$. Since ~10-4p~ is positive, this is equivalent to $100-z\geqslant(10-4p)^2$. So the highest premium is:

      $$\begin{align*} m(p) &= 100-(10-4p)^2 \\ &= 100-\left(100-80p+16p^2\right) \end{align*}$$

      So **~m(p)=80p-16p^2~**. For ~p=0.05~, we find ~4-0.04=3.96~ again.

   c. The average loss is ~64p~. The margin is ~80p-16p^2-64p=16p-16p^2~, that is **~16p(1-p)~**. It is positive or zero on $[0\,;1]$. **It is zero only for ~p=0~ and ~p=1~**: the arrival or the shipwreck is then certain. Without uncertainty, the merchant is not willing to pay more than his loss.
   d. The margin ~16p-16p^2~ is a quadratic in ~p~, with a negative leading coefficient. Its roots are ~0~ and ~1~, so its maximum is reached halfway between them: **for $p=\dfrac{1}{2}$**. **It is then equal to $16\times\dfrac{1}{2}\times\dfrac{1}{2}=4$.** It is when the outcome is most uncertain that the merchant is willing to pay the most above his average loss.

5.
   a. His final wealth is ~225+64=289~ if the ship arrives, ~225~ otherwise. Now $\sqrt{289}=17$ and $\sqrt{225}=15$. So his average satisfaction is ~17*0.95+15*0.05=16.15+0.75~, that is **~16.9~**.

      Insured for a premium ~z~, he would have the satisfaction $\sqrt{289-z}$. He accepts if $289-z\geqslant16.9^2$, with ~16.9^2=285.61~. **The highest premium is ~289-285.61=3.39~.** Since ~3.6>3.39~, **he does not take out insurance**. As he is richer, he can bear the risk more easily.

   b. He receives ~3.6~ in all cases. If the ship arrives, his final wealth is **~225+3.6=228.6~**. If the ship is lost, he pays out ~64~: it is **~228.6-64=164.6~**.
   c. His average satisfaction is:

      $$0.95\times\sqrt{228.6}+0.05\times\sqrt{164.6}\approx15.005$$

      Without this contract, his satisfaction is $\sqrt{225}=15$. **So it is in his interest, by a narrow margin, to offer the contract.** It is in the first merchant's interest to accept it, by question 3) b).

      **Both merchants gain in satisfaction: this is the whole point of insurance.** The risk passes to the one who can bear it best.

6.
   a. Each ship carries a cargo worth ~32~. The final wealth is ~100~ if both arrive, ~68~ if only one arrives, ~36~ if both are lost. The shipwrecks are independent, so we multiply the probabilities:

      - two arrivals: ~0.95^2=0.9025~;
      - only one arrival, one ship or the other: ~2*0.95*0.05=0.095~;
      - two shipwrecks: ~0.05^2=0.0025~.

      | Final wealth | $36$ | $68$ | $100$ |
      | --- | --- | --- | --- |
      | Probability | $0.0025$ | $0.095$ | $0.9025$ |

      We have ~36*0.0025=0.09~, ~68*0.095=6.46~ and ~100*0.9025=90.25~. So:

      $$E(Y)=0.09+6.46+90.25=96.8$$

      **We do have $E(Y)=E(X)$**: on average, sharing the cargo changes nothing.

   b. The new average satisfaction is:

      $$6\times0.0025+\sqrt{68}\times0.095+10\times0.9025\approx9.823$$

      **It is greater than ~9.8~.** The average wealth is the same, but losing the whole cargo becomes very rare: ~0.25~% instead of ~5~%. Sharing the cargo reduces the risk at no cost.

   c. The highest premium is ~100~ minus the square of the average satisfaction. With the unrounded value, we find about **~3.50~**. Since ~3.6>3.50~, **he no longer takes out insurance for a premium of ~3.6~**.

      Advice to the merchant: share the cargo between several ships. This is the proverb: **“Don't put all your eggs in one basket.”**
