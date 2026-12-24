**Partie A**

1. Parmi les moins de 35 ans, 68 % utilisent leur vélo uniquement pour leurs loisirs, donc $P_J(T)=1-0{,}68=0{,}32$. De même, $P\left(\overline{J}\right)=1-0{,}21=0{,}79$. On représente la situation par un arbre pondéré :

   ```probtree
   J:0.21
     T:0.32
     \overline{T}:0.68
   \overline{J}:0.79
     T:0.2
     \overline{T}:0.8
   ```

   On cherche la probabilité de $J\cap T$ :

   $$\begin{array}{rcl}P(J\cap T)&=&P(J)\times P_J(T)\\
   &=&0{,}21\times0{,}32\\
   &=&0{,}0672.\end{array}$$
2. Les évènements $J$ et $\overline{J}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(J\cap T)+P\left(\overline{J}\,\cap\,T\right)\\
   &=&0{,}0672+0{,}79\times0{,}2\\
   &=&0{,}0672+0{,}158\\
   &=&0{,}2252.\end{array}$$
3. On sait que la personne utilise son vélo dans ses déplacements professionnels. On cherche donc la probabilité de $J$ sachant $T$ :

   $$P_T(J)=\dfrac{P(J\cap T)}{P(T)}=\dfrac{0{,}0672}{0{,}2252}\approx0{,}298.$$

   La probabilité que cet habitant ait moins de 35 ans est bien $0{,}30$ à $10^{-2}$ près.

**Partie B**

1. On répète 120 fois, de manière identique et indépendante (le tirage est assimilé à un tirage avec remise), une épreuve de Bernoulli dont le succès est « la personne a moins de 35 ans », de probabilité $0{,}3$. La variable aléatoire $X$ compte les succès : elle suit la loi binomiale de paramètres $n=120$ et $p=0{,}3$.
2. L'évènement contraire de « $X\geqslant50$ » est « $X\leqslant49$ ». À la calculatrice, $P(X\leqslant49)\approx0{,}9956$, donc :

   $$P(X\geqslant50)=1-P(X\leqslant49)\approx0{,}004.$$

   La probabilité qu'au moins 50 des 120 personnes aient moins de 35 ans est d'environ $0{,}004$.
