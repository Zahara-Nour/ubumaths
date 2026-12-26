Au jeu de pierre-feuille-ciseaux, deux joueurs montrent un geste en même temps. La pierre bat les ciseaux, les ciseaux battent la feuille et la feuille bat la pierre. Si les deux gestes sont les mêmes, il y a égalité.

Léa et Max jouent sans se concerter : leurs choix sont indépendants. Pour une manche, on note ~G~ l'évènement « Léa gagne », ~N~ l'évènement « il y a égalité » et ~F~ l'évènement « Léa joue feuille ».

1. Deux joueurs au hasard. Chacun choisit chaque geste avec la probabilité $\dfrac{1}{3}$.
   a. Recopier et compléter le tableau avec le résultat de la manche : « Léa », « Max » ou « égalité ». Les gestes de Léa sont en lignes, ceux de Max en colonnes. Quelle est la probabilité de chacune des ~9~ issues ?

      | Léa / Max | pierre | feuille | ciseaux |
      | --- | --- | --- | --- |
      | pierre | $\ldots$ | $\ldots$ | $\ldots$ |
      | feuille | $\ldots$ | $\ldots$ | $\ldots$ |
      | ciseaux | $\ldots$ | $\ldots$ | $\ldots$ |

   b. Calculer $P(G)$ et $P(N)$. Le jeu est-il équitable ?
   c. Calculer $P(F)$ et $P(F\cap G)$. Les évènements ~F~ et ~G~ sont-ils indépendants ? Interpréter.
2. Max a une habitude. Il joue pierre avec la probabilité $\dfrac{1}{2}$, feuille avec la probabilité $\dfrac{1}{4}$ et ciseaux avec la probabilité $\dfrac{1}{4}$. Léa ne le sait pas : elle joue encore au hasard.
   a. Recopier et compléter l'arbre : d'abord le geste de Léa, puis celui de Max. On abrège les gestes : Pi, Fe, Ci.

      ```probtree
      Pi:...
        Pi:...
        Fe:...
        Ci:...
      Fe:...
        Pi:...
        Fe:...
        Ci:...
      Ci:...
        Pi:...
        Fe:...
        Ci:...
      ```

   b. Repérer les chemins où Léa gagne, puis calculer $P(G)$.
   c. Donner $P_F(G)$. Les évènements ~F~ et ~G~ sont-ils encore indépendants ? Léa découvre l'habitude de Max : que doit-elle jouer ?
3. Trois manches. Les deux joueurs jouent de nouveau au hasard, comme à la question 1). Les trois manches sont indépendantes.
   a. Construire un arbre à trois niveaux, avec les évènements ~G~ et $\overline{G}$ à chaque manche.
   b. Calculer la probabilité que Léa gagne les trois manches, puis la probabilité qu'elle en gagne au moins une.
   c. Calculer la probabilité qu'elle gagne exactement deux manches.
4. On rejoue les égalités. Les deux joueurs jouent toujours au hasard. Quand il y a égalité, on rejoue la manche, jusqu'à avoir un gagnant.
   a. Calculer $P_{\overline{N}}(G)$, la probabilité que Léa gagne une manche sachant qu'il n'y a pas égalité. Interpréter.
   b. Calculer la probabilité d'avoir quatre égalités de suite. Est-ce fréquent ?
