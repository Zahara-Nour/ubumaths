L'idée : quand on change de tranche, le nouveau taux ne s'applique qu'aux euros qui dépassent le seuil. Les euros d'avant sont imposés comme avant.

1.
   a. Avant l'augmentation, Léa paie ~11~ % sur la part de son revenu qui dépasse $12\,000$ €, c'est-à-dire sur $29\,900-12\,000=17\,900$ euros. Son impôt est $0.11\times17\,900=1\,969$ euros.

      Après l'augmentation, son revenu est de $30\,100$ €. Elle paie ~11~ % sur $18\,000$ euros, puis ~30~ % sur les ~100~ euros qui dépassent $30\,000$ € :

      $$\begin{align*} 0.11\times18\,000+0.30\times100 &= 1\,980+30 \\ &= 2\,010 \end{align*}$$

      L'impôt passe de $1\,969$ € à $2\,010$ € : il augmente de $2\,010-1\,969=41$ euros. Or ~200-41=159~. **Il reste à Léa ~159~ € de plus : elle ne perd pas d'argent.**

   b. Max applique un seul taux à tout le revenu : ~11~ % pour $29\,900$ €, puis ~30~ % pour $30\,100$ €.

      | Revenu (€) | $29\,900$ | $30\,100$ |
      | --- | --- | --- |
      | Impôt selon Max (€) | $3\,289$ | $9\,030$ |
      | Reste selon Max (€) | $26\,611$ | $21\,070$ |

      $26\,611-21\,070=5\,541$. **Selon Max, Léa perdrait $5\,541$ €.** Son erreur : il applique le taux de ~30~ % à tout le revenu. Ce taux s'applique seulement aux euros qui dépassent $30\,000$ €, soit ~100~ € pour Léa.

2.
   a. **Entre ~0~ et $12\,000$, on ne paie pas d'impôt : ~f(x)=0~.**

      Entre $12\,000$ et $30\,000$, on paie ~11~ % sur la part qui dépasse $12\,000$ € :

      $$\begin{align*} f(x) &= 0.11(x-12\,000) \\ &= 0.11x-1\,320 \end{align*}$$

      Entre $30\,000$ et $80\,000$, la tranche à ~11~ % est pleine et coûte $0.11\times18\,000=1\,980$ euros. On ajoute ~30~ % de la part qui dépasse $30\,000$ € :

      $$\begin{align*} f(x) &= 1\,980+0.30(x-30\,000) \\ &= 1\,980+0.30x-9\,000 \\ &= 0.30x-7\,020 \end{align*}$$

      On vérifie aux changements de tranche. Pour $12\,000$ €, la première expression donne ~0~, et la deuxième aussi :

      $$0.11\times12\,000-1\,320=0$$

      Pour $30\,000$ €, la deuxième et la troisième donnent :

      $$\begin{align*} 0.11\times30\,000-1\,320 &= 1\,980 \\ 0.30\times30\,000-7\,020 &= 1\,980 \end{align*}$$

      **Les expressions donnent le même impôt : il n'y a pas de saut quand on change de tranche.** Voici la courbe de ~f~, avec les deux axes en milliers d'euros.

      ```courbe
      x: 0 ; 85
      y: 0 ; 19
      grille: 10 ; 2
      axes: x = revenu (milliers d'€) ; y = impôt (milliers d'€)
      f(x) = 0*x sur [0 ; 12]   bleu
      g(x) = 0.11*x-1.32 sur [12 ; 30]   orange
      h(x) = 0.3*x-7.02 sur [30 ; 80]   violet
      points: A(12 ; 0), B(30 ; 1.98), C(80 ; 16.98)
      taille: moyenne
      description: Courbe faite de trois segments, un par tranche, de plus en plus raides. Elle relie les points (0 ; 0), A(12 ; 0), B(30 ; 1.98) et C(80 ; 16.98).
      ```

   b. Dans la première tranche, ~g(x)=x~. Dans la deuxième :

      $$\begin{align*} g(x) &= x-(0.11x-1\,320) \\ &= 0.89x+1\,320 \end{align*}$$

      Dans la troisième :

      $$\begin{align*} g(x) &= x-(0.30x-7\,020) \\ &= 0.70x+7\,020 \end{align*}$$

      Les coefficients directeurs ~1~, ~0.89~ et ~0.70~ sont positifs : ~g~ est croissante dans chaque tranche. L'impôt ne fait pas de saut, donc ~g~ non plus. **La fonction ~g~ est croissante de ~0~ à $80\,000$ : avec cet impôt, gagner plus laisse toujours plus.** Dans la troisième tranche, chaque euro de plus laisse ~70~ centimes.

3. L'impôt est égal à ~10~ % du revenu, c'est-à-dire à ~0.10x~. Le revenu est dans la troisième tranche, donc $f(x)=0.30x-7\,020$. On résout l'équation :

   $$\begin{align*} 0.30x-7\,020 &= 0.10x \\ 0.20x &= 7\,020 \\ x &= 35\,100 \end{align*}$$

   Ce revenu est bien entre $30\,000$ et $80\,000$. L'impôt est $0.10\times35\,100=3\,510$. **Cette personne a un revenu de $35\,100$ € et paie $3\,510$ € d'impôt.** Son taux marginal est ~30~ %. Il est bien plus grand que son taux moyen, car une grande partie du revenu est imposée à ~0~ % ou à ~11~ %.

4.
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
