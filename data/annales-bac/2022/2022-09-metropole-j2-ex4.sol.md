1.
   1. Dans la représentation paramétrique de $\mathcal{D}',$ les coefficients de $t$ sont $0,$ $1$ et $1.$ Un vecteur directeur de $\mathcal{D}'$ est donc $\vec{u}\,'\,(0\,;\,1\,;\,1).$
   2. La première coordonnée de $\vec{u}\,'$ est nulle, pas celle de $\vec{u}\,(1\,;\,2\,;\,0),$ et $\vec{u}\,'$ n'est pas nul : les vecteurs $\vec{u}$ et $\vec{u}\,'$ ne sont pas colinéaires. Les droites $\mathcal{D}$ et $\mathcal{D}'$ ne sont donc pas parallèles.
   3. La droite $\mathcal{D}$ passe par $A(2\,;\,4\,;\,0)$ et a pour vecteur directeur $\vec{u}\,(1\,;\,2\,;\,0).$ Une représentation paramétrique est :

      $$\begin{cases}x=2+k\\
      y=4+2k\\
      z=0\end{cases},\ k\in\mathbb{R}$$
2. Le repère est orthonormé. On calcule :

   $$\vec{v}\,\cdot\,\vec{u}\,=2\times1-1\times2+1\times0=0$$

   et de même :

   $$\vec{v}\,\cdot\,\vec{u}\,'=2\times0-1\times1+1\times1=0$$

   Le vecteur $\vec{v}$ est donc orthogonal à $\vec{u}$ et à $\vec{u}\,'$.

   Soit $\vec{w}$ un vecteur directeur de $\Delta.$ La droite $\Delta$ est perpendiculaire à $\mathcal{D}$ et à $\mathcal{D}',$ donc $\vec{w}$ est lui aussi orthogonal à $\vec{u}$ et à $\vec{u}\,'$. Or $\vec{u}$ et $\vec{u}\,'$ ne sont pas colinéaires : ils dirigent un plan, et les vecteurs $\vec{v}$ et $\vec{w}$, non nuls, sont tous les deux normaux à ce plan. Ils sont donc colinéaires.

   Ainsi, $\vec{v}$ est un vecteur directeur de $\Delta.$
3.
   1. Le plan $\mathcal{P}$ est dirigé par $\vec{u}$ et $\vec{v}$, qui ne sont pas colinéaires, car ils sont orthogonaux et non nuls. On calcule :

      $$\vec{n}\,\cdot\,\vec{u}\,=2\times1-1\times2-5\times0=0$$

      et de même :

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\vec{v}&=&2\times2-1\times(-1)-5\times1\\
      &=&4+1-5=0\end{array}$$

      Le vecteur $\vec{n}$, non nul, est orthogonal à deux vecteurs non colinéaires du plan $\mathcal{P}.$ C'est donc un vecteur normal à $\mathcal{P}.$
   2. Le vecteur $\vec{n}\,(2\,;\,-1\,;\,-5)$ est normal à $\mathcal{P},$ donc ce plan a une équation de la forme :

      $$2x-y-5z+d=0$$

      Le point $A(2\,;\,4\,;\,0)$ appartient à $\mathcal{P},$ donc $4-4-0+d=0,$ d'où $d=0.$ Une équation de $\mathcal{P}$ est bien $2x-y-5z=0.$
   3. Le point $M'$ appartient à $\Delta,$ et $\Delta$ est contenue dans $\mathcal{P}$ : le point $M'$ appartient donc à $\mathcal{P}.$ Il appartient aussi à $\mathcal{D}'.$ C'est donc un point commun à $\mathcal{D}'$ et à $\mathcal{P}.$

      On cherche tous les points communs à $\mathcal{D}'$ et à $\mathcal{P}.$ On remplace $x,$ $y$ et $z$ par $3,$ $3+t$ et $3+t$ dans l'équation de $\mathcal{P}$ :

      $$2\times3-(3+t)-5(3+t)=0$$

      On obtient $-12-6t=0,$ donc $t=-2.$ Il n'y a qu'une solution : la droite $\mathcal{D}'$ et le plan $\mathcal{P}$ ont un unique point commun, et c'est $M'.$

      Pour $t=-2,$ on trouve $M'(3\,;\,1\,;\,1).$
4.
   1. La droite $\Delta$ passe par $M'(3\,;\,1\,;\,1)$ et a pour vecteur directeur $\vec{v}\,(2\,;\,-1\,;\,1).$ Une représentation paramétrique est :

      $$\begin{cases}x=3+2s\\
      y=1-s\\
      z=1+s\end{cases},\ s\in\mathbb{R}$$
   2. Le point $M$ est l'unique point commun à $\Delta$ et à $\mathcal{D}.$ On vérifie que le point de coordonnées $(1\,;\,2\,;\,0)$ est sur ces deux droites.

      – Sur $\Delta$ : pour $s=-1,$ on obtient $(3-2\,;\,1+1\,;\,1-1),$ c'est-à-dire $(1\,;\,2\,;\,0).$

      – Sur $\mathcal{D}$ : pour $k=-1,$ on obtient $(2-1\,;\,4-2\,;\,0),$ c'est-à-dire $(1\,;\,2\,;\,0).$

      Donc $M$ a pour coordonnées $(1\,;\,2\,;\,0).$
   3. On a $\overrightarrow{MM'}\,(2\,;\,-1\,;\,1),$ donc :

      $$MM'=\sqrt{2^2+(-1)^2+1^2}=\sqrt{6}.$$
5.
   1. La droite $d$ a pour vecteur directeur $\vec{w}\,'\,(5\,;\,5\,;\,1).$ On calcule :

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\vec{w}\,'&=&2\times5-1\times5-5\times1\\
      &=&10-5-5=0\end{array}$$

      Un vecteur directeur de $d$ est orthogonal à un vecteur normal à $\mathcal{P}$ : la droite $d$ est parallèle au plan $\mathcal{P}.$
   2. Les points $A,$ $M$ et $M'$ appartiennent au plan $\mathcal{P}.$ On prend pour base du tétraèdre $ANMM'$ le triangle $AMM'.$ La hauteur relative à cette base est la distance du point $N$ au plan $\mathcal{P},$ c'est-à-dire $\ell.$

      **Aire de la base.** Le point $M$ est l'intersection des droites perpendiculaires $\mathcal{D}$ et $\Delta.$ Comme $A$ est sur $\mathcal{D}$ et $M'$ sur $\Delta,$ le triangle $AMM'$ est rectangle en $M.$

      On a $\overrightarrow{AM}\,(-1\,;\,-2\,;\,0),$ donc $AM=\sqrt{1+4}=\sqrt{5}.$ De plus, $MM'=\sqrt{6}.$ L'aire du triangle est :

      $$\mathcal{B}=\dfrac{AM\times MM'}{2}=\dfrac{\sqrt{5}\times\sqrt{6}}{2}=\dfrac{\sqrt{30}}{2}$$

      **Volume.** On obtient :

      $$V=\dfrac{1}{3}\times\dfrac{\sqrt{30}}{2}\times\ell=\dfrac{\sqrt{30}}{6}\,\ell.$$
   3. La droite $d$ est parallèle au plan $\mathcal{P}$ : tous ses points sont à la même distance de ce plan. Les points $N_1$ et $N_2$ sont donc à la même distance $\ell$ de $\mathcal{P}.$

      D'après la question précédente, les tétraèdres $AN_1MM'$ et $AN_2MM'$ ont tous les deux pour volume $\dfrac{\sqrt{30}}{6}\,\ell$ : ils ont le même volume.
