1.
   1. Dans la représentation paramétrique, les coefficients de $t$ sont les coordonnées d'un vecteur directeur de $\mathcal{D}$ : $\vec{u}\,(2\,;\,-1\,;\,2)$.
   2. On cherche $t$ tel que $1+2t=-1$ : on trouve $t=-1$. Pour cette valeur, $y=2-(-1)=3$ et $z=2+2\times(-1)=0$. On retrouve les trois coordonnées de $B$, donc $B$ appartient à $\mathcal{D}$.
   3. Le vecteur $\overrightarrow{AB}$ a pour coordonnées $(0\,;\,2\,;\,-3)$. Le repère est orthonormé, donc :

      $$\begin{array}{rcl}\overrightarrow{AB}\,\cdot\,\vec{u}&=&0\times2+2\times(-1)+(-3)\times2\\
      &=&-8.\end{array}$$
2.
   1. Le plan $\mathcal{P}$ est orthogonal à $\mathcal{D}$, donc $\vec{u}\,(2\,;\,-1\,;\,2)$ est un vecteur normal de $\mathcal{P}$. Le plan a une équation de la forme :

      $$2x-y+2z+d=0$$

      Le point $A(-1\,;\,1\,;\,3)$ appartient à $\mathcal{P}$, donc $-2-1+6+d=0$, d'où $d=-3$. Une équation de $\mathcal{P}$ est bien $2x-y+2z-3=0$.
   2. Le point $H$ appartient à $\mathcal{D}$ : il existe un réel $t$ tel que $H(1+2t\,;\,2-t\,;\,2+2t)$. Il appartient aussi à $\mathcal{P}$, donc :

      $$2(1+2t)-(2-t)+2(2+2t)-3=0$$

      On développe et on réduit : $9t+1=0$, donc $t=-\dfrac{1}{9}$.

      On remplace $t$ par cette valeur. On trouve $x_H=1-\tfrac{2}{9}=\tfrac{7}{9}$, puis $y_H=2+\tfrac{1}{9}=\tfrac{19}{9}$ et $z_H=2-\tfrac{2}{9}=\tfrac{16}{9}$.

      On obtient bien $H\left(\dfrac{7}{9}\,;\,\dfrac{19}{9}\,;\,\dfrac{16}{9}\right)$.
   3. Le vecteur $\overrightarrow{AH}$ a pour coordonnées $\left(\dfrac{16}{9}\,;\,\dfrac{10}{9}\,;\,-\dfrac{11}{9}\right)$. Donc :

      $$AH^2=\dfrac{16^2+10^2+(-11)^2}{81}=\dfrac{477}{81}=\dfrac{53}{9}$$

      et $AH=\dfrac{\sqrt{53}}{3}$.
3.
   1. Les points $H$ et $B$ appartiennent tous les deux à $\mathcal{D}$. Le vecteur $\overrightarrow{HB}$ est donc colinéaire au vecteur directeur $\vec{u}$, qui n'est pas nul : il existe un réel $k$ tel que $\overrightarrow{HB}\,=k\,\vec{u}$.
   2. D'après la relation de Chasles, $\overrightarrow{AB}\,=\,\overrightarrow{AH}\,+\,\overrightarrow{HB}$. Donc :

      $$\overrightarrow{AB}\,\cdot\,\vec{u}\;=\;\overrightarrow{AH}\,\cdot\,\vec{u}\;+\;\overrightarrow{HB}\,\cdot\,\vec{u}$$

      Les points $A$ et $H$ appartiennent au plan $\mathcal{P}$, de vecteur normal $\vec{u}$, donc $\overrightarrow{AH}\,\cdot\,\vec{u}=0$. De plus $\overrightarrow{HB}\,=k\,\vec{u}$. Il reste :

      $$\overrightarrow{AB}\,\cdot\,\vec{u}=k\,\vec{u}\,\cdot\,\vec{u}=k\,\lVert\vec{u}\rVert^2$$

      Comme $\vec{u}$ n'est pas nul, on peut diviser par $\lVert\vec{u}\rVert^2$ :

      $$k=\dfrac{\overrightarrow{AB}\,\cdot\,\vec{u}}{\lVert\vec{u}\rVert^2}.$$
   3. On a $\lVert\vec{u}\rVert^2=2^2+(-1)^2+2^2=9$ et $\overrightarrow{AB}\,\cdot\,\vec{u}=-8$, donc $k=-\dfrac{8}{9}$.

      Le vecteur $\overrightarrow{HB}\,=-\tfrac{8}{9}\vec{u}$ a donc pour coordonnées $\left(-\dfrac{16}{9}\,;\,\dfrac{8}{9}\,;\,-\dfrac{16}{9}\right)$.

      Or $\overrightarrow{HB}$ a pour coordonnées $(-1-x_H\,;\,3-y_H\,;\,-z_H)$. On en déduit $x_H=-1+\tfrac{16}{9}=\tfrac{7}{9}$, puis $y_H=3-\tfrac{8}{9}=\tfrac{19}{9}$ et $z_H=\tfrac{16}{9}$.

      On retrouve les coordonnées de la question **2.b**.
4. On choisit pour base du tétraèdre $ABCH$ le triangle $ACH$. Les points $A$, $C$ et $H$ appartiennent au plan $\mathcal{P}$.

   La droite $(BH)$ est la droite $\mathcal{D}$, orthogonale à $\mathcal{P}$. La hauteur relative à cette base est donc $BH$.

   Comme $\overrightarrow{HB}\,=-\dfrac{8}{9}\vec{u}$ et $\lVert\vec{u}\rVert=\sqrt{9}=3$ :

   $$BH=\dfrac{8}{9}\times3=\dfrac{8}{3}$$

   On note $S$ l'aire du triangle $ACH$. Le volume du tétraèdre est :

   $$\dfrac{1}{3}\times S\times\dfrac{8}{3}=\dfrac{8}{9}S$$

   Ce volume est égal à $\dfrac{8}{9}$, donc $S=1$. L'aire du triangle $ACH$ est égale à $1$ unité d'aire.
