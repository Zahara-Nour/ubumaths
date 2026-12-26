1.
   1. On divise le nombre d'accouchements de jumeaux par le nombre total d'accouchements :

      $$\dfrac{293\,898}{18\,221\,965}\approx0{,}0161$$

      Environ $1{,}6\,\%$ des accouchements recensés ont donné naissance à des jumeaux.
   2. De même :

      $$\dfrac{4\,921}{18\,221\,965}\approx0{,}000\,27$$

      Ce pourcentage vaut environ $0{,}03\,\%$ : il est bien inférieur à $0{,}1\,\%.$
2.
   1. On répète $20$ fois, de façon indépendante, une même épreuve de Bernoulli dont le succès « l'accouchement est double » a pour probabilité $0{,}016$. La variable $X$ compte les succès : elle suit la loi binomiale de paramètres $n=20$ et $p=0{,}016.$

      La probabilité d'exactement un accouchement double est donc :

      $$P(X=1)=\dbinom{20}{1}\times0{,}016\times0{,}984^{19}$$

      À la calculatrice, $P(X=1)\approx0{,}236.$
   2. Pour $n$ accouchements, $X$ suit la loi binomiale de paramètres $n$ et $0{,}016$. L'évènement contraire de $X\geqslant1$ est $X=0$, donc :

      $$P(X\geqslant1)=1-P(X=0)=1-0{,}984^n$$

      On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

      $$\begin{array}{cl}&1-0{,}984^n\geqslant0{,}99\\
      \iff&0{,}984^n\leqslant0{,}01\\
      \iff&n\ln(0{,}984)\leqslant\ln(0{,}01)\\
      \iff&n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}984)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}984)$, qui est négatif.

      Or $\dfrac{\ln(0{,}01)}{\ln(0{,}984)}\approx285{,}5$. La plus petite valeur de $n$ est donc $286.$

      **Interprétation :** il faut au moins $286$ accouchements dans la journée pour que la probabilité d'avoir au moins un accouchement double soit supérieure ou égale à $0{,}99.$
3. On utilise les données suivantes pour compléter l'arbre.

   – Si les jumeaux sont monozygotes, ils sont de même sexe : le sexe du second est celui du premier, avec la probabilité $1.$

   – S'ils sont dizygotes, le sexe du second ne dépend pas de celui du premier : la probabilité d'une fille reste $0{,}49$ et celle d'un garçon $0{,}51.$

   1. Voici l'arbre complété :

      ```probtree
      M:0.3
        F_1:0.49
          F_2:1
        \overline{F_1}:0.51
          \overline{F_2}:1
      \overline{M}:0.7
        F_1:0.49
          F_2:0.49
          \overline{F_2}:0.51
        \overline{F_1}:0.51
          F_2:0.49
          \overline{F_2}:0.51
      ```
   2. On cherche la probabilité de $F_1\cap F_2$. Les évènements $M$ et $\overline{M}$ forment une partition de l'univers. On calcule la probabilité de chacun des deux chemins qui mènent à deux filles :

      $$P(M\cap F_1\cap F_2)=0{,}3\times0{,}49\times1=0{,}147$$

      et

      $$\begin{array}{rcl}P\left(\overline{M}\,\cap\,F_1\cap F_2\right)&=&0{,}7\times0{,}49\times0{,}49\\
      &=&0{,}168\,07\end{array}$$

      D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(F_1\cap F_2)&=&0{,}147+0{,}168\,07\\
      &=&0{,}315\,07.\end{array}$$
   3. On cherche la probabilité de $M$ sachant $F_1\cap F_2$ :

      $$\begin{array}{rcl}P_{F_1\cap F_2}(M)&=&\dfrac{P(M\cap F_1\cap F_2)}{P(F_1\cap F_2)}\\
      \;\\
      &=&\dfrac{0{,}147}{0{,}315\,07}\end{array}$$

      Donc $P_{F_1\cap F_2}(M)\approx0{,}467$. Quand les deux nouveau-nés sont des filles, la probabilité qu'elles soient monozygotes est d'environ $0{,}467.$
