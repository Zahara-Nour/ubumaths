**Partie A**

Les aires sont exprimées en unités d'aire. Le carré $OIKJ$ a pour côté $1$, donc pour aire $1$.

**ZONE 1.** C'est le triangle $OKJ$, rectangle en $J$, avec $OJ=JK=1$. Son aire est :

$$\mathcal{A}_1=\dfrac{1\times1}{2}=\dfrac{1}{2}.$$

**ZONE 2.** Elle est délimitée par l'axe des abscisses, la parabole et les droites d'équation $x=0$ et $x=1$. La fonction $x\mapsto x^2$ est continue et positive sur $[0\,;\,1]$, donc cette aire est une intégrale :

$$\mathcal{A}_2=\displaystyle\int_0^1x^2\,\mathrm{d}x=\left[\dfrac{x^3}{3}\right]_0^1=\dfrac{1}{3}.$$

**ZONE 3.** Les trois zones partagent le carré, d'aire $1$. Donc :

$$\mathcal{A}_3=1-\dfrac{1}{2}-\dfrac{1}{3}=\dfrac{1}{6}.$$

**Partie B**

1. La fléchette tombe sur la ZONE 3 avec la probabilité $P(T)=\dfrac{1}{6}$, donc $P\left(\overline{T}\right)=\dfrac{5}{6}$.

   Dans la ZONE 3, le joueur gagne si la pièce équilibrée tombe sur PILE : $P_T(G)=\dfrac{1}{2}$. Ailleurs, il gagne si le dé équilibré tombe sur la FACE 6 : $P_{\overline{T}}(G)=\dfrac{1}{6}$.

   ```probtree
   T:1/6
     G:1/2
     \overline{G}:1/2
   \overline{T}:5/6
     G:1/6
     \overline{G}:5/6
   ```
2. Les évènements $T$ et $\overline{T}$ forment une partition de l'univers. D'après la formule des probabilités totales, $P(G)=P(T\cap G)+P\left(\overline{T}\,\cap\,G\right)$. Or :

   - $P(T\cap G)=\dfrac{1}{6}\times\dfrac{1}{2}=\dfrac{1}{12}$ ;
   - $P\left(\overline{T}\,\cap\,G\right)=\dfrac{5}{6}\times\dfrac{1}{6}=\dfrac{5}{36}$.

   Donc :

   $$P(G)=\dfrac{3}{36}+\dfrac{5}{36}=\dfrac{8}{36}=\dfrac{2}{9}.$$
3. On cherche la probabilité de $T$ sachant $G$ :

   $$P_G(T)=\dfrac{P(T\cap G)}{P(G)}=\dfrac{1}{12}\times\dfrac{9}{2}=\dfrac{3}{8}.$$

**Partie C**

1.
   1. Le gain est égal au numéro de la zone. La loi de $X_1$ est donc :

      | $k$ | $1$ | $2$ | $3$ |
      | --- | --- | --- | --- |
      | $P(X_1=k)$ | $\dfrac{1}{2}$ | $\dfrac{1}{3}$ | $\dfrac{1}{6}$ |

      L'espérance est :

      $$E(X_1)=1\times\dfrac{1}{2}+2\times\dfrac{1}{3}+3\times\dfrac{1}{6}$$

      En réduisant au même dénominateur :

      $$E(X_1)=\dfrac{3+4+3}{6}=\dfrac{10}{6}=\dfrac{5}{3}.$$
   2. On utilise la formule $V(X_1)=E\left(X_1^2\right)-E(X_1)^2$. On calcule d'abord :

      $$E\left(X_1^2\right)=1^2\times\dfrac{1}{2}+2^2\times\dfrac{1}{3}+3^2\times\dfrac{1}{6}$$

      En réduisant au même dénominateur :

      $$E\left(X_1^2\right)=\dfrac{3+8+9}{6}=\dfrac{20}{6}=\dfrac{10}{3}$$

      Donc :

      $$V(X_1)=\dfrac{10}{3}-\left(\dfrac{5}{3}\right)^2=\dfrac{30}{9}-\dfrac{25}{9}=\dfrac{5}{9}.$$
2.
   1. Chaque gain est au plus égal à $3$. La somme des trois gains vaut donc $9$ seulement si chacun des trois joueurs gagne 3 euros. Les parties sont indépendantes, donc :

      $$P(Y=9)=\left(\dfrac{1}{6}\right)^3=\dfrac{1}{216}.$$
   2. Les trois joueurs jouent dans les mêmes conditions : $X_1$, $X_2$ et $X_3$ suivent la même loi, donc ont la même espérance. Par linéarité de l'espérance :

      $$\begin{array}{rcl}E(Y)&=&E(X_1)+E(X_2)+E(X_3)\\
      &=&3\times\dfrac{5}{3}\\
      &=&5.\end{array}$$
   3. Les variables aléatoires $X_1$, $X_2$ et $X_3$ sont indépendantes, donc la variance de leur somme est la somme de leurs variances. Elles suivent la même loi, donc ont la même variance :

      $$\begin{array}{rcl}V(Y)&=&V(X_1)+V(X_2)+V(X_3)\\
      &=&3\times\dfrac{5}{9}\\
      &=&\dfrac{5}{3}.\end{array}$$
