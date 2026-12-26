En 1693, Samuel Pepys demande à Isaac Newton lequel de ces trois paris est le plus sûr. Les dés sont équilibrés et ont six faces.

| Pari | Dés lancés | On gagne si l'on obtient |
| --- | --- | --- |
| I | $6$ | au moins un six |
| II | $12$ | au moins deux six |
| III | $18$ | au moins trois six |

On pourrait penser : « Deux fois plus de dés, deux fois plus de six demandés : les chances sont les mêmes. » Est-ce vrai ? Arrondir les probabilités à ~0.0001~ près.

1. Le pari I. On note ~X~ le nombre de six obtenus avec ~6~ dés.
   a. Justifier que ~X~ suit une loi binomiale et donner ses paramètres.
   b. Calculer la probabilité de gagner le pari I.
2. Les paris II et III. On note ~Y~ le nombre de six obtenus avec ~12~ dés, et ~Z~ le nombre de six obtenus avec ~18~ dés.
   a. Donner les lois de ~Y~ et de ~Z~.
   b. Montrer que $P(Y\geqslant 2)=1-\left(\dfrac{5}{6}\right)^{12}-2\left(\dfrac{5}{6}\right)^{11}$, puis en donner une valeur approchée.
   c. Calculer $P(Z=0)$, $P(Z=1)$ et $P(Z=2)$. En déduire la probabilité de gagner le pari III.
   d. Quel est le pari le plus sûr ? Que penser du raisonnement « les chances sont les mêmes » ?
3. Tomber juste. Calculer $P(X=1)$, $P(Y=2)$ et $P(Z=3)$. Que remarque-t-on ?
4. Rendre le pari II aussi sûr. On lance maintenant ~n~ dés, avec $n\geqslant 2$, et on gagne si l'on obtient au moins deux six.
   a. Exprimer la probabilité de gagner en fonction de ~n~.
   b. Expliquer pourquoi cette probabilité ne peut pas baisser quand on ajoute un dé.
   c. À la calculatrice, déterminer le plus petit nombre de dés pour que ce pari soit au moins aussi sûr que le pari I.
5. Et avec encore plus de dés ? Soit ~N~ un entier, $N\geqslant 1$. On lance ~6N~ dés et on gagne si l'on obtient au moins ~N~ six.
   a. Compléter la fonction `proba(n, k)`, qui renvoie la probabilité d'obtenir au moins `k` six avec `n` dés. L'instruction `comb(n, j)` donne le coefficient binomial $\binom{n}{j}$.

      ```python
      from math import comb

      def proba(n, k):
          s = 0
          for j in range(k):
              s = s + .........
          return .........
      ```

   b. Utiliser cette fonction pour calculer la probabilité de gagner quand ~N~ vaut ~1~, ~2~, ~3~, ~4~, ~5~, ~10~, puis ~100~.
   c. Quelle conjecture peut-on faire sur cette probabilité quand ~N~ augmente ?
