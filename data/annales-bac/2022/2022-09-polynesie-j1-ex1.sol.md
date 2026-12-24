**Partie 1**

1. D'après l'énoncé, $P(A)=0{,}25$, $P_A(T)=0{,}9$ et $P_{\overline{A}}\left(\overline{T}\right)=0{,}95$. Sur chaque nœud, la somme des probabilités des branches est égale à 1 :

   ```probtree
   A:0.25
     T:0.9
     \overline{T}:0.1
   \overline{A}:0.75
     T:0.05
     \overline{T}:0.95
   ```

   On en déduit :

   $$\begin{array}{rcl}P(A\cap T)&=&P(A)\times P_A(T)\\
   &=&0{,}25\times0{,}9\\
   &=&0{,}225.\end{array}$$
2. Les évènements $A$ et $\overline{A}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(A\cap T)+P\left(\overline{A}\,\cap\,T\right)\\
   &=&0{,}225+0{,}75\times0{,}05\\
   &=&0{,}225+0{,}0375\\
   &=&0{,}2625.\end{array}$$
3. On cherche la probabilité de $A$ sachant $T$ :

   $$P_T(A)=\dfrac{P(A\cap T)}{P(T)}=\dfrac{0{,}225}{0{,}2625}\approx0{,}8571.$$
4.
   1. Le résultat est erroné dans deux cas :

      – le test est positif alors que l'angine ne nécessite pas d'antibiotiques : c'est l'évènement $\overline{A}\,\cap\,T$ ;

      – le test est négatif alors que l'angine nécessite des antibiotiques : c'est l'évènement $A\,\cap\,\overline{T}$.
   2. L'évènement $E$ est la réunion des deux évènements précédents, qui sont incompatibles. Sa probabilité est donc la somme de leurs probabilités. La première a été calculée à la question 2 :

      $$P\left(\overline{A}\,\cap\,T\right)=0{,}0375$$

      La seconde est :

      $$P\left(A\,\cap\,\overline{T}\right)=0{,}25\times0{,}1=0{,}025$$

      Donc :

      $$P(E)=0{,}0375+0{,}025=0{,}0625.$$

**Partie 2**

1.
   1. On répète 50 fois, de façon identique et indépendante (tirage avec remise), l'épreuve de Bernoulli qui consiste à choisir un patient testé. Le succès est « le test est erroné », de probabilité $0{,}0625$. La variable aléatoire $X$ compte le nombre de succès : elle suit la loi binomiale de paramètres $n=50$ et $p=0{,}0625$.
   2. On calcule :

      $$P(X=7)=\dbinom{50}{7}\times0{,}0625^7\times0{,}9375^{43}$$

      À la calculatrice, $P(X=7)\approx0{,}0232$.
   3. L'évènement contraire de « au moins un test est erroné » est « aucun test n'est erroné », c'est-à-dire $X=0$ :

      $$\begin{array}{rcl}P(X\geqslant1)&=&1-P(X=0)\\
      &=&1-0{,}9375^{50}\\
      &\approx&0{,}9603.\end{array}$$
2. La variable aléatoire $X$ suit maintenant la loi binomiale de paramètres $n$ et $0{,}0625$. On utilise l'évènement contraire :

   $$P(X\geqslant10)=1-P(X\leqslant9)$$

   Si on ajoute un patient à l'échantillon, le nombre de tests erronés augmente ou reste le même : la probabilité d'en avoir au moins 10 ne peut donc pas diminuer. On cherche donc, à la calculatrice, le premier entier $n$ pour lequel elle dépasse $0{,}95$ :

   | $n$ | $246$ | $247$ | $248$ |
   | :-- | :-: | :-: | :-: |
   | $P(X\geqslant10)$ | $0{,}9470$ | $0{,}9486$ | $0{,}9502$ |

   La taille minimale de l'échantillon est donc de **248 patients**.
