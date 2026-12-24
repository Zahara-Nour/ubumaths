**Partie A**

1. L'énoncé donne $P(D)=0{,}08$, $P_D(T)=0{,}98$ et $P_{\overline{D}}\left(\overline{T}\right)=0{,}995.$ Sur chaque nœud, la somme des probabilités des branches vaut $1.$

   ```probtree
   D:0.08
     T:0.98
     \overline{T}:0.02
   \overline{D}:0.92
     T:0.005
     \overline{T}:0.995
   ```
2. Les évènements $D$ et $\overline{D}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(D\,\cap\,T)+P\left(\overline{D}\,\cap\,T\right)\\
   &=&0{,}08\times0{,}98+0{,}92\times0{,}005\\
   &=&0{,}0784+0{,}0046\\
   &=&0{,}083.\end{array}$$
3.
   1. On cherche la probabilité de $D$ sachant $T$ :

      $$P_T(D)=\dfrac{P(D\,\cap\,T)}{P(T)}=\dfrac{0{,}0784}{0{,}083}\approx0{,}945.$$

      Un athlète dont le test est positif est dopé avec une probabilité d'environ $0{,}945.$
   2. Le critère du laboratoire porte sur $P_T(D).$ Or $P_T(D)\approx0{,}945$, et $0{,}945<0{,}95.$

      Le critère n'est pas atteint : **le test ne sera pas commercialisé**.

**Partie B**

1.
   1. On répète 5 fois une même épreuve à deux issues : contrôler un athlète, avec pour succès « le test est positif », de probabilité $0{,}103.$ Les athlètes sont choisis au hasard ; on considère que ces contrôles sont indépendants. La variable aléatoire $X$ compte les succès.

      Donc $X$ suit la loi binomiale de paramètres $n=5$ et $p=0{,}103.$
   2. L'espérance d'une loi binomiale est $np$ :

      $$E(X)=5\times0{,}103=0{,}515.$$

      **Interprétation :** si on répète un grand nombre de fois ce contrôle de 5 athlètes, on trouve en moyenne environ $0{,}5$ test positif par contrôle, soit à peu près un test positif pour 10 athlètes contrôlés.
   3. L'évènement contraire de « au moins un test est positif » est « aucun test n'est positif », c'est-à-dire $X=0.$ Chaque test est négatif avec la probabilité $1-0{,}103=0{,}897.$ Donc :

      $$\begin{array}{rcl}P(X\geqslant1)&=&1-P(X=0)\\
      &=&1-0{,}897^5\\
      &\approx&0{,}419.\end{array}$$
2. On note $n$ le nombre d'athlètes contrôlés. Le nombre de tests positifs suit la loi binomiale de paramètres $n$ et $0{,}103.$ Comme à la question précédente, la probabilité qu'au moins un test soit positif est $1-0{,}897^n.$

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{l}1-0{,}897^n\geqslant0{,}75\\
   \iff0{,}897^n\leqslant0{,}25\\
   \iff n\ln(0{,}897)\leqslant\ln(0{,}25)\\
   \iff n\geqslant\dfrac{\ln(0{,}25)}{\ln(0{,}897)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}897)$, qui est négatif.

   Or $\dfrac{\ln(0{,}25)}{\ln(0{,}897)}\approx12{,}75.$ Il faut donc contrôler **au minimum 13 athlètes**.
