Tous les trajets ont la même probabilité, mais beaucoup mènent au milieu et très peu mènent aux bords : tout revient donc à compter des trajets.

1. On classe les ~8~ trajets de ~3~ rebonds selon le nombre de rebonds à droite :

   - aucun : GGG ;
   - un : DGG, GDG, GGD ;
   - deux : DDG, DGD, GDD ;
   - trois : DDD.

   La ligne ~3~ du triangle est donc **~1~, ~3~, ~3~, ~1~**.

   Pour ~n~ rebonds, un seul trajet va toujours à gauche et un seul va toujours à droite : $\dbinom{n}{0}=1$ et $\dbinom{n}{n}=1$.

2. On considère les trajets de ~n~ rebonds dont ~k~ à droite.

   - Si le dernier rebond est à droite, les ~n-1~ premiers en contiennent ~k-1~ à droite : il y a $\dbinom{n-1}{k-1}$ trajets de ce type.
   - Si le dernier rebond est à gauche, les ~n-1~ premiers en contiennent ~k~ à droite : il y a $\dbinom{n-1}{k}$ trajets de ce type.

   Chaque trajet est dans un seul de ces deux groupes, donc on additionne :

   $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   Les bords du triangle valent ~1~. À l'intérieur, chaque nombre est la somme de deux nombres voisins de la ligne du dessus :

   - ligne ~4~ : ~1~, ~4~, ~6~, ~4~, ~1~ ;
   - ligne ~5~ : ~1~, ~5~, ~10~, ~10~, ~5~, ~1~ ;
   - ligne ~6~ : ~1~, ~6~, ~15~, ~20~, ~15~, ~6~, ~1~ ;
   - ligne ~7~ : ~1~, ~7~, ~21~, ~35~, ~35~, ~21~, ~7~, ~1~ ;
   - ligne ~8~ : ~1~, ~8~, ~28~, ~56~, ~70~, ~56~, ~28~, ~8~, ~1~.

3. **Loi de ~X~.** Les rebonds sont indépendants, donc chaque trajet a la probabilité $\dfrac{1}{2^n}$, produit de ~n~ facteurs égaux à $\dfrac{1}{2}$. L'événement ~X=k~ est formé de $\dbinom{n}{k}$ trajets. Pour tout entier ~k~ de ~0~ à ~n~ :

   $$P(X=k)=\dfrac{1}{2^n}\dbinom{n}{k}$$

   **Cas ~n=8~.** Comme ~2^8=256~ :

   $$\begin{align*} P(X=4) &= \dfrac{70}{256}=\dfrac{35}{128}\approx0.273 \\ P(3\leqslant X\leqslant5) &= \dfrac{56+70+56}{256} \\ &= \dfrac{182}{256}=\dfrac{91}{128}\approx0.711 \end{align*}$$

   ```barres
   titre: Loi de X pour n = 8
   axes: valeur de X ; probabilité (en %)
   0 = 0.4 %
   1 = 3.1 %
   2 = 10.9 %
   3 = 21.9 %
   4 = 27.3 %
   5 = 21.9 %
   6 = 10.9 %
   7 = 3.1 %
   8 = 0.4 %
   valeurs: oui
   ```

   Le diagramme est symétrique, haut au milieu et bas sur les bords : il a la forme d'une cloche. **La case la plus probable est celle du milieu.** Avec ~1000~ billes, on y attend $1000\times\dfrac{70}{256}\approx273$ billes, soit **environ ~273~**.

   **Espérance.** Pour chaque rangée ~i~, on note $Y_i$ la variable aléatoire qui vaut ~1~ si le rebond est à droite et ~0~ sinon. Alors $E(Y_i)=\dfrac{1}{2}$ et $X=Y_1+Y_2+\ldots+Y_n$. Par linéarité de l'espérance :

   $$E(X)=\dfrac{n}{2}$$

4. Un trajet qui a ~k~ rebonds à droite a ~n-k~ rebonds à gauche. Les rebonds sont indépendants, donc sa probabilité est $p^k(1-p)^{n-k}$, quel que soit l'ordre des rebonds. Il y a $\dbinom{n}{k}$ trajets de ce type, et on additionne leurs probabilités :

   $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

   Pour ~n=4~ et ~p=0.6~ :

   | $k$ | $P(X=k)$ |
   | --- | --- |
   | $0$ | $1\times0.4^4=0.0256$ |
   | $1$ | $4\times0.6\times0.4^3=0.1536$ |
   | $2$ | $6\times0.6^2\times0.4^2=0.3456$ |
   | $3$ | $4\times0.6^3\times0.4=0.3456$ |
   | $4$ | $1\times0.6^4=0.1296$ |

   Chaque rebond compte maintenant pour ~0.6~ en moyenne. Par linéarité, **$E(X)=4\times0.6=2.4$**, ce que confirme le calcul avec la loi.

   Pour la simulation, `random()` renvoie un nombre au hasard entre ~0~ et ~1~ : il est inférieur à ~p~ avec la probabilité ~p~.

   ```python
   from random import random

   def planche(n, p, b):
       cases = [0] * (n + 1)
       for i in range(b):
           x = 0
           for j in range(n):
               if random() < p:
                   x = x + 1
           cases[x] = cases[x] + 1
       return cases
   ```

   Le résultat change à chaque exécution. Exemple : `planche(8, 0.5, 1000)` a renvoyé `[2, 27, 123, 224, 272, 200, 113, 32, 7]`. La case du milieu contient ici ~272~ billes, un nombre proche des ~273~ attendues.
