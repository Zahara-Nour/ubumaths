Dans le repère $(A\,;\overrightarrow{AD},\overrightarrow{AB},\overrightarrow{AE})$, les points utiles ont pour coordonnées $C(1\,;\,1\,;\,0)$, $F(0\,;\,1\,;\,1)$, $G(1\,;\,1\,;\,1)$ et $H(1\,;\,0\,;\,1)$. Le point $K$ est le milieu de $[HG]$, donc $K\left(1\,;\,\dfrac{1}{2}\,;\,1\right)$.

1. On calcule les coordonnées $\overrightarrow{CF}\,(-1\,;\,0\,;\,1)$ et $\overrightarrow{CK}\,\left(0\,;\,-\dfrac{1}{2}\,;\,1\right)$.

   Ces vecteurs ne sont pas colinéaires : la première coordonnée de $\overrightarrow{CK}$ est nulle, pas celle de $\overrightarrow{CF}$, et $\overrightarrow{CK}$ n'est pas nul. Les points $C$, $F$ et $K$ ne sont donc pas alignés : ils définissent un plan.
2.
   1. $KG=\dfrac{1}{2}$, $GF=1$ et $GC=1$.
   2. La face $BCGF$ est un carré, donc le triangle $FGC$ est rectangle en $G$. Son aire est :

      $$\mathcal{A}_{FGC}=\dfrac{GF\times GC}{2}=\dfrac{1}{2}.$$
   3. L'arête $[HG]$ est orthogonale à la face $BCGF$, et $K$ est sur cette arête. La droite $(KG)$ est donc orthogonale au plan $(FGC)$ : si on prend $FGC$ pour base, la hauteur correspondante est $KG$.

      $$V=\dfrac{1}{3}\times\dfrac{1}{2}\times\dfrac{1}{2}=\dfrac{1}{12}.$$
3.
   1. On calcule deux produits scalaires, dans un repère orthonormé :

      $$\vec{n}\,\cdot\,\overrightarrow{CF}\,=1\times(-1)+2\times0+1\times1=0$$

      et

      $$\vec{n}\,\cdot\,\overrightarrow{CK}\,=1\times0+2\times\left(-\dfrac{1}{2}\right)+1\times1=0.$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(CFK)$ : il est normal à ce plan.
   2. Le vecteur $\vec{n}\,(1\,;\,2\,;\,1)$ est normal au plan $(CFK)$, qui a donc une équation de la forme :

      $$x+2y+z+d=0$$

      Le point $C(1\,;\,1\,;\,0)$ appartient au plan, donc $1+2+0+d=0$, d'où $d=-3$. Une équation du plan $(CFK)$ est bien $x+2y+z-3=0$.
4. La droite $\Delta$ est orthogonale au plan $(CFK)$, donc elle est dirigée par $\vec{n}\,(1\,;\,2\,;\,1)$. Elle passe par $G(1\,;\,1\,;\,1)$. Elle a donc pour représentation paramétrique :

   $$\begin{cases}x=1+t\\
   y=1+2t\\
   z=1+t\end{cases}\quad(t\in\mathbb{R}).$$
5.
   1. Le point $L$ est sur $\Delta$ : ses coordonnées sont $(1+t\,;\,1+2t\,;\,1+t)$ pour un certain réel $t$. Il est aussi dans le plan $(CFK)$. On remplace dans l'équation du plan :

      $$\begin{array}{l}(1+t)+2(1+2t)+(1+t)-3=0\\
      1+6t=0\end{array}$$

      Donc $t=-\dfrac{1}{6}$. On en déduit les coordonnées de $L$ :

      $$L\left(\dfrac{5}{6}\,;\,\dfrac{2}{3}\,;\,\dfrac{5}{6}\right).$$
   2. Le point $L$ est le point de $\Delta$ de paramètre $-\dfrac{1}{6}$, donc $\overrightarrow{GL}\,=-\dfrac{1}{6}\vec{n}$. Comme $\lVert\vec{n}\rVert=\sqrt{1^2+2^2+1^2}=\sqrt{6}$ :

      $$LG=\dfrac{1}{6}\lVert\vec{n}\rVert=\dfrac{\sqrt{6}}{6}.$$
6. On calcule d'une autre façon le volume du tétraèdre $FGCK$, en prenant $CFK$ pour base. La droite $(GL)$ est orthogonale au plan $(CFK)$ et $L$ est dans ce plan : la hauteur correspondante est $LG$. On note $\mathcal{A}$ l'aire du triangle $CFK$. D'après la question 2, le volume vaut $\dfrac{1}{12}$, donc :

   $$\dfrac{1}{3}\times\mathcal{A}\times\dfrac{\sqrt{6}}{6}=\dfrac{1}{12}$$

   c'est-à-dire $\mathcal{A}\times\dfrac{\sqrt{6}}{18}=\dfrac{1}{12}$. On en déduit :

   $$\mathcal{A}=\dfrac{18}{12\sqrt{6}}=\dfrac{3}{2\sqrt{6}}=\dfrac{\sqrt{6}}{4}.$$

   L'aire du triangle $CFK$ est égale à $\dfrac{\sqrt{6}}{4}$ unité d'aire.
