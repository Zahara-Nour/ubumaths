L'idée : pour des évolutions successives, on n'ajoute pas les taux, on multiplie les coefficients multiplicateurs.

1.
   a. Augmenter de ~2~ %, c'est multiplier par ~1.02~. Après ~1~ an, on a $1\,000\times1.02=1\,020$ : **$1\,020$ €**. Après ~2~ ans, on a $1\,020\times1.02=1\,040.4$ : **$1\,040.40$ €**, et non $1\,040$ €. La deuxième année, on prend ~2~ % de $1\,020$ €, et non de $1\,000$ €.
   b. En ~50~ ans, on multiplie ~50~ fois par ~1.02~, et $1.02^{50}\approx2.69$. **Le taux d'évolution global est environ $+169$ %**, et non $+100$ %. **L'erreur est d'ajouter les taux : il faut multiplier les coefficients.** Chaque année, les ~2~ % se calculent sur une somme plus grande.
   c. On cherche le premier nombre d'années pour lequel la somme atteint $2\,000$ €. À la calculatrice :

      $$\begin{align*} 1\,000\times1.02^{35} &\approx 1\,999.89 \\ 1\,000\times1.02^{36} &\approx 2\,039.89 \end{align*}$$

      Après ~35~ ans, il manque encore ~11~ centimes. **La somme a au moins doublé au bout de ~36~ ans.** La règle des 70 donne ~70/2=35~ : elle se trompe d'une année seulement.

2.
   a. On continue tant que la somme n'a pas atteint ~2~, le double de ~1~. Augmenter de ~t~ %, c'est multiplier par $1+\dfrac{t}{100}$.

      ```python
      def annees(t):
          somme = 1
          n = 0
          while somme < 2:
              somme = somme * (1 + t / 100)
              n = n + 1
          return n
      ```

   b. Après ~n~ années, la somme ~S~ est devenue $S\times c^n$. On cherche quand elle vaut au moins ~2S~. Comme ~S>0~, on peut diviser par ~S~ sans changer le sens : $S\times c^n\geqslant2S$ équivaut à $c^n\geqslant2$. **La somme de départ a disparu : la durée ne dépend que du taux.** On peut donc partir de ~1~ €.
   c. On exécute la fonction pour chaque taux.

      | $t$ | $1$ | $2$ | $5$ | $7$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | `annees(t)` | $70$ | $36$ | $15$ | $11$ | $8$ |
      | $70\div t$ | $70$ | $35$ | $14$ | $10$ | $7$ |

      **Pour ces taux, l'écart ne dépasse pas ~1~ an.** La règle donne une durée exacte ou un peu trop courte.

   d. Pour ~t=35~, `annees(35)` renvoie ~3~, et la règle donne ~70/35=2~. Pour ~t=100~, la somme double en ~1~ an, et la règle donne ~70/100=0.7~. L'écart est alors grand par rapport à la durée. **La règle est utile pour les petits taux.**

3.
   a. **~(1+x)^2=1+2x+x^2~.** Pour ~x=0.01~ :

      $$\begin{align*} 1.01^2 &= 1+0.02+0.0001 \\ &= 1.0201 \end{align*}$$

      Une année à ~2~ % multiplie la somme par ~1.02~. **Deux années à ~1~ % ont presque le même effet.** Le petit écart est ~x^2~, c'est-à-dire ~0.0001~.

   b. $1.01^5\approx1.0510$. Une année à ~5~ % multiplie la somme par ~1.05~. **Cinq années à ~1~ % ont presque le même effet qu'une année à ~5~ %.**
   c. $1.01^{69}\approx1.987$ et $1.01^{70}\approx2.007$. **À ~1~ % par an, il faut ~70~ ans pour doubler** : on retrouve le résultat du tableau.
   d. Pour doubler, il faut ~70~ années à ~1~ %. Une année à ~t~ % en remplace à peu près ~t~. **Il faut donc environ $\dfrac{70}{t}$ années à ~t~ %.** C'est une explication, pas une démonstration : on a remplacé des nombres par des nombres proches, sans mesurer l'erreur.
   e. $1.01^{10}\approx1.1046$, alors qu'une année à ~10~ % multiplie la somme par ~1.10~. L'écart est environ ~0.0046~ ; il était ~0.0001~ pour ~2~ % et environ ~0.0010~ pour ~5~ %. **Quand ~t~ grandit, remplacer ~t~ années à ~1~ % par une année à ~t~ % est de moins en moins juste.** La règle devient moins précise.

4.
   a. $1.07^{10}\approx1.967$. **La somme est multipliée par environ ~1.967~** : elle double presque tous les ~10~ ans.
   b. La règle donne ~70/7=10~ ans pour doubler, donc **~10~ doublements en ~100~ ans**. La somme serait multipliée par **$2^{10}=1\,024$**.
   c. $1.07^{100}\approx868$. **La somme est multipliée par environ ~868~.** C'est moins que $1\,024$ : en ~10~ ans, la somme ne double pas tout à fait, et ce petit écart se répète ~10~ fois.
   d. $1.02^{100}\approx7.24$. À ~2~ %, la somme est multipliée par environ ~7.24~ en ~100~ ans. On compare les deux résultats :

      $$\dfrac{1.07^{100}}{1.02^{100}}\approx120$$

      **Non : la somme obtenue est environ ~120~ fois plus grande**, et non ~3.5~ fois. Sur une longue durée, quelques points de pourcentage de plus sur le taux changent tout.

5.
   a. On cherche ~t~ tel que $\dfrac{70}{t}=10$. **La règle donne ~7~ % par an.** Or $1.07^{10}\approx1.967$, et ce nombre est inférieur à ~2~. **Ce taux ne suffit pas tout à fait.**
   b. Le coefficient d'une année doit avoir une puissance 10 égale à ~2~. On essaie des taux un peu plus grands :

      $$\begin{align*} 1.071^{10} &\approx 1.986 \\ 1.072^{10} &\approx 2.004 \end{align*}$$

      Le premier résultat est inférieur à ~2~, le second est supérieur à ~2~. Plus le coefficient est grand, plus sa puissance 10 est grande. Le coefficient cherché est donc entre ~1.071~ et ~1.072~. **Le taux cherché est entre ~7.1~ % et ~7.2~ %.**

6.
   a. Les prix sont multipliés par ~1.02~ chaque année. Avec la même somme d'argent, la quantité achetée est donc divisée par ~1.02~ : **elle est multipliée par $\dfrac{1}{1.02}$**. C'est l'évolution réciproque. Or $\dfrac{1}{1.02}-1\approx-0.0196$. **Le taux d'évolution annuel est environ $-1.96$ %**, et non $-2$ %.
   b. En ~35~ ans, la quantité est multipliée ~35~ fois par $\dfrac{1}{1.02}$ :

      $$\dfrac{1}{1.02^{35}}\approx0.500$$

      **En ~35~ ans, la quantité achetée avec ce billet est presque exactement divisée par ~2~.** On dit que le pouvoir d'achat du billet est divisé par ~2~. La règle des 70 donne bien ~70/2=35~.

   c. Chaque année, la population est multipliée par ~1-0.02=0.98~. À la calculatrice :

      $$\begin{align*} 0.98^{34} &\approx 0.5031 \\ 0.98^{35} &\approx 0.4931 \end{align*}$$

      Le premier résultat est supérieur à ~0.5~, le second est inférieur à ~0.5~. **La population passe sous la moitié au bout de ~35~ ans.** La règle des 70 donne ~70/2=35~ : **elle marche encore**, pour une petite baisse comme pour une petite hausse.
