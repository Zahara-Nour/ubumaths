1. On lit $B(1\,;\,0\,;\,0)$, $D(0\,;\,1\,;\,0)$, $E(0\,;\,0\,;\,1)$, $G(1\,;\,1\,;\,1)$ et $H(0\,;\,1\,;\,1).$
2.
   1. On calcule les longueurs des trois côtés. Les vecteurs ont pour coordonnées $\overrightarrow{EG}(1\,;\,1\,;\,0)$, $\overrightarrow{GD}(-1\,;\,0\,;\,-1)$ et $\overrightarrow{ED}(0\,;\,1\,;\,-1).$ Le repère est orthonormé, donc :

      $$\begin{array}{l}EG=\sqrt{1^2+1^2+0^2}=\sqrt{2}\\
      GD=\sqrt{(-1)^2+0^2+(-1)^2}=\sqrt{2}\\
      ED=\sqrt{0^2+1^2+(-1)^2}=\sqrt{2}\end{array}$$

      Les trois côtés ont la même longueur : le triangle $EGD$ est **équilatéral**.
   2. On applique la formule admise avec $c=\sqrt{2}$, donc $c^2=2$ :

      $$\dfrac{\sqrt{3}}{4}\times2=\dfrac{\sqrt{3}}{2}$$

      L'aire du triangle $EGD$ est bien égale à $\dfrac{\sqrt{3}}{2}.$
3. Le vecteur $\overrightarrow{BH}$ a pour coordonnées $(-1\,;\,1\,;\,1)$, donc $\overrightarrow{BM}\,=\tfrac{1}{3}\overrightarrow{BH}$ a pour coordonnées $\left(-\dfrac{1}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{1}{3}\right).$

   On note $(x_M\,;\,y_M\,;\,z_M)$ les coordonnées de $M.$ Comme $B(1\,;\,0\,;\,0)$ :

   $$\begin{cases}x_M-1=-\tfrac{1}{3}\\
   y_M-0=\tfrac{1}{3}\\
   z_M-0=\tfrac{1}{3}\end{cases}$$

   Donc $x_M=1-\tfrac{1}{3}=\tfrac{2}{3}$, $y_M=\tfrac{1}{3}$ et $z_M=\tfrac{1}{3}.$

   Le point $M$ a bien pour coordonnées $\left(\dfrac{2}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{1}{3}\right).$
4.
   1. On calcule deux produits scalaires avec $\overrightarrow{EG}(1\,;\,1\,;\,0)$ et $\overrightarrow{ED}(0\,;\,1\,;\,-1)$ :

      $$\begin{array}{l}\vec{n}\,\cdot\,\overrightarrow{EG}\,=-1+1+0=0\\
      \vec{n}\,\cdot\,\overrightarrow{ED}\,=0+1-1=0\end{array}$$

      Les vecteurs $\overrightarrow{EG}$ et $\overrightarrow{ED}$ ne sont pas colinéaires, car $E$, $G$ et $D$ sont les sommets d'un triangle équilatéral. Le vecteur $\vec{n}$ est donc orthogonal à deux vecteurs non colinéaires du plan $(EGD).$ Il est donc normal à ce plan.
   2. Le vecteur $\vec{n}\,(-1\,;\,1\,;\,1)$ est normal au plan $(EGD)$, qui a donc une équation de la forme :

      $$-x+y+z+d=0$$

      Le point $E(0\,;\,0\,;\,1)$ appartient au plan, donc $1+d=0$, d'où $d=-1.$ Une équation du plan $(EGD)$ est bien $-x+y+z-1=0.$
   3. La droite $\mathcal{D}$ est orthogonale au plan $(EGD)$, donc $\vec{n}\,(-1\,;\,1\,;\,1)$ est un vecteur directeur de $\mathcal{D}.$ De plus, $\mathcal{D}$ passe par $M\left(\dfrac{2}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{1}{3}\right).$ Une représentation paramétrique de $\mathcal{D}$ est donc bien :

      $$\begin{cases}x=\tfrac{2}{3}-t\\
      y=\tfrac{1}{3}+t\\
      z=\tfrac{1}{3}+t\end{cases},\ t\in\mathbb{R}$$
5.
   1. La hauteur issue de $M$ est la droite passant par $M$ et orthogonale au plan $(EGD)$ : c'est la droite $\mathcal{D}.$ Le point $K$ est donc l'intersection de $\mathcal{D}$ et du plan $(EGD).$

      On remplace $x$, $y$ et $z$ par leurs expressions en fonction de $t$ dans l'équation du plan :

      $$-\left(\tfrac{2}{3}-t\right)+\left(\tfrac{1}{3}+t\right)+\left(\tfrac{1}{3}+t\right)-1=0$$

      c'est-à-dire $3t-1=0$, donc $t=\dfrac{1}{3}.$

      On obtient $x=\tfrac{2}{3}-\tfrac{1}{3}=\tfrac{1}{3}$ et $y=z=\tfrac{1}{3}+\tfrac{1}{3}=\tfrac{2}{3}.$

      Le point $K$ a bien pour coordonnées $\left(\dfrac{1}{3}\,;\,\dfrac{2}{3}\,;\,\dfrac{2}{3}\right).$
   2. On choisit pour base le triangle $EGD$, d'aire $b=\dfrac{\sqrt{3}}{2}.$ La hauteur associée est $h=MK.$

      Le point $K$ correspond à $t=\dfrac{1}{3}$, donc $\overrightarrow{MK}\,=\tfrac{1}{3}\vec{n}$.

      Or $\lVert\vec{n}\rVert=\sqrt{(-1)^2+1^2+1^2}=\sqrt{3}.$ Donc :

      $$h=\dfrac{1}{3}\lVert\vec{n}\rVert=\dfrac{\sqrt{3}}{3}$$

      On calcule d'abord le produit $b\times h$ :

      $$b\times h=\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{3}}{3}=\dfrac{3}{6}=\dfrac{1}{2}$$

      Le volume est donc :

      $$V=\dfrac{b\times h}{3}=\dfrac{1}{2}\times\dfrac{1}{3}=\dfrac{1}{6}$$

      Le volume de la pyramide $GEDM$ est égal à $\dfrac{1}{6}$ unité de volume.
