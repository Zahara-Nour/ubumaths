**Partie A**

1. L'énoncé donne $P(R)=0{,}07$, $P_R(E)=0{,}8$ et $P_{\overline{R}}(E)=0{,}4$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   R:0.07
     E:0.8
     \overline{E}:0.2
   \overline{R}:0.93
     E:0.4
     \overline{E}:0.6
   ```

   On multiplie les probabilités le long du chemin qui passe par $R$ et $E$ :

   $$\begin{array}{rcl}P(R\cap E)&=&P(R)\times P_R(E)\\
   &=&0{,}07\times0{,}8\\
   &=&0{,}056.\end{array}$$
2. Les évènements $R$ et $\overline{R}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(E)&=&P(R\cap E)+P\left(\overline{R}\,\cap\,E\right)\\
   &=&0{,}056+0{,}93\times0{,}4\\
   &=&0{,}056+0{,}372\\
   &=&0{,}428.\end{array}$$

   La probabilité de tirer une épée est $0{,}428$.
3. On cherche la probabilité de $R$ sachant $E$ :

   $$P_E(R)=\dfrac{P(R\cap E)}{P(E)}=\dfrac{0{,}056}{0{,}428}\approx0{,}131.$$

**Partie B**

1. On répète 30 fois, de façon indépendante, la même épreuve de Bernoulli : tirer un objet. Le succès est « l'objet est rare », de probabilité $0{,}07$. La variable aléatoire $X$ compte le nombre de succès.

   Donc $X$ suit la loi binomiale de paramètres $n=30$ et $p=0{,}07$. Son espérance est :

   $$E(X)=np=30\times0{,}07=2{,}1.$$
2. $X$ prend des valeurs entières, donc $X<6$ équivaut à $X\leqslant5$. À la calculatrice :

   $$P(X<6)=P(X\leqslant5)\approx0{,}984.$$
3. Pour tout entier $k\geqslant1$, $P(X\geqslant k)=1-P(X\leqslant k-1)$. À la calculatrice :

   | $k$ | $P(X\geqslant k)$ |
   | :-: | :-: |
   | $1$ | $\approx0{,}887$ |
   | $2$ | $\approx0{,}631$ |
   | $3$ | $\approx0{,}351$ |

   Quand $k$ augmente, l'évènement $X\geqslant k$ contient de moins en moins d'issues, donc sa probabilité diminue. Pour $k\geqslant3$, elle reste donc inférieure à $0{,}5$. La plus grande valeur cherchée est $k=2$.

   **Interprétation :** après 30 défis, le joueur a plus d'une chance sur deux d'avoir obtenu au moins 2 objets rares, mais moins d'une chance sur deux d'en avoir obtenu au moins 3.
4. Soit $Y$ le nombre d'objets rares obtenus lors des $N$ tirages. Comme à la question **1**, $Y$ suit la loi binomiale de paramètres $N$ et $0{,}07$.

   L'évènement contraire de « obtenir au moins un objet rare » est « n'obtenir aucun objet rare ». Donc :

   $$P(Y\geqslant1)=1-P(Y=0)=1-0{,}93^N$$

   On résout l'inéquation, en utilisant la croissance de la fonction $\ln$ :

   $$\begin{array}{rcl}1-0{,}93^N\geqslant0{,}95&\iff&0{,}93^N\leqslant0{,}05\\
   &\iff&N\ln(0{,}93)\leqslant\ln(0{,}05)\\
   &\iff&N\geqslant\dfrac{\ln(0{,}05)}{\ln(0{,}93)}\end{array}$$

   Le sens change à la dernière ligne, car on divise par $\ln(0{,}93)$, qui est négatif.

   Or $\dfrac{\ln(0{,}05)}{\ln(0{,}93)}\approx41{,}3$ et $N$ est un entier. Le ticket d'or doit donc permettre de tirer au minimum $42$ objets.
