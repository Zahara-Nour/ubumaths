**Partie I**

1. D'après l'énoncé, $p(D)=0{,}05$, $p_D(T)=0{,}98$ et $p_{\overline{D}}\left(\overline{T}\right)=0{,}97$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   D:0.05
     T:0.98
     \overline{T}:0.02
   \overline{D}:0.95
     T:0.03
     \overline{T}:0.97
   ```
2.
   1. On cherche la probabilité de $D\,\cap\,T$ :

      $$\begin{array}{rcl}p(D\,\cap\,T)&=&p(D)\times p_D(T)\\
      &=&0{,}05\times0{,}98\\
      &=&0{,}049.\end{array}$$
   2. Les évènements $D$ et $\overline{D}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}p(T)&=&p(D\,\cap\,T)+p\left(\overline{D}\;\cap\;T\right)\\
      &=&0{,}049+0{,}95\times0{,}03\\
      &=&0{,}049+0{,}0285\\
      &=&0{,}0775.\end{array}$$
3. La valeur prédictive positive est la probabilité de $D$ sachant $T$ :

   $$p_T(D)=\dfrac{p(D\,\cap\,T)}{p(T)}=\dfrac{0{,}049}{0{,}0775}\approx0{,}632$$

   Ce nombre est inférieur à $0{,}95$ : **le test n'est pas efficace**.

   *Remarque :* les pièces non défectueuses sont si nombreuses que, malgré un taux d'erreur de $3\,\%$, plus d'un tiers des tests positifs concernent des pièces en bon état.

**Partie II**

1. On choisit $20$ pièces. Le choix est assimilé à un tirage avec remise : les $20$ épreuves sont donc identiques et indépendantes. Chacune a deux issues, « la pièce est défectueuse » (succès, de probabilité $0{,}05$) ou « la pièce n'est pas défectueuse ».

   La variable aléatoire $X$ compte le nombre de succès : elle suit la loi binomiale de paramètres $n=20$ et $p=0{,}05$.
2. L'évènement contraire de « au moins une pièce est défectueuse » est « aucune pièce n'est défectueuse », c'est-à-dire $X=0$. Chaque pièce n'est pas défectueuse avec la probabilité $0{,}95$, donc :

   $$\begin{array}{rcl}p(X\geqslant1)&=&1-p(X=0)\\
   &=&1-0{,}95^{20}\end{array}$$

   À la calculatrice, $p(X\geqslant1)\approx0{,}64$.
3. $X$ suit une loi binomiale, donc $E(X)=n\times p=20\times0{,}05=1$.

   **Interprétation :** sur un grand nombre d'échantillons de $20$ pièces, il y a en moyenne une pièce défectueuse par échantillon.
