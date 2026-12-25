L'idée : pour des évolutions successives, on n'ajoute pas les taux, on multiplie les coefficients multiplicateurs.

1. Augmenter de ~2~ %, c'est multiplier par ~1.02~. En ~50~ ans, on multiplie ~50~ fois par ~1.02~, et $1.02^{50}\approx2.69$. **Le taux d'évolution global est environ $+169$ %**, et non $+100$ %. **L'erreur est d'ajouter les taux : il faut multiplier les coefficients.** Chaque année, les ~2~ % se calculent sur une somme plus grande.

   On cherche ensuite le premier nombre d'années pour lequel la somme atteint $2\,000$ €. À la calculatrice :

   $$\begin{align*} 1\,000\times1.02^{35} &\approx 1\,999.89 \\ 1\,000\times1.02^{36} &\approx 2\,039.89 \end{align*}$$

   **La somme a au moins doublé au bout de ~36~ ans.** La règle des 70 donne ~70/2=35~ : elle se trompe d'une année seulement.

2.
   a. Augmenter de ~t~ %, c'est multiplier par $1+\dfrac{t}{100}$. On continue tant que la somme n'a pas atteint ~2~, le double de ~1~.

      ```python
      def annees(t):
          somme = 1
          n = 0
          while somme < 2:
              somme = somme * (1 + t / 100)
              n = n + 1
          return n
      ```

      On note ~S~ la somme de départ, avec ~S>0~, et ~c~ le coefficient multiplicateur d'une année. Après ~n~ années, la somme est $S\times c^n$. Comme ~S>0~, on peut diviser par ~S~ sans changer le sens : $S\times c^n\geqslant2S$ équivaut à $c^n\geqslant2$. **La durée ne dépend pas de la somme de départ** : on peut partir de ~1~ €.

   b. On exécute la fonction pour chaque taux.

      | $t$ | $1$ | $2$ | $5$ | $7$ | $10$ |
      | --- | --- | --- | --- | --- | --- |
      | `annees(t)` | $70$ | $36$ | $15$ | $11$ | $8$ |
      | $70\div t$ | $70$ | $35$ | $14$ | $10$ | $7$ |

      Pour ces taux, l'écart ne dépasse pas ~1~ an. Pour ~t=100~, la somme double en ~1~ an, et la règle donne ~70/100=0.7~ : l'écart est grand par rapport à la durée. **La règle est utile pour les petits taux.**

3.
   a. **~(1+x)^2=1+2x+x^2~.** Pour ~x=0.01~ :

      $$\begin{align*} 1.01^2 &= 1+0.02+0.0001 \\ &= 1.0201 \end{align*}$$

      Une année à ~2~ % multiplie la somme par ~1.02~. **Deux années à ~1~ % ont presque le même effet.** Le petit écart est ~x^2~, c'est-à-dire ~0.0001~.

   b. $1.01^{69}\approx1.987$ et $1.01^{70}\approx2.007$. À ~1~ % par an, il faut donc ~70~ ans pour doubler. Une année à ~t~ % remplace à peu près ~t~ années à ~1~ %. **Il faut donc environ $\dfrac{70}{t}$ années à ~t~ %.**

      **Ce n'est pas une démonstration** : on a remplacé des nombres par des nombres proches, sans mesurer l'erreur. Cette erreur grandit avec ~t~. Par exemple, $1.01^{10}\approx1.1046$, alors qu'une année à ~10~ % multiplie la somme par ~1.10~.

4.
   a. On cherche ~t~ tel que $\dfrac{70}{t}=10$. **La règle donne ~7~ % par an.** On calcule la puissance 10 de plusieurs coefficients :

      $$\begin{align*} 1.07^{10} &\approx 1.967 \\ 1.071^{10} &\approx 1.986 \\ 1.072^{10} &\approx 2.004 \end{align*}$$

      Le premier résultat est inférieur à ~2~ : **le taux de ~7~ % ne suffit pas tout à fait**. Le deuxième est aussi inférieur à ~2~, mais le troisième est supérieur à ~2~. Plus le coefficient est grand, plus sa puissance 10 est grande. Le coefficient cherché est donc entre ~1.071~ et ~1.072~. **Le taux cherché est entre ~7.1~ % et ~7.2~ %.**

   b. Les prix sont multipliés par ~1.02~ chaque année. Avec la même somme d'argent, la quantité achetée est donc multipliée par $\dfrac{1}{1.02}$ : c'est l'évolution réciproque. Or $\dfrac{1}{1.02}-1\approx-0.0196$. **Le taux d'évolution annuel est environ $-1.96$ %**, et non $-2$ %.

      En ~35~ ans, la quantité est multipliée ~35~ fois par $\dfrac{1}{1.02}$ :

      $$\dfrac{1}{1.02^{35}}\approx0.500$$

      **En ~35~ ans, la quantité achetée avec ce billet est presque exactement divisée par ~2~.** On dit que le pouvoir d'achat du billet est divisé par ~2~. La règle des 70 donne bien ~70/2=35~.
