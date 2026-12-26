**Partie A**

1. L'énoncé donne $P(M)=0{,}7$, $P_M(T)=0{,}97$ et $P_{\overline{M}}\left(\overline{T}\right)=0{,}95$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   M:0.7
     T:0.97
     \overline{T}:0.03
   \overline{M}:0.3
     T:0.05
     \overline{T}:0.95
   ```
2. On cherche la probabilité de $M\cap T$ :

   $$\begin{array}{rcl}P(M\cap T)&=&P(M)\times P_M(T)\\
   &=&0{,}7\times0{,}97\\
   &=&0{,}679.\end{array}$$
3. Les évènements $M$ et $\overline{M}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(M\cap T)+P\left(\overline{M}\,\cap\,T\right)\\
   &=&0{,}679+0{,}3\times0{,}05\\
   &=&0{,}679+0{,}015\\
   &=&0{,}694.\end{array}$$
4. La valeur prédictive positive est la probabilité de $M$ sachant $T$ :

   $$P_T(M)=\dfrac{P(M\cap T)}{P(T)}=\dfrac{0{,}679}{0{,}694}\approx0{,}978.$$
5.
   1. La « valeur prédictive négative du test » est la probabilité que le coyote ne soit pas malade sachant que son test est négatif, c'est-à-dire $P_{\overline{T}}\left(\overline{M}\right)$.

      On calcule d'abord $P\left(\overline{M}\,\cap\,\overline{T}\right)=0{,}3\times0{,}95=0{,}285$, puis $P\left(\overline{T}\right)=1-0{,}694=0{,}306$.

      Donc :

      $$P_{\overline{T}}\left(\overline{M}\right)=\dfrac{0{,}285}{0{,}306}\approx0{,}931.$$
   2. On a $0{,}978>0{,}931$ : la valeur prédictive positive est plus grande que la valeur prédictive négative.

      **Interprétation :** le résultat du test est plus fiable lorsqu'il est positif que lorsqu'il est négatif. Un coyote dont le test est positif est malade dans environ $97{,}8\,\%$ des cas. Un coyote dont le test est négatif n'est pas malade dans environ $93{,}1\,\%$ des cas seulement.

**Partie B**

1.
   1. On répète $5$ fois, de façon indépendante car le choix est assimilé à un tirage avec remise, la même épreuve à deux issues : le test du coyote est positif (succès, de probabilité $0{,}694$) ou négatif. La variable $X$ compte le nombre de succès. Elle suit donc la loi binomiale de paramètres $n=5$ et $p=0{,}694$.
   2. On cherche la probabilité de l'évènement $X=1$ :

      $$P(X=1)=\binom{5}{1}\times0{,}694\times0{,}306^4\approx0{,}03.$$
   3. « Au moins quatre » se traduit par $X\geqslant4$. À la calculatrice :

      $$P(X\geqslant4)=P(X=4)+P(X=5)\approx0{,}516$$

      Cette probabilité est supérieure à $0{,}5$ : l'affirmation du vétérinaire est **vraie**.
2. On note $n$ le nombre de coyotes capturés, et $X_n$ le nombre de coyotes ayant un test positif. Dans les mêmes conditions, $X_n$ suit la loi binomiale de paramètres $n$ et $0{,}694$.

   L'évènement contraire de « au moins un test est positif » est « tous les tests sont négatifs ». Donc :

   $$P(X_n\geqslant1)=1-P(X_n=0)=1-0{,}306^n$$

   La condition $1-0{,}306^n>0{,}99$ équivaut à $0{,}306^n<0{,}01$. On résout cette inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}306^n<0{,}01&\iff&n\ln(0{,}306)<\ln(0{,}01)\\
   &\iff&n>\dfrac{\ln(0{,}01)}{\ln(0{,}306)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}306)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}306)}\approx3{,}9$. Les vétérinaires doivent donc capturer **au moins 4 coyotes**.
