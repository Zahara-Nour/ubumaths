The idea: we follow the wine and the water spoonful after spoonful. Reasoning about the total volumes then gives the answer without working out any proportion.

1. Many people answer that there is more wine in the second glass, because the first spoonful contains only wine.

   After the first spoonful, the second glass contains ~100+10=110~ mL, including ~10~ mL of wine. The proportion of wine is $\dfrac{10}{110}=\dfrac{1}{11}$. The second spoonful has the same composition as this mixture. It contains $10\times\dfrac{1}{11}=\dfrac{10}{11}$ mL of wine, and the rest is water:

   $$10-\dfrac{10}{11}=\dfrac{100}{11}$$

   So the first glass receives $\dfrac{100}{11}$ mL of water. The second had received ~10~ mL of wine and loses $\dfrac{10}{11}$ mL of it: it also has $\dfrac{100}{11}$ mL left. **The two volumes are equal: $\dfrac{100}{11}$ mL**, that is about ~9.09~ mL.

2.
   a. After the first spoonful, the second glass contains ~V+c~ mL, including ~c~ mL of wine and ~V~ mL of water.

      The returning spoonful takes ~c~ mL of this mixture. It pours $c\times\dfrac{V}{V+c}=\dfrac{cV}{V+c}$ mL of water into the first glass.

      It also takes back $c\times\dfrac{c}{V+c}$ mL of wine. So what is left in the second glass, in mL, is:

      $$\begin{align*} c-\dfrac{c^2}{V+c} &= \dfrac{c(V+c)-c^2}{V+c} \\ &= \dfrac{cV+c^2-c^2}{V+c} \\ &= \dfrac{cV}{V+c} \end{align*}$$

      **The two volumes are equal to $\dfrac{cV}{V+c}$ mL, whatever ~V~ and ~c~ are.** For ~V=100~ and ~c=10~, we find $\dfrac{1\,000}{110}=\dfrac{100}{11}$ again.

   b. Each glass gave one spoonful and received one: at the end, it contains ~V~ mL again. Let ~x~ be the volume of water in the first glass, in mL. This glass then contains ~V-x~ mL of wine. But there were ~V~ mL of wine in all. The ~x~ mL of missing wine are in the second glass. **So there is as much water in the first glass as wine in the second**, even if we stir badly.

3. After the first spoonful, the second glass contains ~200+10=210~ mL, including ~10~ mL of wine and ~200~ mL of water.

   Volume of water poured into the first glass, in mL:

   $$10\times\dfrac{200}{210}=\dfrac{200}{21}$$

   Volume of wine left in the second glass, in mL:

   $$10-10\times\dfrac{10}{210}=\dfrac{200}{21}$$

   **The two volumes are still equal**: about ~9.52~ mL.

   At the end, the first glass contains ~100~ mL and the second ~200~ mL. We divide each volume by the total volume of its glass:

   $$\begin{align*} \dfrac{200}{21}\div100 &= \dfrac{2}{21} \\ \dfrac{200}{21}\div200 &= \dfrac{1}{21} \end{align*}$$

   **The water makes up about ~9.5~ % of the first glass, and the wine about ~4.8~ % of the second.** The volumes are equal, but the percentages are different: they do not refer to the same total volume.

4.
   a. Before the round, the first glass contains ~w~ mL of wine, so ~100-w~ mL of water. The ~100-w~ mL of missing wine are in the second glass. **So the second glass contains ~100-w~ mL of wine and ~w~ mL of water.**

      The first spoonful takes one tenth of the first glass. It takes away ~0.1w~ mL of wine, and there are ~w-0.1w=0.9w~ mL left. The second glass then contains ~100-w+0.1w=100-0.9w~ mL of wine, out of ~110~ mL.

      The returning spoonful takes $\dfrac{10}{110}=\dfrac{1}{11}$ of the second glass. So the first glass contains, in mL of wine:

      $$\begin{align*} 0.9w+\dfrac{100-0.9w}{11} &= \dfrac{9.9w+100-0.9w}{11} \\ &= \dfrac{9w+100}{11} \end{align*}$$

      **This is the volume we wanted.**

   b. Before the round, the gap is ~w-(100-w)=2w-100~. So the gap is always twice the volume of wine, minus ~100~. After the round, it is:

      $$\begin{align*} 2\times\dfrac{9w+100}{11}-100 &= \dfrac{18w+200-1\,100}{11} \\ &= \dfrac{18w-900}{11} \\ &= \dfrac{9}{11}(2w-100) \end{align*}$$

      **In each round, the gap is multiplied by $\dfrac{9}{11}$.** Now $\dfrac{9}{11}-1\approx-0.182$: **its rate of change is about $-18.2$ %**.

   c. We can use this program, where `ecart` is the gap. It counts the rounds as long as the gap is greater than or equal to ~1~:

      ```python
      ecart = 100
      n = 0
      while ecart >= 1:
          ecart = ecart * 9 / 11
          n = n + 1
      print(n)
      ```

      It prints ~23~. We can check it with a calculator:

      $$\begin{align*} 100\times\left(\dfrac{9}{11}\right)^{22} &\approx 1.21 \\ 100\times\left(\dfrac{9}{11}\right)^{23} &\approx 0.99 \end{align*}$$

      **It takes ~23~ rounds.** The gap is a product of numbers that are not zero: **it is never zero**. In this model, the two glasses never have exactly the same contents.
