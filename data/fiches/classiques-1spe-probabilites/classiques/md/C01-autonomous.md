Au dix-septième siècle, le chevalier de Méré, homme de lettres, interroge Blaise Pascal sur des problèmes de jeu. On étudie ici deux paris restés célèbres.

Source : lettre de Blaise Pascal à Pierre de Fermat, 29 juillet 1654.

- **Pari 1** : obtenir au moins un ~6~ en lançant ~4~ fois un dé.
- **Pari 2** : obtenir au moins un double ~6~ en lançant ~24~ fois deux dés.

Un joueur affirme : « Les deux paris se valent, car $\dfrac{4}{6}=\dfrac{24}{36}$. »

Les dés sont équilibrés et les lancers sont indépendants. **Rappel** : la probabilité d'une suite de résultats s'obtient en multipliant les probabilités le long du chemin.

1. Expliquer d'où viennent les deux fractions du joueur. En appliquant son raisonnement à ~6~ lancers d'un dé, montrer qu'il est faux.
2. Calculer la probabilité de gagner chacun des deux paris, à ~0.001~ près. Lequel choisir ?
3. Le joueur mise un écu. S'il gagne le pari, il récupère son écu et en reçoit un autre ; sinon, il perd son écu. Calculer l'espérance de son gain net pour chaque pari, puis celle de son gain total s'il fait ~100~ fois le pari 1.
4. Écrire une fonction Python qui renvoie le plus petit nombre de lancers de deux dés donnant plus d'une chance sur deux d'obtenir au moins un double ~6~. Conclure.
