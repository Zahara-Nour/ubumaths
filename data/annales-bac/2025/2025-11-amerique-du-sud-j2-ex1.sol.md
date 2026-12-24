**Partie A**

1. L'évènement $S$ est « Abel réussit son premier service ». Son contraire $\overline{S}$ est « Abel rate son premier service ».

   L'énoncé donne $P(S)=0{,}7$, $P_S(G)=0{,}8$ et $P_{\overline{S}}(G)=0{,}45$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   S:0.7
     G:0.8
     \overline{G}:0.2
   \overline{S}:0.3
     G:0.45
     \overline{G}:0.55
   ```
2. On utilise l'arbre :

   $$P(S\cap G)=P(S)\times P_S(G)=0{,}7\times0{,}8=0{,}56.$$
3. Les évènements $S$ et $\overline{S}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(G)&=&P(S\cap G)+P\left(\overline{S}\,\cap\,G\right)\\
   &=&0{,}56+0{,}3\times0{,}45\\
   &=&0{,}56+0{,}135\\
   &=&0{,}695.\end{array}$$
4. On cherche la probabilité de $S$ sachant $G$ :

   $$P_G(S)=\dfrac{P(S\cap G)}{P(G)}=\dfrac{0{,}56}{0{,}695}\approx0{,}806.$$
5. On compare $P_S(G)$ et $P(G)$. On a $P_S(G)=0{,}8$ et $P(G)=0{,}695$ : ces probabilités sont différentes.

   Les évènements $S$ et $G$ **ne sont pas indépendants** : réussir son premier service augmente la probabilité qu'Abel gagne le point.

**Partie B**

1.
   1. On répète 20 fois la même épreuve de Bernoulli : tester une balle. Le succès est « la balle est conforme », de probabilité $0{,}85$. Les tests sont assimilés à un tirage avec remise, donc ils sont indépendants.

      La variable $X$ compte le nombre de succès : elle suit la loi binomiale de paramètres $n=20$ et $p=0{,}85$.
   2. À la calculatrice, $P(X\leqslant18)\approx0{,}824$.
   3. Au moins deux balles ne sont pas conformes lorsqu'il y a au plus 18 balles conformes. La probabilité cherchée est donc $P(X\leqslant18)$, soit environ $0{,}824$.
   4. L'espérance d'une loi binomiale est $np$, donc $E(X)=20\times0{,}85=17$.
2.
   1. On note $S_n=X_1+X_2+\ldots+X_n$ : on a $M_n=\dfrac{S_n}{n}$. Chaque variable $X_i$ suit la loi de Bernoulli de paramètre $0{,}85$, donc $E(X_i)=0{,}85$ et $V(X_i)=0{,}85\times0{,}15=0{,}1275$.

      **Espérance.** Par linéarité de l'espérance :

      $$E(M_n)=\dfrac{1}{n}E(S_n)=\dfrac{n\times0{,}85}{n}=0{,}85.$$

      **Variance.** Les variables $X_i$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances. Ainsi $V(S_n)=n\times0{,}1275$. De plus, $V(aX)=a^2V(X)$, donc :

      $$V(M_n)=\dfrac{1}{n^2}V(S_n)=\dfrac{0{,}1275}{n}.$$
   2. **Inégalité de Bienaymé-Tchebychev.** Soit $Z$ une variable aléatoire d'espérance $\mu$ et de variance $V$. Pour tout réel $\delta>0$ :

      $$P\left(\left|Z-\mu\right|\geqslant\delta\right)\leqslant\dfrac{V}{\delta^2}.$$

      Soit $n$ un entier naturel non nul. On applique cette inégalité à $M_n$ avec $\delta=0{,}1$. Comme $\dfrac{0{,}1275}{n\times0{,}1^2}=\dfrac{12{,}75}{n}$, on obtient :

      $$P\left(\left|M_n-0{,}85\right|\geqslant0{,}1\right)\leqslant\dfrac{12{,}75}{n}$$

      L'évènement $0{,}75<M_n<0{,}95$ s'écrit $\left|M_n-0{,}85\right|<0{,}1$ : c'est le contraire de l'évènement précédent. Donc :

      $$P(0{,}75<M_n<0{,}95)\geqslant1-\dfrac{12{,}75}{n}.$$
   3. D'après la question précédente, la probabilité est supérieure à $0{,}9$ dès que $1-\dfrac{12{,}75}{n}>0{,}9$. On résout cette inéquation, avec $n>0$ :

      $$\begin{array}{rcl}1-\dfrac{12{,}75}{n}>0{,}9&\iff&0{,}1>\dfrac{12{,}75}{n}\\
      &\iff&n>127{,}5\end{array}$$

      L'entier $n=128$ convient. Tout entier plus grand convient aussi.
