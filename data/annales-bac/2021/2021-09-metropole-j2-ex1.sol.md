1. L'énoncé donne $P(S)=0{,}08$, $P_S(I)=0{,}9$ et $P_{\overline{S}}(I)=0{,}01$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   S:0.08
     I:0.9
     \overline{I}:0.1
   \overline{S}:0.92
     I:0.01
     \overline{I}:0.99
   ```
2.
   1. On cherche la probabilité de $S\,\cap\,I$ :

      $$\begin{array}{rcl}P(S\cap I)&=&P(S)\times P_S(I)\\
      &=&0{,}08\times0{,}9\\
      &=&0{,}072.\end{array}$$
   2. Les évènements $S$ et $\overline{S}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(I)&=&P(S\cap I)+P\left(\overline{S}\,\cap\,I\right)\\
      &=&0{,}072+0{,}92\times0{,}01\\
      &=&0{,}072+0{,}0092\\
      &=&0{,}0812.\end{array}$$
   3. On cherche $P_I(S)$, la probabilité que le message soit un spam sachant qu'il est classé indésirable :

      $$P_I(S)=\dfrac{P(S\cap I)}{P(I)}=\dfrac{0{,}072}{0{,}0812}\approx0{,}89.$$
3.
   1. Le choix des 50 courriels se ramène à un tirage avec remise : on répète 50 fois, de façon indépendante, la même épreuve de Bernoulli. Le succès est « le courriel est un spam », de probabilité $0{,}08$. La variable aléatoire $Z$ compte les succès.

      Donc $Z$ suit la loi binomiale de paramètres $n=50$ et $p=0{,}08$.
   2. L'évènement contraire de « deux au moins sont du spam » est « au plus un est du spam », c'est-à-dire $Z\leqslant1$. À la calculatrice :

      $$P(Z\geqslant2)=1-P(Z\leqslant1)\approx0{,}92.$$
