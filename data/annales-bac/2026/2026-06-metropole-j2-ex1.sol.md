1. On calcule les coordonnées des vecteurs : $\overrightarrow{AB}\,(1\,;\,-3\,;\,-1)$ et $\overrightarrow{AC}\,(-2\,;\,-2\,;\,0)$.

   La troisième coordonnée de $\overrightarrow{AC}\,$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AC}\,$ n'est pas le vecteur nul. Ces deux vecteurs ne sont donc pas colinéaires.

   Les points $A$, $B$ et $C$ ne sont pas alignés : ils définissent un plan.
2.
   1. On calcule les produits scalaires, dans un repère orthonormé :

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{AB}&=&1\times1+(-1)\times(-3)\\
      &&+4\times(-1)\\
      &=&0\end{array}$$

      puis

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{AC}&=&1\times(-2)+(-1)\times(-2)\\
      &&+4\times0\\
      &=&0\end{array}$$

      Le vecteur $\vec{n}\,$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$, donc il est normal à ce plan.
   2. Le vecteur $\vec{n}\,(1\,;\,-1\,;\,4)$ est normal au plan $(ABC)$, donc ce plan a une équation de la forme $x-y+4z+d=0$.

      Le point $A(2\,;\,1\,;\,1)$ appartient au plan, donc $2-1+4\times1+d=0$, d'où $d=-5$.

      Une équation cartésienne du plan $(ABC)$ est bien $x-y+4z-5=0$.
3. La droite $\Delta$ est orthogonale au plan $(ABC)$, donc $\vec{n}\,(1\,;\,-1\,;\,4)$ est un vecteur directeur de $\Delta$. De plus, $\Delta$ passe par $D(0\,;\,0\,;\,2)$. On en déduit une représentation paramétrique de $\Delta$ :

   $$\begin{cases}x=0+1\times t\\
   y=0-1\times t\\
   z=2+4\times t\end{cases}\quad\text{avec }t\in\mathbb{R}$$

   On retrouve bien la représentation de l'énoncé.
4. Le projeté orthogonal de $D$ sur le plan $(ABC)$ est le point d'intersection de $\Delta$ et de ce plan. On remplace $x$, $y$ et $z$ dans l'équation du plan :

   $$t-(-t)+4(2+4t)-5=0$$

   c'est-à-dire $18t+3=0$, soit $t=-\dfrac{1}{6}$.

   Pour cette valeur de $t$, on obtient $x=-\dfrac{1}{6}$ et $y=\dfrac{1}{6}$, puis :

   $$z=2+4\times\left(-\dfrac{1}{6}\right)=2-\dfrac{2}{3}=\dfrac{4}{3}$$

   Le projeté orthogonal de $D$ est bien le point $H\left(-\dfrac{1}{6}\,;\,\dfrac{1}{6}\,;\,\dfrac{4}{3}\right)$.
5.
   1. On a $\overrightarrow{BA}\,(-1\,;\,3\,;\,1)$ et $\overrightarrow{BC}\,(-3\,;\,1\,;\,1)$. Le repère est orthonormé, donc :

      $$BA=\sqrt{(-1)^2+3^2+1^2}=\sqrt{11}$$

      et

      $$BC=\sqrt{(-3)^2+1^2+1^2}=\sqrt{11}$$

      Donc $BA=BC$ : le triangle $ABC$ est isocèle en $B$.
   2. On note $I$ le milieu de $[AC]$. Le triangle est isocèle en $B$, donc la médiane $(BI)$ est aussi la hauteur issue de $B$.

      Les coordonnées de $I$ sont $\left(\dfrac{2+0}{2}\,;\,\dfrac{1-1}{2}\,;\,\dfrac{1+1}{2}\right)$, donc $I(1\,;\,0\,;\,1)$.

      On en déduit $\overrightarrow{BI}\,(-2\,;\,2\,;\,1)$, puis :

      $$BI=\sqrt{(-2)^2+2^2+1^2}=\sqrt{9}=3$$

      D'autre part, $AC=\sqrt{(-2)^2+(-2)^2+0^2}=\sqrt{8}=2\sqrt{2}$.

      L'aire du triangle $ABC$ est donc :

      $$\dfrac{AC\times BI}{2}=\dfrac{2\sqrt{2}\times3}{2}=3\sqrt{2}.$$
6.
   1. On prend le triangle $ABC$ comme base. La hauteur relative à cette base est $DH$, car $H$ est le projeté orthogonal de $D$ sur le plan $(ABC)$.

      Sur $\Delta$, le point $H$ correspond à $t=-\dfrac{1}{6}$ et $D$ à $t=0$, donc $\overrightarrow{DH}\,=-\dfrac{1}{6}\,\vec{n}$.

      Comme $\lVert\vec{n}\rVert=\sqrt{1^2+(-1)^2+4^2}=\sqrt{18}=3\sqrt{2}$, on obtient :

      $$DH=\dfrac{1}{6}\times3\sqrt{2}=\dfrac{\sqrt{2}}{2}$$

      On en déduit le volume du tétraèdre $ABCD\;:$

      $$V=\dfrac{1}{3}\times3\sqrt{2}\times\dfrac{\sqrt{2}}{2}=\dfrac{2}{2}=1.$$
   2. On prend maintenant le triangle $BCD$ comme base, et on note $S$ son aire. La hauteur relative à cette base est la distance du point $A$ au plan $(BCD)$, c'est-à-dire $\sqrt{2}$. Le volume est toujours $1$ :

      $$\dfrac{1}{3}\times S\times\sqrt{2}=1$$

      Donc :

      $$S=\dfrac{3}{\sqrt{2}}=\dfrac{3\sqrt{2}}{2}.$$

      L'aire du triangle $BCD$ est $\dfrac{3\sqrt{2}}{2}$.
7.
   1. Les points $A$, $B$, $C$ et $D_k$ sont coplanaires si et seulement si $D_k$ appartient au plan $(ABC)$, c'est-à-dire :

      $$0-0+4k-5=0$$

      Cela donne $k=\dfrac{5}{4}$.

      Pour cette valeur de $k$, le point $D_k$ est dans le plan $(ABC)$ : il est son propre projeté orthogonal. Le projeté cherché est donc $D_k$ lui-même, de coordonnées $\left(0\,;\,0\,;\,\dfrac{5}{4}\right)$.
   2. Le point $A$ appartient au plan $(ABC)$. Il est donc le projeté orthogonal de $D_k$ sur ce plan si et seulement si $\overrightarrow{AD_k}\,$ est colinéaire à $\vec{n}$.

      On a $\overrightarrow{AD_k}\,(-2\,;\,-1\,;\,k-1)$ et $\vec{n}\,(1\,;\,-1\,;\,4)$. S'il existe un réel $\lambda$ tel que $\overrightarrow{AD_k}\,=\lambda\,\vec{n}$, la première coordonnée donne $\lambda=-2$ et la deuxième donne $-\lambda=-1$, donc $\lambda=1$. C'est impossible.

      Quel que soit $k$, ces vecteurs ne sont pas colinéaires. **On ne peut donc pas trouver une telle valeur.**
