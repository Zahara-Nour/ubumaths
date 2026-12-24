1. On représente la situation par un arbre pondéré. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   E:0.6
     B:0.75
     \overline{B}:0.25
   \overline{E}:0.4
     B:0.52
     \overline{B}:0.48
   ```

   On cherche la probabilité de $E\cap B$ :

   $$\begin{array}{rcl}P(E\cap B)&=&P(E)\times P_E(B)\\
   &=&0{,}6\times0{,}75\\
   &=&0{,}45.\end{array}$$
2. Les évènements $E$ et $\overline{E}$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(B)&=&P(E\cap B)+P\left(\overline{E}\,\cap\,B\right)\\
   &=&0{,}45+0{,}4\times0{,}52\\
   &=&0{,}45+0{,}208\\
   &=&0{,}658.\end{array}$$
3. On cherche la probabilité de $E$ sachant $B$ :

   $$P_B(E)=\dfrac{P(E\cap B)}{P(B)}=\dfrac{0{,}45}{0{,}658}\approx0{,}684.$$
4.
   1. On répète 20 fois, de façon identique et indépendante (le prélèvement est assimilé à un tirage avec remise), une épreuve à deux issues : soit l'acheteur peut installer une borne, avec la probabilité $0{,}658$, soit il ne le peut pas. La variable aléatoire $X$ compte le nombre de succès.

      Donc $X$ suit la loi binomiale de paramètres $n=20$ et $p=0{,}658$.
   2. D'après l'expression de la loi binomiale :

      $$P(X=8)=\dbinom{20}{8}\times0{,}658^8\times0{,}342^{12}$$

      À la calculatrice, $P(X=8)\approx0{,}011$.
   3. « Au moins 10 » se traduit par $X\geqslant10$. L'évènement contraire est $X\leqslant9$ :

      $$P(X\geqslant10)=1-P(X\leqslant9)$$

      À la calculatrice, $P(X\geqslant10)\approx0{,}955$.
   4. L'espérance d'une variable aléatoire qui suit une loi binomiale est $np$ :

      $$E(X)=20\times0{,}658=13{,}16.$$
   5. Le coût total de l'offre, en euros, est la variable aléatoire $1\,200X$. Par linéarité de l'espérance :

      $$\begin{array}{rcl}E(1\,200X)&=&1\,200\times E(X)\\
      &=&1\,200\times13{,}16\\
      &=&15\,792.\end{array}$$

      En moyenne, la directrice doit prévoir $15\,792~\text{€}$ pour la vente de 20 véhicules.
