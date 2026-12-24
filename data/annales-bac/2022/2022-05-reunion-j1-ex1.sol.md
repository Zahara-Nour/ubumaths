**Partie A**

1. Un skieur qui n'a pas de forfait JUNIOR a un forfait SENIOR : l'évènement « le skieur a un forfait SENIOR » est donc $\overline{J}$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   J:0.2
     C:0.06
     \overline{C}:0.94
   \overline{J}:0.8
     C:0.125
     \overline{C}:0.875
   ```
2. On multiplie les probabilités le long du chemin :

   $$\begin{array}{rcl}P(J\cap C)&=&P(J)\times P_J(C)\\
   &=&0{,}2\times0{,}06\\
   &=&0{,}012.\end{array}$$
3. Les évènements $J$ et $\overline{J}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(C)&=&P(J\cap C)+P(\overline{J}\,\cap\,C)\\
   &=&0{,}012+0{,}8\times0{,}125\\
   &=&0{,}012+0{,}1\\
   &=&0{,}112.\end{array}$$
4. On cherche la probabilité de $\overline{J}$ sachant $C$ :

   $$P_C(\overline{J})=\dfrac{P(\overline{J}\,\cap\,C)}{P(C)}=\dfrac{0{,}1}{0{,}112}\approx0{,}893.$$
5. Les personnes de moins de vingt-cinq ans sont celles qui ont un forfait JUNIOR. Sachant que le skieur a choisi l'option, la probabilité qu'il ait un tel forfait est :

   $$P_C(J)=\dfrac{P(J\cap C)}{P(C)}=\dfrac{0{,}012}{0{,}112}\approx0{,}107.$$

   Parmi les skieurs ayant choisi l'option coupe-file, environ $10{,}7\,\%$ ont moins de vingt-cinq ans. Ce pourcentage est inférieur à $15\,\%$ : **l'affirmation est vraie**.

**Partie B**

1. L'échantillon compte 30 skieurs, et chacun a choisi l'option coupe-file avec la probabilité $0{,}112$ : $X$ suit la loi binomiale de paramètres $n=30$ et $p=0{,}112$.
2. L'évènement contraire de « au moins un skieur a choisi l'option » est « aucun skieur n'a choisi l'option », c'est-à-dire $X=0$. Un skieur n'a pas choisi l'option avec la probabilité $1-0{,}112=0{,}888$, donc :

   $$P(X\geqslant1)=1-P(X=0)=1-0{,}888^{30}$$

   À la calculatrice, $P(X\geqslant1)\approx0{,}972$.
3. « Au plus un » se traduit par $X\leqslant1$ :

   $$\begin{array}{rcl}P(X\leqslant1)&=&P(X=0)+P(X=1)\\
   &=&0{,}888^{30}+30\times0{,}112\times0{,}888^{29}\end{array}$$

   À la calculatrice, $P(X\leqslant1)\approx0{,}136$.
4. L'espérance d'une loi binomiale de paramètres $n$ et $p$ est $np$ :

   $$E(X)=30\times0{,}112=3{,}36.$$

   Dans un échantillon de 30 skieurs, il y en a en moyenne $3{,}36$ qui ont choisi l'option coupe-file.
