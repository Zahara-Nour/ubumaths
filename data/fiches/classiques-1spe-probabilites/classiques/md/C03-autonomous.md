On raconte qu'un grand-duc de Toscane posa cette question à Galilée. On lance trois dés équilibrés et on note ~S~ la somme des trois numéros obtenus. Les nombres ~9~ et ~10~ s'écrivent chacun de ~6~ façons comme somme de trois nombres de ~1~ à ~6~, si l'on ne tient pas compte de l'ordre. Pourtant, les joueurs habitués remarquent que la somme ~10~ sort un peu plus souvent que la somme ~9~.

Source : Galilée, Sopra le scoperte dei dadi, dans Le Opere di Galileo Galilei, tome VIII, 1898.

1. Donner les ~6~ décompositions de ~9~ et les ~6~ décompositions de ~10~. En imaginant des dés de trois couleurs différentes, calculer $P(S=9)$ et $P(S=10)$, puis expliquer le paradoxe.
2. Écrire une fonction Python `total(s)` qui renvoie le nombre d'issues dont la somme est ~s~, à l'aide de trois boucles. Quel résultat doit donner `total(9)` ?
3. Sur un dé, la somme de deux faces opposées est toujours ~7~. En regardant les faces posées sur la table, déterminer $P(S=11)$ et $P(S=12)$ sans nouveau dénombrement. Calculer aussi $E(S)$.
4. Un joueur lance ~n~ fois les trois dés et note la fréquence de la somme ~10~. Soit ~Y~ la variable aléatoire qui vaut ~1~ si la somme est ~10~, et ~0~ sinon, et $\sigma$ son écart type. **Rappel** : le plus souvent, l'écart entre la fréquence observée et $E(Y)$ est inférieur à $\dfrac{2\sigma}{\sqrt{n}}$. À partir de combien de lancers ce nombre est-il inférieur à l'écart entre $P(S=10)$ et $P(S=9)$ ? Mille lancers suffisent-ils pour voir la différence ?
