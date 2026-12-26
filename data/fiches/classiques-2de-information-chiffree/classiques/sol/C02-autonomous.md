L'idée : on suit le vin et l'eau cuillère après cuillère. Un raisonnement sur les volumes totaux donne ensuite la réponse sans calcul de proportion.

1. Beaucoup de personnes répondent qu'il y a plus de vin dans le second verre, car la première cuillère ne contient que du vin.

   Après la première cuillère, le second verre contient ~100+10=110~ mL, dont ~10~ mL de vin. La proportion de vin est $\dfrac{10}{110}=\dfrac{1}{11}$. La seconde cuillère a la même composition que ce mélange. Elle contient $10\times\dfrac{1}{11}=\dfrac{10}{11}$ mL de vin, et le reste est de l'eau :

   $$10-\dfrac{10}{11}=\dfrac{100}{11}$$

   Le premier verre reçoit donc $\dfrac{100}{11}$ mL d'eau. Le second avait reçu ~10~ mL de vin et en perd $\dfrac{10}{11}$ mL : il lui en reste aussi $\dfrac{100}{11}$ mL. **Les deux volumes sont égaux : $\dfrac{100}{11}$ mL**, soit environ ~9.09~ mL.

2.
   a. Après la première cuillère, le second verre contient ~V+c~ mL, dont ~c~ mL de vin et ~V~ mL d'eau.

      La cuillère de retour prend ~c~ mL de ce mélange. Elle verse dans le premier verre $c\times\dfrac{V}{V+c}=\dfrac{cV}{V+c}$ mL d'eau.

      Elle reprend aussi $c\times\dfrac{c}{V+c}$ mL de vin. Il reste donc dans le second verre, en mL :

      $$\begin{align*} c-\dfrac{c^2}{V+c} &= \dfrac{c(V+c)-c^2}{V+c} \\ &= \dfrac{cV+c^2-c^2}{V+c} \\ &= \dfrac{cV}{V+c} \end{align*}$$

      **Les deux volumes sont égaux à $\dfrac{cV}{V+c}$ mL, quels que soient ~V~ et ~c~.** Pour ~V=100~ et ~c=10~, on retrouve $\dfrac{1\,000}{110}=\dfrac{100}{11}$.

   b. Chaque verre a donné une cuillère et en a reçu une : à la fin, il contient de nouveau ~V~ mL. On note ~x~ le volume d'eau dans le premier verre, en mL. Ce verre contient alors ~V-x~ mL de vin. Or il y avait ~V~ mL de vin en tout. Les ~x~ mL de vin qui manquent sont dans le second verre. **Il y a donc autant d'eau dans le premier verre que de vin dans le second**, même si on remue mal.

3. Après la première cuillère, le second verre contient ~200+10=210~ mL, dont ~10~ mL de vin et ~200~ mL d'eau.

   Volume d'eau versé dans le premier verre, en mL :

   $$10\times\dfrac{200}{210}=\dfrac{200}{21}$$

   Volume de vin resté dans le second verre, en mL :

   $$10-10\times\dfrac{10}{210}=\dfrac{200}{21}$$

   **Les deux volumes sont encore égaux** : environ ~9.52~ mL.

   À la fin, le premier verre contient ~100~ mL et le second ~200~ mL. On divise chaque volume par le volume total de son verre :

   $$\begin{align*} \dfrac{200}{21}\div100 &= \dfrac{2}{21} \\ \dfrac{200}{21}\div200 &= \dfrac{1}{21} \end{align*}$$

   **L'eau représente environ ~9.5~ % du premier verre, et le vin environ ~4.8~ % du second.** Les volumes sont égaux, mais les pourcentages sont différents : ils ne se rapportent pas au même volume total.

4.
   a. Avant la manœuvre, le premier verre contient ~w~ mL de vin, donc ~100-w~ mL d'eau. Les ~100-w~ mL de vin qui manquent sont dans le second verre. **Le second verre contient donc ~100-w~ mL de vin et ~w~ mL d'eau.**

      La première cuillère prend un dixième du premier verre. Elle emporte ~0.1w~ mL de vin, et il en reste ~w-0.1w=0.9w~ mL. Le second verre contient alors ~100-w+0.1w=100-0.9w~ mL de vin, sur ~110~ mL.

      La cuillère de retour prend $\dfrac{10}{110}=\dfrac{1}{11}$ du second verre. Le premier verre contient donc, en mL de vin :

      $$\begin{align*} 0.9w+\dfrac{100-0.9w}{11} &= \dfrac{9.9w+100-0.9w}{11} \\ &= \dfrac{9w+100}{11} \end{align*}$$

      **C'est bien le volume annoncé.**

   b. Avant la manœuvre, l'écart est ~w-(100-w)=2w-100~. L'écart est donc toujours le double du volume de vin, moins ~100~. Après la manœuvre, il vaut :

      $$\begin{align*} 2\times\dfrac{9w+100}{11}-100 &= \dfrac{18w+200-1\,100}{11} \\ &= \dfrac{18w-900}{11} \\ &= \dfrac{9}{11}(2w-100) \end{align*}$$

      **À chaque manœuvre, l'écart est multiplié par $\dfrac{9}{11}$.** Or $\dfrac{9}{11}-1\approx-0.182$ : **son taux d'évolution est environ $-18.2$ %**.

   c. On peut utiliser ce programme, qui compte les manœuvres tant que l'écart est supérieur ou égal à ~1~ :

      ```python
      ecart = 100
      n = 0
      while ecart >= 1:
          ecart = ecart * 9 / 11
          n = n + 1
      print(n)
      ```

      Il affiche ~23~. On peut le contrôler à la calculatrice :

      $$\begin{align*} 100\times\left(\dfrac{9}{11}\right)^{22} &\approx 1.21 \\ 100\times\left(\dfrac{9}{11}\right)^{23} &\approx 0.99 \end{align*}$$

      **Il faut ~23~ manœuvres.** L'écart est un produit de nombres qui ne sont pas nuls : **il n'est jamais nul**. Dans ce modèle, les deux verres n'ont jamais exactement le même contenu.
