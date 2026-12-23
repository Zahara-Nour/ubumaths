**Partie A**

1. L'énoncé donne $P(A)=0{,}16$, $P_A(R)=0{,}747$ et $P_{\overline{A}}(R)=0{,}568$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:0.16
     R:0.747
     \overline{R}:0.253
   \overline{A}:0.84
     R:0.568
     \overline{R}:0.432
   ```
2.
   1. Les évènements $A$ et $\overline{A}$ forment une partition de l'univers. D'après la formule des probabilités totales :

      $$\begin{array}{rcl}P(R)&=&P(A\cap R)+P\left(\overline{A}\,\cap\,R\right)\\
      &=&0{,}16\times0{,}747\\
      &&{}+0{,}84\times0{,}568\\
      &=&0{,}119\,52+0{,}477\,12\\
      &=&0{,}596\,64.\end{array}$$
   2. En pourcentage, $0{,}597$ s'écrit $59{,}7\,\%$.

      **Interprétation :** environ $59{,}7\,\%$ des jeunes qui passent l'examen de conduite, toutes formations confondues, l'obtiennent dès la première tentative.
3. On cherche la probabilité de $A$ sachant $R$ :

   $$P_R(A)=\dfrac{P(A\cap R)}{P(R)}\approx\dfrac{0{,}119\,52}{0{,}597}\approx0{,}200.$$

   Parmi les jeunes qui réussissent dès la première tentative, environ $20\,\%$ ont suivi la conduite accompagnée.
4. On note $x$ la proportion de jeunes qui suivent la conduite accompagnée. La proportion de jeunes en formation classique est alors $1-x$. D'après la formule des probabilités totales, le taux de réussite global est :

   $$\begin{array}{rcl}P(R)&=&0{,}747x+0{,}568(1-x)\\
   &=&0{,}179x+0{,}568\end{array}$$

   On veut que ce taux dépasse $0{,}7$ :

   $$\begin{array}{rcl}0{,}179x+0{,}568>0{,}7&\iff&0{,}179x>0{,}132\\
   &\iff&x>\dfrac{0{,}132}{0{,}179}\end{array}$$

   Or $\dfrac{0{,}132}{0{,}179}\approx0{,}7374$. La proportion de jeunes suivant la conduite accompagnée devrait donc dépasser environ $73{,}7\,\%$.

**Partie B**

1. Pour chaque candidat, il y a deux issues : il réussit dès la première tentative (succès), avec la probabilité $0{,}747$, ou il échoue.

   On répète cette épreuve de Bernoulli 10 fois, de manière identique et indépendante, et $X$ compte le nombre de succès. Donc $X$ suit la loi binomiale de paramètres $n=10$ et $p=0{,}747$.
2. L'évènement contraire de $X\geqslant6$ est $X\leqslant5$. À la calculatrice :

   $$P(X\geqslant6)=1-P(X\leqslant5)\approx0{,}918.$$

   **Interprétation :** la probabilité qu'au moins 6 des 10 candidats obtiennent leur permis dès la première tentative est d'environ $0{,}918$.
3. $X$ suit une loi binomiale, donc $E(X)=np$ et $V(X)=np(1-p)$ :

   $$E(X)=10\times0{,}747=7{,}47$$

   et

   $$\begin{array}{rcl}V(X)&=&10\times0{,}747\times0{,}253\\
   &=&1{,}889\,91\\
   &\approx&1{,}890.\end{array}$$
4.
   1. Le nombre total de réussites est la somme des réussites des deux groupes : $Z=X+Y$.

      Par linéarité de l'espérance :

      $$\begin{array}{rcl}E(Z)&=&E(X)+E(Y)\\
      &=&7{,}47+22{,}53\\
      &=&30.\end{array}$$

      Les variables $X$ et $Y$ sont indépendantes, donc leurs variances s'ajoutent :

      $$\begin{array}{rcl}V(Z)&=&V(X)+V(Y)\\
      &\approx&1{,}890+9{,}81\\
      &\approx&11{,}7.\end{array}$$
   2. L'évènement « au plus 20 ou au moins 40 candidats réussissent » s'écrit $Z\leqslant20$ ou $Z\geqslant40$. Comme $E(Z)=30$, cela revient à dire que l'écart entre $Z$ et son espérance est au moins $10$ :

      $$\left|Z-30\right|\geqslant10$$

      On applique l'inégalité de Bienaymé-Tchebychev à $Z$, avec $\delta=10$ :

      $$P\left(\left|Z-30\right|\geqslant10\right)\leqslant\dfrac{V(Z)}{10^2}$$

      Or $V(Z)=1{,}889\,91+9{,}81=11{,}699\,91$, donc $\dfrac{V(Z)}{100}\approx0{,}117$, qui est inférieur à $0{,}12$.

      La probabilité cherchée est donc bien inférieure à $0{,}12$.
