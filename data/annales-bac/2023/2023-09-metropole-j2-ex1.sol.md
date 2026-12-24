**Partie A**

1. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   I:0.004
     T:0.992
     \overline{T}:0.008
   \overline{I}:0.996
     T:0.016
     \overline{T}:0.984
   ```
2.
   1. On cherche la probabilité de $\overline{I}\,\cap\,\overline{T}$ :

      $$\begin{array}{rcl}P\left(\overline{I}\,\cap\,\overline{T}\right)&=&P\left(\overline{I}\right)\times P_{\overline{I}}\left(\overline{T}\right)\\
      &=&0{,}996\times0{,}984\\
      &=&0{,}980\,064\end{array}$$

      À $10^{-3}$ près, cette probabilité est égale à $0{,}980$.
   2. Les évènements $I$ et $\overline{I}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(T)&=&P(I\cap T)+P\left(\overline{I}\,\cap\,T\right)\\
      &=&0{,}004\times0{,}992\\
      &&+\,0{,}996\times0{,}016\\
      &=&0{,}003\,968+0{,}015\,936\\
      &=&0{,}019\,904\end{array}$$

      À $10^{-3}$ près, on a bien $P(T)\approx0{,}020$.
   3. On cherche la probabilité de $I$ sachant $T$ :

      $$P_T(I)=\dfrac{P(I\cap T)}{P(T)}=\dfrac{0{,}003\,968}{0{,}019\,904}\approx0{,}199.$$

      La valeur prédictive positive du test est environ $0{,}199$ : parmi les vaches dont le test est positif, une sur cinq environ est réellement infectée.
   4. L'information est erronée dans deux cas incompatibles : $\overline{I}\,\cap\,T$ et $I\cap\,\overline{T}$. On additionne leurs probabilités :

      $$\begin{array}{l}P\left(\overline{I}\,\cap\,T\right)+P\left(I\cap\,\overline{T}\right)\\
      =0{,}996\times0{,}016+0{,}004\times0{,}008\\
      =0{,}015\,936+0{,}000\,032\\
      =0{,}015\,968\end{array}$$

      À $10^{-3}$ près, la probabilité que le test donne une information erronée est $0{,}016$.

**Partie B**

3.
   1. On répète $100$ fois, de façon indépendante puisque le choix est assimilé à un tirage avec remise, la même épreuve à deux issues : le test de la vache est positif, avec la probabilité $0{,}02$, ou il est négatif. La variable aléatoire $X$ compte le nombre de tests positifs.

      $X$ suit donc la loi binomiale de paramètres $n=100$ et $p=0{,}02$.
   2. On cherche $P(X=3)$ :

      $$P(X=3)=\dbinom{100}{3}\times0{,}02^3\times0{,}98^{97}$$

      À la calculatrice, $P(X=3)\approx0{,}182$.
   3. « Au plus trois » se traduit par $X\leqslant3$. À la calculatrice, $P(X\leqslant3)\approx0{,}859$.
4. Le nombre de vaches testées positives dans l'échantillon suit la loi binomiale de paramètres $n$ et $0{,}02$. L'évènement contraire de « au moins une vache est testée positive » est « toutes les vaches sont testées négatives », de probabilité $0{,}98^n$. On cherche donc le plus petit entier $n$ tel que :

   $$1-0{,}98^n\geqslant0{,}99$$

   Cette inéquation équivaut à $0{,}98^n\leqslant0{,}01$. On utilise la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}0{,}98^n\leqslant0{,}01&\iff&n\ln(0{,}98)\leqslant\ln(0{,}01)\\
   &\iff&n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}98)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}98)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}98)}\approx227{,}9$. La valeur minimale de $n$ est donc $228$.
