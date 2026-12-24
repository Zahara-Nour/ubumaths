1.
   1. Dans le repère $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$, on a $C(1\,;\,1\,;\,0)$, $F(1\,;\,0\,;\,1)$ et $G(1\,;\,1\,;\,1)$.
   2. On calcule $\overrightarrow{CF}\,(0\,;\,-1\,;\,1)$ et $\overrightarrow{CI}\left(-1\,;\,-\tfrac{1}{2}\,;\,1\right)$.

      Ces deux vecteurs ne sont pas colinéaires : la première coordonnée de $\overrightarrow{CF}$ est nulle, pas celle de $\overrightarrow{CI}$, et $\overrightarrow{CF}$ n'est pas nul. Ils dirigent donc le plan $(CFI)$.

      Le repère est orthonormé, donc :

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{CF}&=&1\times0+2\times(-1)+2\times1\\
      &=&0\end{array}$$

      et :

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{CI}&=&1\times(-1)+2\times\left(-\tfrac{1}{2}\right)+2\times1\\
      &=&-1-1+2=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(CFI)$. Il est donc normal à ce plan.
   3. Le vecteur $\vec{n}\,(1\,;\,2\,;\,2)$ est normal au plan $(CFI)$, qui a donc une équation de la forme $x+2y+2z+d=0$.

      Le point $C(1\,;\,1\,;\,0)$ appartient au plan, donc $1+2+0+d=0$, d'où $d=-3$. Une équation cartésienne du plan $(CFI)$ est bien $x+2y+2z-3=0$.
2.
   1. La droite $d$ est orthogonale au plan $(CFI)$, donc $\vec{n}\,(1\,;\,2\,;\,2)$ est un vecteur directeur. Elle passe par $G(1\,;\,1\,;\,1)$. Une représentation paramétrique est :

      $$\begin{cases}x=1+t\\
      y=1+2t\\
      z=1+2t\end{cases},\ t\in\mathbb{R}$$
   2. Le projeté orthogonal de $G$ sur le plan $(CFI)$ est l'intersection de la droite $d$ et de ce plan. On cherche donc le réel $t$ tel que :

      $$(1+t)+2(1+2t)+2(1+2t)-3=0$$

      On réduit : $9t+2=0$, donc $t=-\dfrac{2}{9}$. On remplace dans la représentation paramétrique :

      $$x=1-\dfrac{2}{9}=\dfrac{7}{9}$$

      et :

      $$y=z=1-\dfrac{4}{9}=\dfrac{5}{9}$$

      Le projeté orthogonal de $G$ sur le plan $(CFI)$ est bien le point $K\left(\dfrac{7}{9}\,;\,\dfrac{5}{9}\,;\,\dfrac{5}{9}\right)$.
   3. La distance du point $G$ au plan $(CFI)$ est la longueur $GK$, car $K$ est le projeté orthogonal de $G$ sur ce plan. Le point $K$ correspond au paramètre $t=-\dfrac{2}{9}$, donc $\overrightarrow{GK}\,=\,-\dfrac{2}{9}\vec{n}$.

      Comme $\lVert\vec{n}\rVert=\sqrt{1^2+2^2+2^2}=3$ :

      $$GK=\dfrac{2}{9}\times3=\dfrac{2}{3}.$$
3.
   1. On prend pour base le triangle $CFG$, contenu dans la face $BCGF$. Il est rectangle en $G$ avec $GC=GF=1$, donc son aire vaut $\dfrac{1\times1}{2}=\dfrac{1}{2}$.

      La hauteur associée est la distance du point $I$ au plan de la face $BCGF$. Le point $I$ est sur l'arête $[EH]$, contenue dans la face $ADHE$. Cette face est parallèle à $BCGF$ et les deux plans sont à la distance $AB=1$. La hauteur vaut donc $1$, et :

      $$V=\dfrac{1}{3}\times\dfrac{1}{2}\times1=\dfrac{1}{6}.$$
   2. On prend maintenant pour base le triangle $CFI$, d'aire $S$. La hauteur associée est la distance du point $G$ au plan $(CFI)$, égale à $\dfrac{2}{3}$. Donc :

      $$V=\dfrac{1}{3}\times S\times\dfrac{2}{3}=\dfrac{2}{9}S$$

      Or $V=\dfrac{1}{6}$, donc :

      $$S=\dfrac{1}{6}\times\dfrac{9}{2}=\dfrac{3}{4}$$

      L'aire du triangle $CFI$ est égale à $\dfrac{3}{4}$ d'unité d'aire.
