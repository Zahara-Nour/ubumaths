On raconte qu'un grand-duc de Toscane posa cette question à Galilée. On lance trois dés équilibrés et on note ~S~ la somme des trois numéros obtenus. Les nombres ~9~ et ~10~ s'écrivent d'autant de façons comme somme de trois nombres de ~1~ à ~6~. Pourtant, les joueurs habitués remarquent que la somme ~10~ sort un peu plus souvent que la somme ~9~. Pourquoi ?

Source : Galilée, Sopra le scoperte dei dadi, dans Le Opere di Galileo Galilei, tome VIII, 1898.

1. Les décompositions, sans tenir compte de l'ordre.
   a. Écrire toutes les façons d'obtenir ~9~ comme somme de trois nombres de ~1~ à ~6~. Par exemple, ~1+2+6~ et ~6+2+1~ ne comptent que pour une façon.
   b. Faire de même pour ~10~.
2. Les issues, en tenant compte de l'ordre. On imagine que les dés sont de trois couleurs différentes. Une issue est un triplet $(a\,;b\,;c)$, dans l'ordre : dé rouge, dé vert, dé bleu.
   a. Combien y a-t-il d'issues ? Pourquoi sont-elles équiprobables ?
   b. Combien d'issues correspondent à la décomposition ~1+2+6~ ? À ~1+4+4~ ? À ~3+3+3~ ?
   c. En déduire $P(S=9)$ et $P(S=10)$. Expliquer le paradoxe.
3. La fonction `total(s)` doit renvoyer le nombre d'issues dont la somme est ~s~. Compléter les pointillés. Que doivent renvoyer `total(9)` et `total(10)` ?

   ```python
   def total(s):
       t = 0
       for a in range(1, 7):
           for b in range(1, 7):
               for c in range(1, 7):
                   if .........:
                       t = t + 1
       return t
   ```

4. Les faces cachées. Sur un dé, la somme de deux faces opposées est toujours ~7~. On regarde maintenant les trois faces posées sur la table.
   a. Exprimer la somme de ces trois faces en fonction de ~S~.
   b. En déduire $P(S=11)$ et $P(S=12)$, sans nouveau dénombrement.
   c. Calculer l'espérance du numéro obtenu avec un dé, puis $E(S)$.
5. Peut-on voir la différence en jouant ? Soit ~Y~ la variable aléatoire qui vaut ~1~ si la somme est ~10~, et ~0~ sinon.
   a. Calculer l'écart entre $P(S=10)$ et $P(S=9)$, puis $E(Y)$ et $V(Y)$.
   b. On répète ~n~ fois le lancer des trois dés. La moyenne des valeurs de ~Y~ est la fréquence de la somme ~10~. **Rappel** : le plus souvent, son écart à $E(Y)$ est inférieur à $\dfrac{2\sigma}{\sqrt{n}}$, où $\sigma$ est l'écart type de ~Y~. Calculer ce nombre pour ~n=1000~. Mille lancers suffisent-ils pour voir la différence ?
   c. À partir de combien de lancers ce nombre est-il inférieur à l'écart de la question 5) a) ?
