**Partie A**

1. Les déchets restants sont dangereux : $P(D)=1-0{,}69-0{,}28=0{,}03$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   M:0.69
     R:0.73
     \overline{R}:0.27
   N:0.28
     R:0.49
     \overline{R}:0.51
   D:0.03
     R:0.35
     \overline{R}:0.65
   ```
2. On cherche la probabilité de $D\cap R$ :

   $$\begin{array}{rcl}P(D\cap R)&=&P(D)\times P_D(R)\\
   &=&0{,}03\times0{,}35\\
   &=&0{,}0105.\end{array}$$
3. De même :

   $$\begin{array}{rcl}P\left(M\cap\overline{R}\right)&=&P(M)\times P_M\left(\overline{R}\right)\\
   &=&0{,}69\times0{,}27\\
   &=&0{,}1863.\end{array}$$

   **Interprétation :** 18,63 % des déchets de l'entreprise sont minéraux, non dangereux et non recyclables.
4. Les évènements $M$, $N$ et $D$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(R)&=&P(M\cap R)+P(N\cap R)+P(D\cap R)\\
   &=&0{,}69\times0{,}73+0{,}28\times0{,}49+0{,}0105\\
   &=&0{,}5037+0{,}1372+0{,}0105\\
   &=&0{,}6514.\end{array}$$
5. On cherche la probabilité de $N$ sachant $R$ :

   $$P_R(N)=\dfrac{P(N\cap R)}{P(R)}=\dfrac{0{,}1372}{0{,}6514}\approx0{,}2106.$$

**Partie B**

1.
   1. L'échantillon compte 20 déchets, chacun recyclable avec la probabilité $0{,}6514$ : $X$ suit la loi binomiale de paramètres $n=20$ et $p=0{,}6514$.
   2. On cherche $P(X=14)$ :

      $$P(X=14)=\dbinom{20}{14}\times0{,}6514^{14}\times0{,}3486^{6}$$

      À la calculatrice, $P(X=14)\approx0{,}1723$.
2.
   1. Un déchet n'est pas recyclable avec la probabilité $1-0{,}6514=0{,}3486$. Les $n$ prélèvements sont assimilés à des tirages avec remise, donc indépendants. La probabilité qu'aucun déchet ne soit recyclable est donc :

      $$p_n=0{,}3486^n.$$
   2. L'évènement « au moins un déchet est recyclable » est le contraire de « aucun déchet n'est recyclable ». Sa probabilité est $1-p_n$. On cherche donc $n$ tel que $1-p_n\geqslant0{,}9999$, c'est-à-dire $p_n\leqslant0{,}0001$. On résout cette inéquation, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{cl}&0{,}3486^n\leqslant0{,}0001\\
      \iff&n\ln(0{,}3486)\leqslant\ln(0{,}0001)\\
      \iff&n\geqslant\dfrac{\ln(0{,}0001)}{\ln(0{,}3486)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}3486)$, qui est négatif.

      Or $\dfrac{\ln(0{,}0001)}{\ln(0{,}3486)}\approx8{,}74$. La probabilité est donc supérieure ou égale à $0{,}9999$ à partir de $n=9$.
