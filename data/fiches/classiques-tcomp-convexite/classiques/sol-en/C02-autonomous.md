We first compare wealth on average, then satisfaction. Since the function ~u~ is concave, risk lowers the average satisfaction: the merchant is willing to pay to avoid it.

1. The final wealth ~X~ is ~36+64=100~ with probability ~0.95~ and ~36~ with probability ~0.05~. So $E(X)=100\times0.95+36\times0.05=95+1.8$, that is **$E(X)=96.8$**.

   If he takes out insurance, the merchant pays ~3.6~ and gets back the value of his cargo in all cases. His final wealth is certain: ~100-3.6=96.4~. It is less than ~96.8~. **On average, it is not in his interest to accept the contract**: he loses ~0.4~ thousand roubles.

2. For ~x>0~, $u'(x)=\dfrac{1}{2\sqrt{x}}$. We differentiate again, using the derivative of a reciprocal:

   $$\begin{align*} u''(x) &= \dfrac{1}{2}\times\dfrac{-\frac{1}{2\sqrt{x}}}{\left(\sqrt{x}\right)^2} \\ &= -\dfrac{1}{4x\sqrt{x}} \end{align*}$$

   For ~x>0~, this number is strictly negative: **~u~ is concave on $]0\,;+\infty[$**.

   The final satisfaction ~S~ is ~10~ with probability ~0.95~ and ~6~ with probability ~0.05~. So $E(S)=9.5+0.3=9.8$, and ~K~ has coordinates $(96.8\,;9.8)$.

   The line $(AB)$ has gradient $\dfrac{10-6}{100-36}=\dfrac{1}{16}$ and equation $y=\dfrac{x}{16}+\dfrac{15}{4}$. Now $\dfrac{96.8}{16}+\dfrac{15}{4}=6.05+3.75=9.8$ and ~36<=96.8<=100~. **So ~K~ is on the segment $[AB]$.**

   The points ~A~ and ~B~ are on the curve of ~u~, and the curve of a concave function is above its chords. At ~x~-coordinate ~96.8~, the curve is therefore above ~K~: **$u(E(X))\geqslant E(S)$**.

   A certain wealth of ~96.8~ gives at least as much satisfaction as the wealth ~X~, which is ~96.8~ on average but uncertain. **For the same average wealth, the merchant prefers certainty to risk.**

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

3. Insured for a premium ~z~, the merchant has the certain wealth ~100-z~ and the satisfaction $\sqrt{100-z}$. He accepts if $\sqrt{100-z}\geqslant9.8$. Both sides are positive, so this is equivalent to ~100-z>=9.8^2~, that is ~100-z>=96.04~. We obtain ~z<=3.96~: **the highest premium is ~3.96~ thousand roubles**.

   The insurer pays out ~64~ with probability ~0.05~, that is ~3.2~ on average. He makes money on average if ~z>3.2~. **All the premiums ~z~ such that ~3.2<z<=3.96~ are suitable.**

   **The premium of ~3.6~ is one of them**: the insurer makes ~0.4~ on average, and the merchant accepts, because his satisfaction goes from ~9.8~ to $\sqrt{96.4}\approx9.82$.

4.
   a. His final wealth is ~225+64=289~ if the ship arrives, ~225~ otherwise. Now $\sqrt{289}=17$ and $\sqrt{225}=15$. So his average satisfaction is ~17*0.95+15*0.05=16.9~.

      He accepts the premium ~z~ if $\sqrt{289-z}\geqslant16.9$, so if ~289-z>=285.61~. **The highest premium is ~3.39~.** Since ~3.6>3.39~, **he does not take out insurance**. As he is richer, he can bear the risk more easily.

   b. He receives ~3.6~ in all cases and pays out ~64~ if the ship is lost. His final wealth is ~228.6~ with probability ~0.95~ and ~164.6~ with probability ~0.05~. His average satisfaction is:

      $$0.95\times\sqrt{228.6}+0.05\times\sqrt{164.6}\approx15.005$$

      Without this contract, it is $\sqrt{225}=15$. **So it is in his interest, by a narrow margin, to offer the contract.** It is in the first merchant's interest to accept it, by question 3).

      **Both merchants gain in satisfaction: this is the whole point of insurance.** The risk passes to the one who can bear it best.

5. Each ship carries a cargo worth ~32~. The shipwrecks are independent: we multiply the probabilities. There are two ways of having only one arrival, hence ~2*0.95*0.05=0.095~.

   | Final wealth | $36$ | $68$ | $100$ |
   | --- | --- | --- | --- |
   | Probability | $0.0025$ | $0.095$ | $0.9025$ |

   The average wealth is ~36*0.0025+68*0.095+100*0.9025~, that is **~96.8~: it does not change**. The average satisfaction is:

   $$6\times0.0025+\sqrt{68}\times0.095+10\times0.9025\approx9.823$$

   **It increases: ~9.823~ instead of ~9.8~.** Losing the whole cargo becomes very rare, ~0.25~% instead of ~5~%. Sharing the cargo reduces the risk at no cost.

   The new highest premium is ~100~ minus the square of the average satisfaction, that is about ~3.50~. Since ~3.6>3.50~, **he no longer takes out insurance for a premium of ~3.6~**.

   In conclusion, there are two ways of reducing the risk: passing it on to someone richer, or sharing it. This is the proverb: **“Don't put all your eggs in one basket.”**
