Au dix-septième siècle, le chevalier de Méré, homme de lettres, interroge Blaise Pascal sur des problèmes de jeu. On étudie ici deux paris restés célèbres.

Source : lettre de Blaise Pascal à Pierre de Fermat, 29 juillet 1654.

- **Pari 1** : obtenir au moins un ~6~ en lançant ~4~ fois un dé.
- **Pari 2** : obtenir au moins un double ~6~ en lançant ~24~ fois deux dés.

Un joueur raisonne ainsi : « Pour le pari 1, j'ai une chance sur ~6~ à chaque lancer, donc $\dfrac{4}{6}$ en ~4~ lancers. Pour le pari 2, j'ai une chance sur ~36~ à chaque lancer, donc $\dfrac{24}{36}$ en ~24~ lancers. »

Les dés sont équilibrés et les lancers sont indépendants. **Rappel** : la probabilité d'une suite de résultats s'obtient en multipliant les probabilités le long du chemin.

1. Le raisonnement du joueur.
   a. Selon lui, l'un des deux paris est-il plus avantageux que l'autre ?
   b. Que donnerait son raisonnement pour ~6~ lancers d'un dé ? Que peut-on en conclure ?
2. Le pari 1.
   a. Quel est l'événement contraire de « obtenir au moins un ~6~ » ? Calculer sa probabilité.
   b. En déduire la probabilité $p_1$ de gagner le pari 1. Donner la fraction, puis une valeur approchée à ~0.001~ près.
   c. Calculer la probabilité d'obtenir un ~6~ au premier lancer, puis aucun ~6~ aux trois autres. En déduire la probabilité d'obtenir **exactement** un ~6~ en ~4~ lancers.
3. Le pari 2.
   a. On lance une fois deux dés. Quelle est la probabilité de ne pas obtenir un double ~6~ ?
   b. En déduire la probabilité $p_2$ de gagner le pari 2, à ~0.001~ près.
   c. Pour chaque pari, a-t-on plus d'une chance sur deux de gagner ?
4. Le bilan du joueur. Il mise un écu. S'il gagne le pari, il récupère son écu et en reçoit un autre ; sinon, il perd son écu. On note ~p~ la probabilité de gagner le pari et ~G~ le gain net, en écus.
   a. Donner la loi de ~G~, puis montrer que $E(G)=2p-1$.
   b. Calculer cette espérance pour chacun des deux paris. Interpréter les signes.
   c. Le joueur fait ~100~ fois le pari 1. Quelle est l'espérance de son gain total ?
5. Combien de lancers de deux dés faut-il, au minimum, pour avoir plus d'une chance sur deux d'obtenir au moins un double ~6~ ? Compléter la fonction ci-dessous pour qu'elle réponde à cette question, puis l'exécuter.

   ```python
   def minimum():
       n = 1
       while .........:
           n = n + 1
       return n
   ```
