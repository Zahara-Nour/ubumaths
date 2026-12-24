**Partie A**

1. Le reste des patients est en réanimation : $P(R)=1-0{,}69-0{,}26=0{,}05$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   M:0.69
     I:0.068
     \overline{I}:0.932
   C:0.26
     I:0.075
     \overline{I}:0.925
   R:0.05
     I:0.24
     \overline{I}:0.76
   ```
2. Chaque patient est dans un seul des trois services : les évènements $M$, $C$ et $R$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$P(I)=P(M\,\cap\,I)+P(C\,\cap\,I)+P(R\,\cap\,I)$$

   On calcule chaque terme en multipliant les probabilités le long du chemin :

   $$\begin{array}{rcl}P(M\,\cap\,I)&=&0{,}69\times0{,}068=0{,}046\,92\\
   P(C\,\cap\,I)&=&0{,}26\times0{,}075=0{,}019\,5\\
   P(R\,\cap\,I)&=&0{,}05\times0{,}24=0{,}012\end{array}$$

   Donc $P(I)=0{,}046\,92+0{,}019\,5+0{,}012=0{,}078\,42$.
3. On cherche la probabilité de $R$ sachant $\overline{I}$. On calcule d'abord :

   $$\begin{array}{rcl}P\left(\overline{I}\right)&=&1-0{,}078\,42=0{,}921\,58\\
   P\left(R\,\cap\,\overline{I}\right)&=&0{,}05\times0{,}76=0{,}038\end{array}$$

   Donc :

   $$P_{\overline{I}}(R)=\dfrac{P\left(R\,\cap\,\overline{I}\right)}{P\left(\overline{I}\right)}=\dfrac{0{,}038}{0{,}921\,58}\approx0{,}041.$$

**Partie B**

1. Pour chaque patient de l'échantillon, il y a deux issues : il est atteint par une infection (succès), avec la probabilité $0{,}078$, ou il ne l'est pas. C'est une épreuve de Bernoulli.

   Le choix de l'échantillon est assimilé à un tirage avec remise : on répète donc $n$ fois cette épreuve, de façon identique et indépendante. $X_n$ compte le nombre de succès.

   $X_n$ suit donc la loi binomiale de paramètres $n$ et $p=0{,}078$.
2.
   1. L'évènement contraire de « au moins un patient est atteint » est « aucun patient n'est atteint », c'est-à-dire $X_n=0$. Un patient n'est pas atteint avec la probabilité $1-0{,}078=0{,}922$, donc :

      $$p_n=1-P(X_n=0)=1-0{,}922^n.$$
   2. On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{rcl}p_n\geqslant0{,}99&\iff&0{,}922^n\leqslant0{,}01\\
      &\iff&n\ln(0{,}922)\leqslant\ln(0{,}01)\\
      &\iff&n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}922)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}922)$, qui est négatif.

      Or $\dfrac{\ln(0{,}01)}{\ln(0{,}922)}\approx56{,}7$. La plus petite valeur de $n$ est donc $57$.
3.
   1. $X_n$ suit une loi binomiale, donc $E(X_n)=0{,}078\,n$. Par linéarité de l'espérance :

      $$E(R_n)=\dfrac{1}{n}E(X_n)=\dfrac{0{,}078\,n}{n}=0{,}078.$$
   2. Soit $X$ une variable aléatoire d'espérance $\mu$ et de variance $V$. Pour tout réel $\delta$ strictement positif :

      $$P\left(\left|X-\mu\right|\geqslant\delta\right)\leqslant\dfrac{V}{\delta^2}.$$
   3. On applique cette inégalité à $R_n$, d'espérance $0{,}078$, avec $\delta=0{,}1$ :

      $$P\left(\left|R_n-0{,}078\right|\geqslant0{,}1\right)\leqslant\dfrac{V(R_n)}{0{,}1^2}$$

      Ici $\dfrac{V(R_n)}{0{,}1^2}=\dfrac{0{,}071\,916}{0{,}01\,n}=\dfrac{7{,}1916}{n}$, et $7{,}1916\leqslant7{,}2$. Donc :

      $$P\left(\left|R_n-0{,}078\right|\geqslant0{,}1\right)\leqslant\dfrac{7{,}2}{n}.$$
   4. Pour $n=500$, l'inégalité précédente donne :

      $$P\left(\left|R_{500}-0{,}078\right|\geqslant0{,}1\right)\leqslant\dfrac{7{,}2}{500}=0{,}0144.$$

      Dans un échantillon de $500$ patients, la proportion de patients infectés s'écarte donc de $0{,}078$ d'au moins $0{,}1$ avec une probabilité d'au plus $1{,}44\,\%$.

      Or la proportion observée est $0{,}2$ : l'écart est $0{,}2-0{,}078=0{,}122$, plus grand que $0{,}1$. Une telle situation a moins de $1{,}5\,\%$ de chances de se produire : elle peut être considérée comme exceptionnelle.
