Partager ne change pas ce que l'on perd ou gagne en moyenne : cela réduit l'écart type, à condition que les risques soient indépendants.

1.
   a. Avec un seul panier, on casse les ~12~ œufs ou aucun : $P(C_1=12)=0.1$ et $P(C_1=0)=0.9$. Donc :

      $$\begin{align*} E(C_1) &= 12\times0.1=1.2 \\ V(C_1) &= 12^2\times0.1-1.2^2 \\ &= 14.4-1.44 \\ &= 12.96 \end{align*}$$

      **L'espérance est ~1.2~, la variance ~12.96~ et l'écart type $\sqrt{12.96}=3.6$.**
   b. Chaque panier contient $\dfrac{12}{k}$ œufs, donc $C_k=\dfrac{12}{k}(T_1+T_2+\ldots+T_k)$. Chaque $T_i$ vaut ~1~ avec la probabilité ~0.1~ et ~0~ sinon : $E(T_i)=0.1$ et $V(T_i)=0.1\times0.9=0.09$. Par linéarité de l'espérance :

      $$E(C_k)=\dfrac{12}{k}\times k\times0.1=1.2$$

      Les paniers tombent indépendamment les uns des autres, donc on peut additionner les variances des $T_i$. De plus, $V(aX)=a^2V(X)$ :

      $$\begin{align*} V(C_k) &= \left(\dfrac{12}{k}\right)^2\times k\times0.09 \\ &= \dfrac{144\times0.09}{k} \\ &= \dfrac{12.96}{k} \end{align*}$$

      **On obtient bien $E(C_k)=1.2$ et $V(C_k)=\dfrac{12.96}{k}$.**
   c. On prend ~k=2~, puis ~k=12~ :

      $$\begin{align*} \sqrt{V(C_2)} &= \sqrt{6.48}\approx 2.55 \\ \sqrt{V(C_{12})} &= \sqrt{1.08}\approx 1.04 \end{align*}$$

      **Le nombre moyen d'œufs cassés ne change pas, mais il varie beaucoup moins autour de cette moyenne quand il y a plus de paniers.**

2.
   a. Tous les œufs cassent si tous les paniers tombent. Les paniers sont indépendants, donc cette probabilité vaut ~0.1~ avec un panier, $0.1^2=0.01$ avec deux, et $0.1^{12}=10^{-12}$ avec douze. **Tout perdre devient presque impossible.**
   b. L'évènement contraire est « aucun panier ne tombe », de probabilité $0.9^k$. La probabilité de casser au moins un œuf est donc $1-0.9^k$ : ~0.1~ avec un panier, ~0.19~ avec deux, et environ ~0.718~ avec douze.

      **On gagne de ne presque plus jamais tout perdre ; en échange, on casse plus souvent quelques œufs.** Partager ne supprime pas les petites pertes : cela écarte les grosses.

3.
   a. ~X~ vaut ~150~ ou ~-50~, avec la probabilité $\dfrac{1}{2}$ chacun :

      $$\begin{align*} E(X) &= \dfrac{150-50}{2}=50 \\ V(X) &= \dfrac{(150-50)^2+(-50-50)^2}{2} \\ &= 10\,000 \end{align*}$$

      **Le gain moyen est de ~50~ €, avec un écart type de $\sqrt{10\,000}=100$ €.**
   b. $G_n$ est la moyenne d'un échantillon de taille ~n~ de la loi de ~X~. Par linéarité, $E(G_n)=\dfrac{1}{n}\times n\times50=50$. Les placements sont indépendants, donc les variances s'additionnent :

      $$V(G_n)=\dfrac{1}{n^2}\times n\times10\,000=\dfrac{10\,000}{n}$$

      **L'espérance de $G_n$ est ~50~, sa variance $\dfrac{10\,000}{n}$ et son écart type $\dfrac{100}{\sqrt{n}}$.** Là encore, seule la dispersion diminue.

4.
   a. ~S~ placements rapportent ~150~ et les ~n-S~ autres rapportent ~-50~ :

      $$\begin{align*} G_n &= \dfrac{150S-50(n-S)}{n} \\ &= \dfrac{200S-50n}{n} \\ &= \dfrac{200S}{n}-50 \end{align*}$$

      On perd de l'argent quand $G_n<0$, c'est-à-dire $\dfrac{200S}{n}<50$. **Cela équivaut à $S<\dfrac{n}{4}$.**
   b. On répète ~n~ fois la même épreuve, « faire un placement », de façon indépendante, et ~S~ compte les succès, « le placement gagne », de probabilité $\dfrac{1}{2}$. Donc ~S~ suit la loi $\mathcal{B}\left(n\,;\dfrac{1}{2}\right)$.

      Pour ~n=1~, ~n=2~ et ~n=4~, la condition $S<\dfrac{n}{4}$ devient ~S=0~ :

      $$\begin{align*} \dfrac{1}{2} &= 0.5 \\ \left(\dfrac{1}{2}\right)^2 &= 0.25 \\ \left(\dfrac{1}{2}\right)^4 &= 0.0625 \end{align*}$$

      Avec ~4~ placements dont un seul gagnant, le gain est exactement nul : ce n'est pas une perte. Pour ~n=20~, la condition est ~S<5~, et la calculatrice donne $P(S\leqslant 4)\approx 0.0059$.

      **La probabilité de perdre de l'argent est ~0.5~ avec un placement, ~0.25~ avec deux, ~0.0625~ avec quatre et environ ~0.0059~ avec vingt.**
   c. Si $G_n\leqslant 0$, alors $G_n$ s'écarte de son espérance ~50~ d'au moins ~50~. Donc $P(G_n\leqslant 0)\leqslant P(|G_n-50|\geqslant 50)$. On applique l'inégalité de Bienaymé-Tchebychev à $G_n$, d'espérance ~50~ et de variance $\dfrac{10\,000}{n}$, avec $\delta=50$ :

      $$P(|G_n-50|\geqslant 50)\leqslant\dfrac{10\,000}{n\times50^2}=\dfrac{4}{n}$$

      On a $\dfrac{4}{n}\leqslant 0.05$ quand $n\geqslant\dfrac{4}{0.05}=80$. **L'inégalité garantit le résultat à partir de ~80~ placements.** Elle ne donne qu'une condition suffisante : d'après la question précédente, beaucoup moins de placements suffisent.

5.
   a. Les deux placements sont indépendants, donc les variances s'additionnent. De plus, $V(Y)=3^2=9$ et $V(Z)=4^2=16$ :

      $$\begin{align*} v(t) &= t^2V(Y)+(1-t)^2V(Z) \\ &= 9t^2+16(1-2t+t^2) \\ &= 25t^2-32t+16 \end{align*}$$

   b. La fonction ~v~ est un polynôme du second degré, de coefficient dominant ~25~, positif. Elle est minimale en :

      $$t=\dfrac{32}{2\times25}=0.64$$

      Cette valeur est bien entre ~0~ et ~1~. On calcule la variance :

      $$\begin{align*} v(0.64) &= 25\times0.64^2-32\times0.64+16 \\ &= 10.24-20.48+16 \\ &= 5.76 \end{align*}$$

      **Il faut mettre ~64~ % de son argent dans le premier placement et ~36~ % dans le second. L'écart type du gain est alors $\sqrt{5.76}=2.4$.**

      C'est moins que ~3~ : ce mélange est moins risqué que le plus sûr des deux placements, avec la même espérance ! Ajouter un peu du placement le plus risqué réduit le risque.

      ```courbe
      x: 0 ; 1
      y: 0 ; 18
      grille: 0.2 ; 2
      axes: x = t ; y = variance
      v(x) = 25*x^2-32*x+16   bleu   nom=v
      taille: grande
      description: La courbe de v descend de 16, pour t égal à 0, jusqu'à un minimum de 5.76, pour t égal à 0.64, puis remonte jusqu'à 9, pour t égal à 1.
      ```

6. Si $X_1=X_2=\ldots=X_n$, alors $G_n=\dfrac{nX_1}{n}=X_1$. **Donc $V(G_n)=V(X_1)=10\,000$, quel que soit ~n~** : partager n'a servi à rien. On ne pouvait pas additionner les variances, car ces variables ne sont pas indépendantes.

   **C'est l'indépendance qui protège, pas le nombre de paniers.** Le proverbe est juste si les paniers ne risquent pas de tomber tous ensemble.
