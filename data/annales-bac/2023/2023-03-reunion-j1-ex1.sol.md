**Partie A**

1. Sur chaque nœud, la somme des probabilités des branches vaut $1$ :
   - $P(D_1)=1-0{,}6=0{,}4$ ;
   - au second appel, la personne décroche avec la probabilité $1-0{,}3=0{,}7$ ;
   - elle n'achète pas avec la probabilité $1-0{,}3=0{,}7$ au premier appel, et $1-0{,}2=0{,}8$ au second.

   ```probtree
   D_1:0.4
     A:0.3
     \overline{A}:0.7
   \overline{D_1}:0.6
     D_2:0.7
       A:0.2
       \overline{A}:0.8
     \overline{D_2}:0.3
   ```
2. Deux chemins de l'arbre conduisent à $A$ : la personne achète au premier appel, ou elle achète au second. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(A)&=&0{,}4\times0{,}3+0{,}6\times0{,}7\times0{,}2\\
   &=&0{,}12+0{,}084\\
   &=&0{,}204.\end{array}$$
3. On cherche la probabilité conditionnelle $P_A(D_1)$ :

   $$P_A(D_1)=\dfrac{P(D_1\cap A)}{P(A)}=\dfrac{0{,}12}{0{,}204}=\dfrac{10}{17}$$

   Sachant que la personne a acheté le produit, la probabilité qu'elle ait décroché au premier appel est $\dfrac{10}{17}$, soit environ $0{,}588$.

**Partie B**

1.
   1. $X$ suit la loi binomiale de paramètres $n=30$ et $p=0{,}204$.
   2. On cherche $P(X=6)$ :

      $$P(X=6)=\dbinom{30}{6}\times0{,}204^6\times0{,}796^{24}$$

      À la calculatrice, $P(X=6)\approx0{,}179$.
   3. L'espérance d'une loi binomiale est $np$, donc :

      $$E(X)=30\times0{,}204=6{,}12.$$

      **Interprétation :** sur un grand nombre d'échantillons de 30 personnes, environ 6 personnes par échantillon achètent le produit, en moyenne.
2. On note $Y$ le nombre de personnes qui achètent le produit dans l'échantillon de $n$ personnes. Comme à la question 1, $Y$ suit une loi binomiale, de paramètres $n$ et $0{,}204$.

   L'évènement contraire de « au moins une personne achète le produit » est « aucune personne n'achète le produit », c'est-à-dire $Y=0$. Donc :

   $$P(Y\geqslant1)=1-P(Y=0)=1-0{,}796^n$$

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{l}1-0{,}796^n\geqslant0{,}99\\
   \iff0{,}796^n\leqslant0{,}01\\
   \iff n\ln(0{,}796)\leqslant\ln(0{,}01)\\
   \iff n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}796)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}796)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}796)}\approx20{,}2$. La plus petite valeur de $n$ est donc $21$.
