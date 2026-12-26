1. On calcule les coordonnées de deux vecteurs : $\overrightarrow{AB}\,(1\,;\,-2\,;\,1)$ et $\overrightarrow{AC}\,(-1\,;\,-2\,;\,3).$

   Pour passer de la première coordonnée de $\overrightarrow{AB}$ à celle de $\overrightarrow{AC}$, on multiplie par $-1$. Pour la deuxième coordonnée, on multiplie par $1$. Les coordonnées ne sont pas proportionnelles : les vecteurs ne sont pas colinéaires.

   Les points $A$, $B$ et $C$ ne sont donc pas alignés : ils définissent un plan.
2.
   1. On calcule les deux produits scalaires :

      $$\vec{n}\,\cdot\overrightarrow{AB}\,=1\times1+1\times(-2)+1\times1=0$$

      et

      $$\begin{array}{l}\vec{n}\,\cdot\overrightarrow{AC}\\
      =1\times(-1)+1\times(-2)+1\times3\\
      =0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$ : il est normal à ce plan.
   2. Le plan $(ABC)$ a pour vecteur normal $\vec{n}\,(1\,;\,1\,;\,1)$, donc une équation de la forme $x+y+z+d=0$. Le point $A(1\,;\,1\,;\,-4)$ appartient au plan : $1+1-4+d=0$, d'où $d=2$. Une équation cartésienne du plan $(ABC)$ est bien $x+y+z+2=0.$
3.
   1. On remplace par les coordonnées de $\Omega(1\,;\,1\,;\,2)$ dans l'équation : $1+1+2+2=6$. Ce nombre n'est pas nul, donc $\Omega$ n'appartient pas au plan $(ABC).$
   2. La droite $(\Omega H)$ est orthogonale au plan $(ABC)$ : le vecteur $\vec{n}\,(1\,;\,1\,;\,1)$ la dirige. Elle passe par $\Omega(1\,;\,1\,;\,2)$, donc elle a pour représentation paramétrique :

      $$\begin{cases}x=1+t\\
      y=1+t\\
      z=2+t\end{cases},\ t\in\mathbb{R}$$

      Le point $H$ est l'intersection de cette droite et du plan $(ABC)$. On remplace dans l'équation du plan :

      $$\begin{array}{cl}&(1+t)+(1+t)+(2+t)+2=0\\
      \iff&3t+6=0\\
      \iff&t=-2\end{array}$$

      Pour $t=-2$, on obtient $x=-1$, $y=-1$ et $z=0$. Le point $H$ a donc pour coordonnées $(-1\,;\,-1\,;\,0).$
4. Le point $H$ est le projeté orthogonal de $\Omega$ sur le plan $(ABC)$ : c'est le point de ce plan le plus proche de $\Omega$, et c'est le seul à cette distance.

   En effet, si $N$ est un point du plan distinct de $H$, le triangle $\Omega HN$ est rectangle en $H$. Son hypoténuse $[\Omega N]$ est plus longue que le côté $[\Omega H]$ : $\Omega N>\Omega H=2\sqrt{3}.$

   Comme $\Omega N$ n'est pas égal à $2\sqrt{3}$, le point $N$ n'appartient pas à la sphère $S.$
5. On vérifie les deux conditions de la définition.

   **Le point $K$ appartient à $\mathcal{P}$ et à $S$.** Avec $K(3\,;\,3\,;\,0)$, on a $3+3-0-6=0$, donc $K\in\mathcal{P}$. De plus, $\overrightarrow{\Omega K}\,(2\,;\,2\,;\,-2)$, donc :

   $$\Omega K=\sqrt{2^2+2^2+(-2)^2}=\sqrt{12}=2\sqrt{3}$$

   Donc $K\in S$, et ainsi $K\in\mathcal{P}\cap S.$

   **La droite $(\Omega K)$ est orthogonale à $\mathcal{P}$.** D'après son équation, le plan $\mathcal{P}$ a pour vecteur normal $\vec{m}\,(1\,;\,1\,;\,-1)$. Or $\overrightarrow{\Omega K}\,=2\,\vec{m}$ : la droite $(\Omega K)$ est dirigée par un vecteur normal à $\mathcal{P}$, donc $(\Omega K)\perp\mathcal{P}.$

   Le plan $\mathcal{P}$ est bien tangent à la sphère $S$ au point $K.$
6. Un point $M(x\,;\,y\,;\,z)$ appartient à $(\Delta)$ si et seulement si ses coordonnées vérifient les équations des deux plans :

   $$\begin{cases}x+y+z+2=0\\
   x+y-z-6=0\end{cases}$$

   On soustrait la deuxième équation de la première : $2z+8=0$, donc $z=-4$. On remplace dans la première équation : $x+y-4+2=0$, donc $x+y=2$, soit $y=2-x$. Le système équivaut donc à :

   $$\begin{cases}y=2-x\\
   z=-4\end{cases}$$

   On choisit $x$ comme paramètre, en posant $x=t$. Une représentation paramétrique de la droite $(\Delta)$ est :

   $$\begin{cases}x=t\\
   y=2-t\\
   z=-4\end{cases},\ t\in\mathbb{R}.$$
