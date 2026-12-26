L'idée : quand on change de tranche, le nouveau taux ne s'applique qu'aux euros qui dépassent le seuil. Les euros d'avant sont imposés comme avant.

1.
   a. Avec $29\,900$ €, Léa ne paie rien sur les $12\,000$ premiers euros. Elle paie ~11~ % sur le reste, c'est-à-dire sur $29\,900-12\,000=17\,900$ euros. Or $0.11\times17\,900=1\,969$. **Son impôt est de $1\,969$ €.**
   b. Avec $30\,100$ €, la tranche à ~11~ % est pleine : elle compte $30\,000-12\,000=18\,000$ euros. Il y a en plus ~100~ euros dans la tranche à ~30~ %. L'impôt, en euros, est :

      $$\begin{align*} 0.11\times18\,000+0.30\times100 &= 1\,980+30 \\ &= 2\,010 \end{align*}$$

      **Son nouvel impôt est de $2\,010$ €.**

   c. L'impôt augmente de $2\,010-1\,969=41$ euros. Le revenu augmente de ~200~ euros, et ~200-41=159~. **Il lui reste ~159~ € de plus : elle ne perd pas d'argent.**

2.
   a. Max applique un seul taux à tout le revenu : ~11~ % pour $29\,900$ €, puis ~30~ % pour $30\,100$ €.

      | Revenu (€) | $29\,900$ | $30\,100$ |
      | --- | --- | --- |
      | Impôt selon Max (€) | $3\,289$ | $9\,030$ |
      | Reste selon Max (€) | $26\,611$ | $21\,070$ |

      Par exemple, $0.11\times29\,900=3\,289$ et $29\,900-3\,289=26\,611$.

   b. $26\,611-21\,070=5\,541$. **Selon Max, Léa perdrait $5\,541$ €.** C'est la crainte exprimée par la phrase du début.

      **Max se trompe : le taux de ~30~ % ne s'applique pas à tout le revenu.** Il s'applique seulement aux euros qui dépassent $30\,000$ €. Pour Léa, cela fait ~100~ €, et non $30\,100$ €.

3.
   a. On paie ~11~ % sur la part du revenu qui dépasse $12\,000$ €. Cette part est $x-12\,000$. Donc :

      $$\begin{align*} f(x) &= 0.11(x-12\,000) \\ &= 0.11x-0.11\times12\,000 \\ &= 0.11x-1\,320 \end{align*}$$

   b. Les $30\,000$ premiers euros coûtent $1\,980$ € d'impôt : c'est le calcul $0.11\times18\,000$ de la question 1) b). On paie ensuite ~30~ % sur la part qui dépasse $30\,000$ € :

      $$\begin{align*} f(x) &= 1\,980+0.30(x-30\,000) \\ &= 1\,980+0.30x-9\,000 \\ &= 0.30x-7\,020 \end{align*}$$

   c. On remplace ~x~ par $30\,000$ dans les deux expressions :

      $$\begin{align*} 0.11\times30\,000-1\,320 &= 1\,980 \\ 0.30\times30\,000-7\,020 &= 1\,980 \end{align*}$$

      **On trouve deux fois $1\,980$ € : l'impôt ne fait pas de saut quand on change de tranche.**

      Le coefficient directeur ~0.30~ indique de combien l'impôt augmente quand le revenu augmente de ~1~ €. **Chaque euro gagné en plus coûte ~30~ centimes d'impôt.** C'est le taux marginal, ~30~ %.

4.
   a. On calcule ~x-f(x)~ dans chaque tranche, sans oublier les parenthèses.

      Entre $12\,000$ et $30\,000$ :

      $$\begin{align*} g(x) &= x-(0.11x-1\,320) \\ &= 0.89x+1\,320 \end{align*}$$

      Entre $30\,000$ et $80\,000$ :

      $$\begin{align*} g(x) &= x-(0.30x-7\,020) \\ &= 0.70x+7\,020 \end{align*}$$

      Au-delà de $80\,000$ :

      $$\begin{align*} g(x) &= x-(0.41x-15\,820) \\ &= 0.59x+15\,820 \end{align*}$$

   b. Les coefficients directeurs ~0.89~, ~0.70~ et ~0.59~ sont tous positifs : ~g~ est croissante dans chacune de ces tranches. Dans la première tranche, on ne paie pas d'impôt et ~g(x)=x~ : ~g~ y est croissante aussi. Comme il n'y a pas de saut, ~g~ est croissante partout.

      **Non : avec cet impôt, celui qui gagne plus garde toujours plus.** Mais chaque euro de plus rapporte de moins en moins : ~89~ centimes, puis ~70~, puis ~59~.

   c. On utilise l'expression de la bonne tranche. Par exemple, $f(80\,000)=0.30\times80\,000-7\,020=16\,980$ et $f(100\,000)=0.41\times100\,000-15\,820=25\,180$.

      | $x$ | $12\,000$ | $30\,000$ | $80\,000$ | $100\,000$ |
      | --- | --- | --- | --- | --- |
      | $f(x)$ | $0$ | $1\,980$ | $16\,980$ | $25\,180$ |

      On place les points, on ajoute l'origine, puis on les relie par des segments. Sur le graphique, les deux axes sont en milliers d'euros.

      ```courbe
      x: 0 ; 105
      y: 0 ; 28
      grille: 10 ; 4
      axes: x = revenu (milliers d'€) ; y = impôt (milliers d'€)
      f(x) = 0*x sur [0 ; 12]   bleu
      g(x) = 0.11*x-1.32 sur [12 ; 30]   orange
      h(x) = 0.3*x-7.02 sur [30 ; 80]   violet
      k(x) = 0.41*x-15.82 sur [80 ; 100]   vert
      points: A(12 ; 0), B(30 ; 1.98), C(80 ; 16.98), D(100 ; 25.18)
      taille: moyenne
      description: Courbe faite de quatre segments, un par tranche, de plus en plus raides. Elle relie les points (0 ; 0), A(12 ; 0), B(30 ; 1.98), C(80 ; 16.98) et D(100 ; 25.18).
      ```

      Les segments sont de plus en plus raides : le taux augmente à chaque tranche. Mais ils se suivent sans saut.

5.
   a. $40\,000$ est entre $30\,000$ et $80\,000$. L'impôt est donc :

      $$f(40\,000)=0.30\times40\,000-7\,020=4\,980$$

      On divise l'impôt par le revenu :

      $$\dfrac{4\,980}{40\,000}=0.1245$$

      **L'impôt est de $4\,980$ €, et le taux moyen est ~12.45~ %.** Il est bien plus petit que le taux marginal, ~30~ %, car une grande partie du revenu est imposée à ~0~ % ou à ~11~ %.

   b. L'impôt est égal à ~10~ % du revenu, c'est-à-dire à ~0.10x~. On résout l'équation :

      $$\begin{align*} 0.30x-7\,020 &= 0.10x \\ 0.20x &= 7\,020 \\ x &= 35\,100 \end{align*}$$

      Ce revenu est bien entre $30\,000$ et $80\,000$. L'impôt est $0.10\times35\,100=3\,510$. **Cette personne a un revenu de $35\,100$ € et paie $3\,510$ € d'impôt.**

6.
   a. Pour $30\,000$ €, l'impôt est de $1\,980$ € et l'aide est versée :

      $$30\,000-1\,980+600=28\,620$$

      Pour $30\,100$ €, l'impôt est de $2\,010$ € et il n'y a plus d'aide :

      $$30\,100-2\,010=28\,090$$

      **Il reste $28\,620$ € dans le premier cas et $28\,090$ € dans le second.** Cette fois, en gagnant ~100~ € de plus, on garde ~530~ € de moins !

   b. Au-dessus de $30\,000$ €, il n'y a plus d'aide et il reste $0.70x+7\,020$ euros. On cherche ~x~ tel que :

      $$\begin{align*} 0.70x+7\,020 &\geqslant 28\,620 \\ 0.70x &\geqslant 21\,600 \\ x &\geqslant \dfrac{21\,600}{0.70} \end{align*}$$

      Or $\dfrac{21\,600}{0.70}\approx30\,857.14$. Le premier nombre entier qui convient est $30\,858$. Vérification : $0.70\times30\,858+7\,020=28\,620.60$, alors que $0.70\times30\,857+7\,020=28\,619.90$.

      **Il faut un revenu d'au moins $30\,858$ € pour ne plus rien perdre.**

      **Ce n'est pas la tranche d'impôt qui fait perdre de l'argent : c'est l'aide, qui s'arrête d'un coup.** L'impôt, lui, augmente peu à peu.
