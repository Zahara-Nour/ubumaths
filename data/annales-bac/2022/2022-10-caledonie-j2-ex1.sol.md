1.
   1. Un quart des tirs sont à deux points : $P(D)=0{,}25$, donc $P\left(\overline{D}\right)=0{,}75$. L'énoncé donne aussi $P_D(R)=0{,}6$ et $P_{\overline{D}}(R)=0{,}35.$ Sur chaque nœud, la somme des probabilités des branches vaut $1$.

      ```probtree
      D:0.25
        R:0.6
        \overline{R}:0.4
      \overline{D}:0.75
        R:0.35
        \overline{R}:0.65
      ```
   2. On multiplie les probabilités le long du chemin :

      $$\begin{array}{rcl}P\left(\overline{D}\,\cap\,R\right)&=&P\left(\overline{D}\right)\times P_{\overline{D}}(R)\\
      &=&0{,}75\times0{,}35\\
      &=&0{,}2625.\end{array}$$
   3. Les évènements $D$ et $\overline{D}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(R)&=&P(D\cap R)+P\left(\overline{D}\,\cap\,R\right)\\
      &=&0{,}25\times0{,}6+0{,}2625\\
      &=&0{,}15+0{,}2625\\
      &=&0{,}4125.\end{array}$$
   4. On cherche $P_R\left(\overline{D}\right)$, la probabilité que le tir réussi soit à trois points :

      $$P_R\left(\overline{D}\right)=\dfrac{P\left(\overline{D}\,\cap\,R\right)}{P(R)}=\dfrac{0{,}2625}{0{,}4125}$$

      À la calculatrice, cette probabilité vaut environ $0{,}64$.
2.
   1. Pour chaque tir, il y a deux issues : le tir est réussi (succès), avec la probabilité $0{,}35$, ou il est raté.

      On répète cette épreuve de Bernoulli $10$ fois, de façon indépendante. La variable $X$ compte le nombre de succès : elle suit la loi binomiale de paramètres $n=10$ et $p=0{,}35$.
   2. $X$ suit une loi binomiale, donc :

      $$E(X)=np=10\times0{,}35=3{,}5.$$

      **Interprétation :** sur un très grand nombre de séries de $10$ tirs à trois points, Stéphanie réussit en moyenne $3{,}5$ tirs par série.
   3. Il y a $10$ tirs. Rater $4$ tirs ou plus, c'est en réussir $6$ ou moins. On cherche donc $P(X\leqslant6)$. À la calculatrice :

      $$P(X\leqslant6)\approx0{,}97.$$
   4. Rater au plus $4$ tirs, c'est en réussir au moins $6$. On cherche donc $P(X\geqslant6)$. L'évènement contraire est $X\leqslant5$, donc :

      $$P(X\geqslant6)=1-P(X\leqslant5)$$

      À la calculatrice, $P(X\geqslant6)\approx0{,}09$.
3. L'évènement contraire de « réussir au moins un tir » est « rater les $n$ tirs ». Un tir à trois points est raté avec la probabilité $1-0{,}35=0{,}65$. Les tirs sont indépendants, donc la probabilité de réussir au moins un tir est $1-0{,}65^n$.

   On veut $1-0{,}65^n\geqslant0{,}99$, c'est-à-dire $0{,}65^n\leqslant0{,}01$. On utilise la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}65^n\leqslant0{,}01&\iff&n\ln(0{,}65)\leqslant\ln(0{,}01)\\
   &\iff&n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}65)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}65)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}65)}\approx10{,}7$. La valeur minimale de $n$ est donc $11$.
