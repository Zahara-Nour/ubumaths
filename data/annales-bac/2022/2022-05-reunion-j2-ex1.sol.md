1. L'évènement « la personne choisie est un homme » est $\overline{F}$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   F:0.48
     C:0.165
     \overline{C}:0.835
   \overline{F}:0.52
     C:0.215
     \overline{C}:0.785
   ```
2. On cherche la probabilité de $F\cap C$ :

   $$\begin{array}{rcl}P(F\cap C)&=&P(F)\times P_F(C)\\
   &=&0{,}48\times0{,}165\\
   &=&0{,}0792.\end{array}$$
3.
   1. Les évènements $F$ et $\overline{F}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(C)&=&P(F\cap C)+P(\overline{F}\,\cap\,C)\\
      &=&0{,}0792+0{,}52\times0{,}215\\
      &=&0{,}0792+0{,}1118\\
      &=&0{,}191.\end{array}$$
   2. On a $P_F(C)=0{,}165$ et $P(C)=0{,}191$. Ces deux probabilités sont différentes : savoir que la personne est une femme change la probabilité qu'elle soit cadre. Les évènements $F$ et $C$ **ne sont pas indépendants**.
4. Par définition d'une probabilité conditionnelle :

   $$P_C(F)=\dfrac{P(F\cap C)}{P(C)}=\dfrac{0{,}0792}{0{,}191}\approx0{,}4147.$$

   **Interprétation :** parmi les cadres de l'entreprise, environ $41{,}47\,\%$ sont des femmes.
5.
   1. On répète 15 fois, de façon identique et indépendante (le choix est assimilé à un tirage avec remise), une épreuve de Bernoulli : le succès est « le salarié choisi est un cadre », de probabilité $0{,}191$. La variable $X$ compte le nombre de succès.

      Donc $X$ suit la loi binomiale de paramètres $n=15$ et $p=0{,}191$.
   2. « Au plus 1 cadre » se traduit par $X\leqslant1$. Comme $1-0{,}191=0{,}809$ :

      $$\begin{array}{l}P(X\leqslant1)\\
      =P(X=0)+P(X=1)\\
      =0{,}809^{15}+15\times0{,}191\times0{,}809^{14}\end{array}$$

      À la calculatrice, $P(X\leqslant1)\approx0{,}1890$.
   3. L'espérance d'une loi binomiale de paramètres $n$ et $p$ est $np$ :

      $$E(X)=15\times0{,}191=2{,}865.$$
6. On note $X_n$ le nombre de cadres dans l'échantillon de $n$ salariés. Comme à la question 5, $X_n$ suit la loi binomiale de paramètres $n$ et $0{,}191$.

   L'évènement contraire de « au moins un cadre » est « aucun cadre », donc :

   $$P(X_n\geqslant1)=1-P(X_n=0)=1-0{,}809^n$$

   On résout l'inéquation, en utilisant la stricte croissance de la fonction $\ln$ :

   $$\begin{array}{l}1-0{,}809^n\geqslant0{,}99\\
   \iff0{,}809^n\leqslant0{,}01\\
   \iff n\ln(0{,}809)\leqslant\ln(0{,}01)\\
   \;\\
   \iff n\geqslant\dfrac{\ln(0{,}01)}{\ln(0{,}809)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}809)$, qui est négatif.

   Or $\dfrac{\ln(0{,}01)}{\ln(0{,}809)}\approx21{,}7$. La valeur minimale de $n$ est donc $22$.
