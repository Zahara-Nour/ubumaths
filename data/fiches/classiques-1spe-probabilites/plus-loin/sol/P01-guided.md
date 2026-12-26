Tous les trajets ont la même probabilité, mais beaucoup mènent au milieu et très peu mènent aux bords : tout revient donc à compter des trajets.

1.
   a. DGDD a trois rebonds à droite : ~X=3~, et la figure montre que la bille tombe dans la case ~3~. GGDG a un seul rebond à droite : ~X=1~, et la bille tombe dans la case ~1~.

   b. Une bille qui rebondit toujours à gauche tombe dans la case ~0~. Chaque fois que l'on remplace un rebond à gauche par un rebond à droite, la bille arrive une case plus à droite. Avec ~X~ rebonds à droite, elle tombe donc dans la case **numéro ~X~**.

   c. Les rebonds sont indépendants, et chacun a la probabilité $\dfrac{1}{2}$. On multiplie ~n~ facteurs égaux à $\dfrac{1}{2}$ : la probabilité d'un trajet donné est $\dfrac{1}{2^n}$. **Tous les trajets ont la même probabilité.**

2.
   a. Pour ~2~ rebonds, seul GG n'a aucun rebond à droite et seul DD en a deux : $\dbinom{2}{0}=1$ et $\dbinom{2}{2}=1$.

      Pour ~3~ rebonds, on classe les ~8~ trajets selon le nombre de rebonds à droite :

      - aucun : GGG ;
      - un : DGG, GDG, GGD ;
      - deux : DDG, DGD, GDD ;
      - trois : DDD.

      Donc **$\dbinom{3}{0}=1$, $\dbinom{3}{1}=3$, $\dbinom{3}{2}=3$ et $\dbinom{3}{3}=1$**.

   b. Un seul trajet n'a aucun rebond à droite : celui qui va toujours à gauche. Un seul trajet a ~n~ rebonds à droite : celui qui va toujours à droite. Donc $\dbinom{n}{0}=1$ et $\dbinom{n}{n}=1$.

3.
   a. Si le dernier rebond est à droite, il reste ~k-1~ rebonds à droite parmi les ~n-1~ premiers. S'il est à gauche, les ~k~ rebonds à droite sont tous parmi les ~n-1~ premiers.

   b. Il y a donc $\dbinom{n-1}{k-1}$ trajets qui finissent par un rebond à droite, et $\dbinom{n-1}{k}$ qui finissent par un rebond à gauche. Chaque trajet est dans un seul de ces deux groupes, donc on additionne :

      $$\dbinom{n}{k}=\dbinom{n-1}{k-1}+\dbinom{n-1}{k}$$

   c. Les bords valent ~1~. À l'intérieur, on additionne deux nombres voisins de la ligne du dessus : par exemple, $\dbinom{4}{2}=3+3=6$.

      | $n$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ | $k=4$ |
      | --- | --- | --- | --- | --- | --- |
      | $1$ | $1$ | $1$ | | | |
      | $2$ | $1$ | $2$ | $1$ | | |
      | $3$ | $1$ | $3$ | $3$ | $1$ | |
      | $4$ | $1$ | $4$ | $6$ | $4$ | $1$ |

4.
   a. L'événement ~X=k~ est formé des $\dbinom{n}{k}$ trajets qui ont ~k~ rebonds à droite. Chacun a la probabilité $\dfrac{1}{2^n}$. On additionne ces probabilités égales : $P(X=k)=\dfrac{1}{2^n}\dbinom{n}{k}$.

   b. Pour ~n=4~, on divise la ligne ~4~ du triangle par ~2^4=16~ :

      | $k$ | $0$ | $1$ | $2$ | $3$ | $4$ |
      | --- | --- | --- | --- | --- | --- |
      | $P(X=k)$ | $\dfrac{1}{16}$ | $\dfrac{4}{16}$ | $\dfrac{6}{16}$ | $\dfrac{4}{16}$ | $\dfrac{1}{16}$ |

      La case la plus probable est celle du milieu, **la case ~2~**.

   c. On prolonge le triangle de Pascal, ligne par ligne :

      - ligne ~5~ : ~1~, ~5~, ~10~, ~10~, ~5~, ~1~ ;
      - ligne ~6~ : ~1~, ~6~, ~15~, ~20~, ~15~, ~6~, ~1~ ;
      - ligne ~7~ : ~1~, ~7~, ~21~, ~35~, ~35~, ~21~, ~7~, ~1~ ;
      - ligne ~8~ : ~1~, ~8~, ~28~, ~56~, ~70~, ~56~, ~28~, ~8~, ~1~.

      Comme ~2^8=256~ :

      $$\begin{align*} P(X=4) &= \dfrac{70}{256}=\dfrac{35}{128}\approx0.273 \\ P(3\leqslant X\leqslant5) &= \dfrac{56+70+56}{256} \\ &= \dfrac{182}{256}=\dfrac{91}{128}\approx0.711 \end{align*}$$

      **La bille tombe dans l'une des trois cases centrales environ ~7~ fois sur ~10~.**

   d. On divise la ligne ~8~ par ~256~.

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

      Le diagramme est symétrique, haut au milieu et bas sur les bords : il a **la forme d'une cloche**.

   e. On s'attend à $1000\times\dfrac{70}{256}\approx273$ : **environ ~273~ billes dans la case du milieu**. C'est une moyenne : à chaque expérience, le nombre observé change un peu.

5.
   a. $Y_i$ vaut ~1~ avec la probabilité $\dfrac{1}{2}$ et ~0~ avec la probabilité $\dfrac{1}{2}$, donc $E(Y_i)=1\times\dfrac{1}{2}+0\times\dfrac{1}{2}=\dfrac{1}{2}$.

      En additionnant les $Y_i$, on compte ~1~ par rebond à droite : $X=Y_1+Y_2+\ldots+Y_n$. Par linéarité de l'espérance, $E(X)$ est la somme de ~n~ nombres égaux à $\dfrac{1}{2}$ :

      $$E(X)=\dfrac{n}{2}$$

   b. Avec la loi trouvée pour ~n=4~ :

      $$\begin{align*} E(X) &= \dfrac{0\times1+1\times4+2\times6+3\times4+4\times1}{16} \\ &= \dfrac{32}{16}=2 \end{align*}$$

      C'est bien $\dfrac{4}{2}$.

6.
   a. Pour DGDD, on multiplie $p\times(1-p)\times p\times p=p^3(1-p)$. Pour GDDD, on multiplie $(1-p)\times p\times p\times p=p^3(1-p)$. **Les deux probabilités sont égales** : l'ordre des rebonds ne change pas le produit.

   b. Un trajet qui a ~k~ rebonds à droite a ~n-k~ rebonds à gauche. Les rebonds sont indépendants, donc sa probabilité est le produit de ~k~ facteurs ~p~ et de ~n-k~ facteurs ~1-p~, c'est-à-dire $p^k(1-p)^{n-k}$, quel que soit l'ordre. L'événement ~X=k~ est formé de $\dbinom{n}{k}$ trajets de ce type. On additionne leurs probabilités :

      $$P(X=k)=\dbinom{n}{k}p^k(1-p)^{n-k}$$

   c. Pour ~n=4~ et ~p=0.6~, on a ~1-p=0.4~. Par exemple, $P(X=3)=4\times0.6^3\times0.4=0.3456$.

      | $k$ | $P(X=k)$ |
      | --- | --- |
      | $0$ | $1\times0.4^4=0.0256$ |
      | $1$ | $4\times0.6\times0.4^3=0.1536$ |
      | $2$ | $6\times0.6^2\times0.4^2=0.3456$ |
      | $3$ | $4\times0.6^3\times0.4=0.3456$ |
      | $4$ | $1\times0.6^4=0.1296$ |

      La somme de ces probabilités est bien égale à ~1~. On multiplie chaque valeur par sa probabilité (la valeur ~0~ n'apporte rien), puis on additionne :

      $$\begin{align*} E(X) &= 0.1536+0.6912+1.0368+0.5184 \\ &= 2.4 \end{align*}$$

      On retrouve $4\times0.6=2.4$. C'est normal : chaque rebond compte maintenant pour ~0.6~ en moyenne, donc, par linéarité, $E(X)=np$.

7. La bille va à droite lorsque `random()` renvoie un nombre inférieur à ~p~ ; on ajoute alors ~1~ au numéro de la case.

   ```python
   from random import random

   def bille(n, p):
       x = 0
       for i in range(n):
           if random() < p:
               x = x + 1
       return x

   def planche(n, p, b):
       cases = [0] * (n + 1)
       for i in range(b):
           x = bille(n, p)
           cases[x] = cases[x] + 1
       return cases
   ```

   Le résultat change à chaque exécution. Exemple : `planche(8, 0.5, 1000)` a renvoyé `[2, 27, 123, 224, 272, 200, 113, 32, 7]`. La case du milieu contient ici ~272~ billes, un nombre proche des ~273~ attendues.
