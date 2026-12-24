1. $F(1\,;\,1\,;\,1)$ et $C(0\,;\,1\,;\,0)$.
2. Le centre d'un carré est le milieu de ses diagonales.
   - $M$ est le milieu de $[CF]$, avec $C(0\,;\,1\,;\,0)$ et $F(1\,;\,1\,;\,1)$. Donc $M\left(\dfrac{1}{2}\,;\,1\,;\,\dfrac{1}{2}\right)$.
   - $N$ est le milieu de $[HF]$, avec $H(1\,;\,0\,;\,0)$ et $F(1\,;\,1\,;\,1)$. Donc $N\left(1\,;\,\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$.
3.
   1. On a $A(0\,;\,0\,;\,1)$ et $G(1\,;\,1\,;\,0)$, donc $\overrightarrow{AG}\,(1\,;\,1\,;\,-1)$.

      On calcule aussi $\overrightarrow{HF}\,(0\,;\,1\,;\,1)$ et $\overrightarrow{HC}\,(-1\,;\,1\,;\,0)$. Ces deux vecteurs ne sont pas colinéaires : la première coordonnée de $\overrightarrow{HF}$ est nulle, pas celle de $\overrightarrow{HC}$, et $\overrightarrow{HF}$ n'est pas nul.

      Le repère est orthonormé, donc :

      $$\begin{array}{l}\overrightarrow{AG}\,\cdot\overrightarrow{HF}\\
      =1\times0+1\times1+(-1)\times1\\
      =0\end{array}$$

      et

      $$\begin{array}{l}\overrightarrow{AG}\,\cdot\overrightarrow{HC}\\
      =1\times(-1)+1\times1+(-1)\times0\\
      =0\end{array}$$

      Le vecteur $\overrightarrow{AG}$ est orthogonal à deux vecteurs non colinéaires du plan $(HFC)$ : il est normal à ce plan.
   2. Le plan $(HFC)$ a donc une équation de la forme $x+y-z+d=0$. Le point $H(1\,;\,0\,;\,0)$ appartient au plan, donc $1+d=0$, d'où $d=-1$. Une équation du plan $(HFC)$ est :

      $$x+y-z-1=0.$$
4. La droite $(AG)$ passe par $A(0\,;\,0\,;\,1)$ et a pour vecteur directeur $\overrightarrow{AG}\,(1\,;\,1\,;\,-1)$. Une représentation paramétrique est :

   $$\begin{cases}x=k\\
   y=k\\
   z=1-k\end{cases}\quad\text{où }k\in\mathbb{R}.$$
5. On vérifie deux conditions.
   - **$R$ appartient au plan $(HFC)$.** En effet, $\dfrac{2}{3}+\dfrac{2}{3}-\dfrac{1}{3}-1=0$.
   - **La droite $(GR)$ est orthogonale au plan $(HFC)$.** Pour $k=\dfrac{2}{3}$, la représentation paramétrique de $(AG)$ donne $x=y=\dfrac{2}{3}$ et $z=\dfrac{1}{3}$ : le point $R$ est sur la droite $(AG)$. Il est distinct de $G$, donc $(GR)$ est la droite $(AG)$, qui est orthogonale au plan $(HFC)$ d'après la question 3.

   Le point $R$ est donc le projeté orthogonal de $G$ sur le plan $(HFC)$.
6. Un point $K$ de la droite $(FG)$ a pour coordonnées $(1\,;\,1\,;\,t)$, avec $t$ réel. On en déduit :

   $$\overrightarrow{KM}\left(-\dfrac{1}{2}\,;\,0\,;\,\dfrac{1}{2}-t\right)$$

   et

   $$\overrightarrow{KN}\left(0\,;\,-\dfrac{1}{2}\,;\,\dfrac{1}{2}-t\right)$$

   Pour tout réel $t$, ces vecteurs ne sont pas nuls. Le triangle $KMN$ est donc rectangle en $K$ si et seulement si $\overrightarrow{KM}\,\cdot\overrightarrow{KN}\,=0$. Or :

   $$\begin{array}{l}\overrightarrow{KM}\,\cdot\overrightarrow{KN}\\
   =-\tfrac{1}{2}\times0+0\times\left(-\tfrac{1}{2}\right)+\left(\tfrac{1}{2}-t\right)^2\\
   =\left(\tfrac{1}{2}-t\right)^2\end{array}$$

   Ce carré est nul si et seulement si $t=\dfrac{1}{2}$. Il existe donc un unique point $K$ qui convient, de coordonnées $\left(1\,;\,1\,;\,\dfrac{1}{2}\right)$.
7. On prend pour base du tétraèdre $FNKM$ le triangle $KMN$, rectangle en $K$.

   **Aire de la base.** Pour $t=\dfrac{1}{2}$, on a $\overrightarrow{KM}\left(-\dfrac{1}{2}\,;\,0\,;\,0\right)$ et $\overrightarrow{KN}\left(0\,;\,-\dfrac{1}{2}\,;\,0\right)$, donc $KM=KN=\dfrac{1}{2}$. L'aire du triangle est :

   $$\dfrac{KM\times KN}{2}=\dfrac{1}{8}$$

   **Hauteur.** On a $\overrightarrow{KF}\left(0\,;\,0\,;\,\dfrac{1}{2}\right)$. Ses produits scalaires avec $\overrightarrow{KM}$ et $\overrightarrow{KN}$ sont nuls : la droite $(KF)$ est orthogonale au plan $(KMN).$ La hauteur est donc $KF=\dfrac{1}{2}$.

   **Volume.**

   $$V=\dfrac{1}{3}\times\dfrac{1}{8}\times\dfrac{1}{2}=\dfrac{1}{48}$$

   Le volume du cube est $1^3=1$. Le volume du tétraèdre $FNKM$ représente donc $\dfrac{1}{48}$ du volume du cube.
