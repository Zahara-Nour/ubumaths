**Partie A**

1. Le reste des lames vient du fournisseur $C$, donc $P(C)=1-0{,}6-0{,}12=0{,}28$. Sur chaque nœud, la somme des probabilités des branches vaut $1$.

   ```probtree
   A:0.6
     T:0.9
     \overline{T}:0.1
   B:0.12
     T:0.95
     \overline{T}:0.05
   C:0.28
     T:0.85
     \overline{T}:0.15
   ```
2. On multiplie les probabilités le long du chemin :

   $$\begin{array}{rcl}P\left(A\,\cap\,\overline{T}\right)&=&P(A)\times P_A\left(\overline{T}\right)\\
   &=&0{,}6\times0{,}1\\
   &=&0{,}06.\end{array}$$

   **Interprétation :** $6\,\%$ des lames de l'équipementier proviennent du fournisseur $A$ et ne sont pas conformes.
3. Les évènements $A$, $B$ et $C$ forment une partition de l'univers. D'après la formule des probabilités totales :

   $$\begin{array}{rcl}P(T)&=&P(A\cap T)+P(B\cap T)\\
   &&+\;P(C\cap T)\\
   &=&0{,}6\times0{,}9+0{,}12\times0{,}95\\
   &&+\;0{,}28\times0{,}85\\
   &=&0{,}54+0{,}114+0{,}238\\
   &=&0{,}892.\end{array}$$
4. On cherche la probabilité de $B$ sachant $\overline{T}$. On calcule d'abord :

   - $P\left(\overline{T}\right)=1-0{,}892=0{,}108$ ;
   - $P\left(B\,\cap\,\overline{T}\right)=0{,}12\times0{,}05=0{,}006$.

   On en déduit :

   $$P_{\overline{T}}(B)=\dfrac{P\left(B\,\cap\,\overline{T}\right)}{P\left(\overline{T}\right)}=\dfrac{0{,}006}{0{,}108}\approx0{,}056.$$

**Partie B**

1. L'échantillon compte $75$ lames, chacune non conforme avec la probabilité $0{,}108$ : $X$ suit la loi binomiale de paramètres $n=75$ et $p=0{,}108$.
2. À la calculatrice :

   $$P(X=6)=\dbinom{75}{6}\times0{,}108^6\times0{,}892^{69}\approx0{,}120.$$
3. « Strictement plus de $8$ » est l'évènement contraire de « au plus $8$ ». À la calculatrice, $P(X\leqslant8)\approx0{,}578$, donc :

   $$P(X>8)=1-P(X\leqslant8)\approx0{,}422$$

   Cette probabilité est inférieure à $50\,\%$ : **l'équipementier a raison**.

**Partie C**

1. Chaque variable $X_i$ suit la loi binomiale de paramètres $75$ et $0{,}108$. Donc :

   $$E(X_i)=75\times0{,}108=8{,}1$$

   et

   $$V(X_i)=75\times0{,}108\times0{,}892=7{,}2252.$$

   **Espérance.** Par linéarité de l'espérance :

   $$E(M_n)=\dfrac{1}{n}\times n\times8{,}1=8{,}1.$$

   **Variance.** Les variables $X_1,\ldots,X_n$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances. De plus, $V(aX)=a^2\,V(X)$. Donc :

   $$V(M_n)=\dfrac{1}{n^2}\times n\times7{,}2252=\dfrac{7{,}2252}{n}.$$
2. On applique l'inégalité de Bienaymé-Tchebychev à $M_n$, avec $\delta=2$ :

   $$P\left(\left|M_n-E(M_n)\right|\geqslant2\right)\leqslant\dfrac{V(M_n)}{2^2}$$

   Or $E(M_n)=8{,}1$ et $\dfrac{V(M_n)}{4}=\dfrac{7{,}2252}{4n}=\dfrac{1{,}8063}{n}.$ Donc, pour tout entier $n$ non nul :

   $$P\left(\left|M_n-8{,}1\right|\geqslant2\right)\leqslant\dfrac{1{,}8063}{n}.$$
3. En passant à l'évènement contraire, l'inégalité précédente donne :

   $$P\left(\left|M_n-8{,}1\right|<2\right)\geqslant1-\dfrac{1{,}8063}{n}$$

   La probabilité cherchée est donc au moins égale à $0{,}95$ dès que $1-\dfrac{1{,}8063}{n}\geqslant0{,}95$. On résout cette inéquation, avec $n>0$ :

   $$\begin{array}{rcl}1-\dfrac{1{,}8063}{n}\geqslant0{,}95&\iff&\dfrac{1{,}8063}{n}\leqslant0{,}05\\
   \;\\
   &\iff&n\geqslant\dfrac{1{,}8063}{0{,}05}\end{array}$$

   Or $\dfrac{1{,}8063}{0{,}05}=36{,}126$ et $n$ est un entier : $n=37$ convient, ainsi que toutes les valeurs suivantes.

   **Interprétation :** si l'équipementier participe à au moins $37$ compétitions, le nombre moyen de lames non conformes par échantillon de $75$ lames est strictement compris entre $6{,}1$ et $10{,}1$ avec une probabilité d'au moins $0{,}95$.
