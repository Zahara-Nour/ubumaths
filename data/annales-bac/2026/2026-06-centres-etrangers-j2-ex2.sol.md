**Partie A**

1. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   J:0.21
     R:0.7
     \overline{R}:0.3
   M:0.46
     R:0.46
     \overline{R}:0.54
   S:0.33
     R:0.15
     \overline{R}:0.85
   ```
2. On multiplie les probabilités le long du chemin :

   $$\begin{array}{rcl}P(M\cap R)&=&P(M)\times P_M(R)\\
   &=&0{,}46\times0{,}46\\
   &=&0{,}2116\\
   &\approx&0{,}212.\end{array}$$

   **Interprétation :** parmi les habitants âgés d'au moins $15$ ans, environ $21{,}2\,\%$ ont entre $30$ et $59$ ans et ont déjà publié sur ce réseau social.
3.
   1. Les évènements $J$, $M$ et $S$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{l}P(R)\\
      =P(J\cap R)+P(M\cap R)+P(S\cap R)\\
      =0{,}21\times0{,}7+0{,}2116+0{,}33\times0{,}15\\
      =0{,}147+0{,}2116+0{,}0495\\
      =0{,}4081\end{array}$$

      La probabilité cherchée est environ $0{,}408.$
   2. On cherche la probabilité de $S$ sachant $R$ :

      $$P_R(S)=\dfrac{P(S\cap R)}{P(R)}=\dfrac{0{,}0495}{0{,}4081}\approx0{,}121.$$

**Partie B**

1. On interroge $100$ personnes, et chacune a déjà publié avec la probabilité $0{,}41$ : $X$ suit la loi binomiale de paramètres $n=100$ et $p=0{,}41$.
2. « Au moins la moitié » se traduit par $X\geqslant50$. L'évènement contraire est $X\leqslant49$. À la calculatrice :

   $$P(X\geqslant50)=1-P(X\leqslant49)\approx0{,}043.$$
3. L'espérance d'une loi binomiale est $np$ :

   $$E(X)=100\times0{,}41=41.$$

   **Interprétation :** si l'on répète ce sondage un grand nombre de fois, on trouve en moyenne $41$ personnes ayant déjà publié sur ce réseau social parmi $100$ personnes interrogées.

**Partie C**

Les sondages sont faits dans les mêmes conditions. Chaque variable $X_i$ suit donc la loi binomiale de paramètres $100$ et $0{,}41$. De plus, on considère que les variables $X_1,X_2,\ldots,X_{150}$ sont indépendantes, comme le sont les personnes interrogées dans la partie B.

*Remarque :* l'énoncé n'écrit pas cette indépendance, mais elle est nécessaire pour calculer la variance de $Y$.

Pour chacune des variables :

$$E(X_i)=41$$

et

$$V(X_i)=100\times0{,}41\times0{,}59=24{,}19.$$

**Espérance de $Y$.** Par linéarité de l'espérance :

$$E(Y)=\dfrac{1}{150}\times150\times41=41.$$

**Variance de $Y$.** Les variables sont indépendantes, donc la variance de leur somme est la somme de leurs variances. De plus, $V(aX)=a^2\,V(X)$. Donc :

$$V(Y)=\dfrac{1}{150^2}\times150\times24{,}19=\dfrac{24{,}19}{150}.$$

**Conclusion.** Les nombres $37$ et $45$ sont tous les deux à la distance $4$ de $41$. Dire que $37<Y<45$ revient donc à dire que $|Y-41|<4$. L'évènement contraire est $|Y-41|\geqslant4$. D'après l'inégalité de Bienaymé-Tchebychev :

$$P\left(|Y-41|\geqslant4\right)\leqslant\dfrac{V(Y)}{4^2}$$

Or $\dfrac{V(Y)}{4^2}=\dfrac{24{,}19}{150\times16}=\dfrac{24{,}19}{2400}\approx0{,}0101$, qui est inférieur à $0{,}011$. Donc :

$$P(37<Y<45)\geqslant1-0{,}011=0{,}989$$

Cette probabilité est bien strictement supérieure à $98\,\%$.
