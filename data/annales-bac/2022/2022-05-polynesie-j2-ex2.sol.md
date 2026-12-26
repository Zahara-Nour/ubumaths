**Partie 1**

1. D'après l'énoncé, $P(C)=0{,}2$, $P_C(D)=0{,}1$ et $P_{\overline{C}}(D)=0{,}02$. Sur chaque nœud, la somme des probabilités des branches est égale à 1 :

   ```probtree
   C:0.2
     D:0.1
     \overline{D}:0.9
   \overline{C}:0.8
     D:0.02
     \overline{D}:0.98
   ```

   On en déduit :

   $$\begin{array}{rcl}P(C\cap D)&=&P(C)\times P_C(D)\\
   &=&0{,}2\times0{,}1\\
   &=&0{,}02.\end{array}$$
2. Les évènements $C$ et $\overline{C}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(D)&=&P(C\cap D)+P\left(\overline{C}\,\cap\,D\right)\\
   &=&0{,}02+0{,}8\times0{,}02\\
   &=&0{,}02+0{,}016\\
   &=&0{,}036.\end{array}$$
3. On cherche la probabilité de $C$ sachant $D$ :

   $$P_D(C)=\dfrac{P(C\cap D)}{P(D)}=\dfrac{0{,}02}{0{,}036}\approx0{,}556.$$

**Partie 2**

1.
   1. On répète 35 fois, de façon identique et indépendante (tirage avec remise), l'épreuve de Bernoulli qui consiste à choisir un casque. Le succès est « le casque présente un défaut de conception », de probabilité $0{,}036$. La variable aléatoire $X$ compte le nombre de succès : elle suit la loi binomiale de paramètres $n=35$ et $p=0{,}036$.
   2. On calcule $P(X=1)$ :

      $$P(X=1)=\dbinom{35}{1}\times0{,}036^1\times0{,}964^{34}$$

      À la calculatrice, $P(X=1)\approx0{,}362$.
   3. À la calculatrice, $P(X\leqslant1)\approx0{,}639$.
2. Le nombre de casques défectueux suit la loi binomiale de paramètres $n$ et $0{,}036$. L'évènement contraire de « au moins un casque présente un défaut » est « aucun casque ne présente de défaut », de probabilité $(1-0{,}036)^n=0{,}964^n$.

   On cherche donc le plus petit entier $n$ tel que $1-0{,}964^n>0{,}99$. On utilise la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{l}1-0{,}964^n>0{,}99\\
   \iff0{,}964^n<0{,}01\\
   \iff n\ln(0{,}964)<\ln(0{,}01)\\
   \iff n>\dfrac{\ln(0{,}01)}{\ln(0{,}964)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}964)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}964)}\approx125{,}6$. Il faut donc commander au minimum **126 casques**.
