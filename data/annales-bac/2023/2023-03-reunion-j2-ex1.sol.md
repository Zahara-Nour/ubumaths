**Partie A**

1. L'énoncé donne $P(R)=0{,}2$ et $P_R(S)=0{,}9$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   R:0.2
     S:0.9
     \overline{S}:0.1
   \overline{R}:0.8
     S:x
     \overline{S}:1-x
   ```
2. Les évènements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(S)&=&P(R\cap S)+P\left(\overline{R}\,\cap\,S\right)\\
   &=&0{,}2\times0{,}9+0{,}8\times x\\
   &=&0{,}18+0{,}8x\end{array}$$

   Or 82 % des clients sont satisfaits, donc $P(S)=0{,}82$. On résout :

   $$\begin{array}{rcl}0{,}18+0{,}8x=0{,}82&\iff&0{,}8x=0{,}64\\
   &\iff&x=0{,}8.\end{array}$$
3. On cherche la probabilité de $R$ sachant $S$ :

   $$P_S(R)=\dfrac{P(R\cap S)}{P(S)}=\dfrac{0{,}18}{0{,}82}\approx0{,}22.$$

**Partie B**

1.
   1. On choisit 5 clients, chacun satisfait avec la probabilité $0{,}82$ : $X$ suit la loi binomiale de paramètres $n=5$ et $p=0{,}82$.
   2. « Au plus trois » se traduit par $X\leqslant3$. À la calculatrice, $P(X\leqslant3)\approx0{,}222$.
2.
   1. Le choix est assimilé à un tirage avec remise : on répète $n$ fois, de façon indépendante, la même épreuve « le client est satisfait », de probabilité $0{,}82$.

      Par indépendance, la probabilité que les $n$ clients soient tous satisfaits est le produit de $n$ facteurs égaux à $0{,}82$. Donc $p_n=0{,}82^n$.
   2. On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

      $$\begin{array}{l}0{,}82^n<0{,}01\\
      \iff n\ln(0{,}82)<\ln(0{,}01)\\
      \iff n>\dfrac{\ln(0{,}01)}{\ln(0{,}82)}\end{array}$$

      Le sens change à la dernière ligne, car on divise par $\ln(0{,}82)$, qui est négatif.

      Or $\dfrac{\ln(0{,}01)}{\ln(0{,}82)}\approx23{,}2$. Les entiers cherchés sont donc tous les entiers $n\geqslant24$.

      **Interprétation :** dès que l'on choisit au moins 24 clients, la probabilité qu'ils soient tous satisfaits est inférieure à 1 %. Il est alors presque certain qu'au moins un client n'est pas satisfait.
