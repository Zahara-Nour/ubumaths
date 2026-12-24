**Partie A**

1. L'énoncé donne $p(R)=0{,}17$, $p\left(\overline{R}\right)=0{,}83$ et $p_R(A)=0{,}062$. On en déduit $p_R\left(\overline{A}\right)=1-0{,}062=0{,}938$.

   ```probtree
   R:0.17
     A:0.062
     \overline{A}:0.938
   \overline{R}:0.83
     A:...
     \overline{A}:...
   ```

   L'énoncé donne aussi $p(A)=0{,}09$, mais cette probabilité ne se place pas sur une branche.
2.
   1. On cherche la probabilité de $R\cap A$ :

      $$\begin{array}{rcl}p(R\cap A)&=&p(R)\times p_R(A)\\
      &=&0{,}17\times0{,}062\\
      &=&0{,}010\,54.\end{array}$$
   2. Les évènements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$p(A)=p(R\cap A)+p\left(\overline{R}\,\cap\,A\right)$$

      Donc :

      $$\begin{array}{rcl}p\left(\overline{R}\,\cap\,A\right)&=&0{,}09-0{,}010\,54\\
      &=&0{,}079\,46.\end{array}$$
   3. On cherche la probabilité de $A$ sachant $\overline{R}$ :

      $$p_{\overline{R}}(A)=\dfrac{p\left(\overline{R}\,\cap\,A\right)}{p\left(\overline{R}\right)}=\dfrac{0{,}079\,46}{0{,}83}$$

      Donc $p_{\overline{R}}(A)\approx0{,}0957$.

      Cette valeur, et son complément $0{,}9043$, permettent de compléter les deux dernières branches de l'arbre.

**Partie B**

1. On répète 100 fois la même épreuve : interroger un enfant. Ces épreuves sont identiques et indépendantes, car le choix se ramène à des tirages avec remise. Chaque épreuve a deux issues : l'enfant est atteint d'allergie alimentaire (succès, de probabilité $0{,}09$) ou il ne l'est pas.

   La variable $X$ compte les succès : elle suit la loi binomiale de paramètres $n=100$ et $p=0{,}09$.
2. L'évènement contraire de « au moins 10 enfants » est « au plus 9 enfants » :

   $$P(X\geqslant10)=1-P(X\leqslant9)$$

   À la calculatrice, $P(X\geqslant10)\approx0{,}4125$.

**Partie C**

1. $M_{20}$ est la moyenne des âges d'apparition des premiers symptômes allergiques chez les 20 enfants de l'échantillon.
2. Par linéarité de l'espérance :

   $$E(M_{20})=\dfrac{1}{20}\left(E(A_1)+\ldots+E(A_{20})\right)$$

   Chacune des 20 espérances vaut $4$, donc :

   $$E(M_{20})=\dfrac{20\times4}{20}=4.$$

   Les variables $A_1$, …, $A_{20}$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances. De plus, $V(aX)=a^2V(X)$ :

   $$V(M_{20})=\dfrac{1}{20^2}\left(V(A_1)+\ldots+V(A_{20})\right)$$

   Chacune des 20 variances vaut $2{,}25$, donc :

   $$V(M_{20})=\dfrac{20\times2{,}25}{20^2}=\dfrac{2{,}25}{20}=0{,}1125.$$
3. L'évènement $2<M_{20}<6$ signifie que l'écart entre $M_{20}$ et son espérance $4$ est strictement inférieur à $2$, c'est-à-dire $|M_{20}-4|<2$. Son évènement contraire est $|M_{20}-4|\geqslant2$.

   On applique l'inégalité de concentration avec $\delta=2$ :

   $$P\left(|M_{20}-4|\geqslant2\right)\leqslant\dfrac{2{,}25}{20\times2^2}$$

   Or $\dfrac{2{,}25}{80}=0{,}028\,125$. On passe à l'évènement contraire :

   $$P(2<M_{20}<6)\geqslant1-0{,}028\,125$$

   Le membre de droite vaut $0{,}971\,875$, qui est strictement supérieur à $0{,}97$. On a donc bien $P(2<M_{20}<6)>0{,}97$.

   **Interprétation :** pour un échantillon de 20 enfants allergiques choisis au hasard, la probabilité que l'âge moyen d'apparition des premiers symptômes soit compris entre 2 ans et 6 ans est supérieure à $0{,}97$.
