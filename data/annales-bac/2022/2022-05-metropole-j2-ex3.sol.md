Le repère $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$ est orthonormé, car $ABCDEFGH$ est un cube. L'unité de longueur est l'arête du cube.

1. On lit $E(0\,;\,0\,;\,1)$, $F(1\,;\,0\,;\,1)$ et $G(1\,;\,1\,;\,1)$.

   Le point $K$ est le milieu de $[BC]$, avec $B(1\,;\,0\,;\,0)$ et $C(1\,;\,1\,;\,0)$. Donc $K\left(1\,;\,\dfrac{1}{2}\,;\,0\right)$.
2. On calcule les coordonnées de deux vecteurs du plan $(EGK)$ : $\overrightarrow{EG}\,(1\,;\,1\,;\,0)$ et $\overrightarrow{EK}\,\left(1\,;\,\dfrac{1}{2}\,;\,-1\right)$.

   Ces vecteurs ne sont pas colinéaires : la troisième coordonnée de $\overrightarrow{EG}$ est nulle, pas celle de $\overrightarrow{EK}$, et $\overrightarrow{EG}$ n'est pas nul.

   On calcule les produits scalaires avec $\vec{n}$ :
   - $\vec{n}\,\cdot\,\overrightarrow{EG}\,=2\times1-2\times1+1\times0=0$ ;
   - $\vec{n}\,\cdot\,\overrightarrow{EK}\,=2\times1-2\times\dfrac{1}{2}+1\times(-1)=0$.

   Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(EGK)$ : il est orthogonal à ce plan.
3. Le vecteur $\vec{n}\,(2\,;\,-2\,;\,1)$ est normal au plan $(EGK)$. Ce plan a donc une équation de la forme :

   $$2x-2y+z+d=0$$

   Le point $E(0\,;\,0\,;\,1)$ appartient au plan, donc $1+d=0$, d'où $d=-1$. Une équation du plan $(EGK)$ est bien $2x-2y+z-1=0$.
4. La droite $(d)$ est orthogonale au plan $(EGK)$, donc $\vec{n}\,(2\,;\,-2\,;\,1)$ est un vecteur directeur de $(d)$. Elle passe par $F(1\,;\,0\,;\,1)$. Une représentation paramétrique est :

   $$\begin{cases}x=1+2t\\
   y=-2t\\
   z=1+t\end{cases},\ t\in\mathbb{R}$$
5. Le point $L$ est l'intersection de la droite $(d)$ et du plan $(EGK)$. On cherche $t$ tel que :

   $$2(1+2t)-2\times(-2t)+(1+t)-1=0$$

   On développe et on réduit : $9t+2=0$, donc $t=-\dfrac{2}{9}$.

   On remplace $t$ par cette valeur :
   - $x_L=1-\dfrac{4}{9}=\dfrac{5}{9}$ ;
   - $y_L=\dfrac{4}{9}$ ;
   - $z_L=1-\dfrac{2}{9}=\dfrac{7}{9}$.

   On obtient bien $L\left(\dfrac{5}{9}\,;\,\dfrac{4}{9}\,;\,\dfrac{7}{9}\right)$.
6. Le point $L$ correspond au paramètre $t=-\dfrac{2}{9}$ sur la droite $(d)$, donc $\overrightarrow{FL}\,=-\dfrac{2}{9}\vec{n}$.

   Or $\lVert\vec{n}\rVert=\sqrt{2^2+(-2)^2+1^2}=\sqrt{9}=3$. Donc :

   $$LF=\dfrac{2}{9}\times3=\dfrac{2}{3}.$$
7. Le triangle $EFG$ est rectangle en $F$, avec $EF=FG=1$, car $EFGH$ est une face du cube. Son aire est :

   $$\dfrac{EF\times FG}{2}=\dfrac{1}{2}$$

   On prend ce triangle pour base du tétraèdre $EFGK$. Le point $K$ appartient à la face $ABCD$, parallèle à la face $EFGH$. La distance entre ces deux faces est l'arête du cube : la hauteur issue de $K$ mesure donc $1$. Ainsi :

   $$V=\dfrac{1}{3}\times\dfrac{1}{2}\times1=\dfrac{1}{6}.$$
8. On prend maintenant pour base le triangle $EGK$. La hauteur relative à cette base est $LF$, car $L$ est le projeté orthogonal de $F$ sur le plan $(EGK)$. On note $S$ l'aire du triangle $EGK$ :

   $$V=\dfrac{1}{3}\times S\times\dfrac{2}{3}=\dfrac{2}{9}S$$

   Comme $V=\dfrac{1}{6}$, on obtient :

   $$S=\dfrac{1}{6}\times\dfrac{9}{2}=\dfrac{3}{4}.$$
9. Les points $P$, $M$ et $N$ sont les milieux des côtés du triangle $EGK$. D'après le théorème des milieux, chaque côté du triangle $PMN$ mesure la moitié d'un côté du triangle $EGK.$

   Le triangle $PMN$ est donc une réduction du triangle $EGK$, de rapport $\dfrac{1}{2}$. Son aire $S'$ est donc égale à $S$ multipliée par $\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$ :

   $$S'=\dfrac{1}{4}\times\dfrac{3}{4}=\dfrac{3}{16}$$

   Les points $P$, $M$ et $N$ appartiennent au plan $(EGK)$. La hauteur du tétraèdre $FPMN$ issue de $F$ est donc encore $LF=\dfrac{2}{3}$. Son volume est :

   $$\dfrac{1}{3}\times\dfrac{3}{16}\times\dfrac{2}{3}=\dfrac{1}{24}.$$
