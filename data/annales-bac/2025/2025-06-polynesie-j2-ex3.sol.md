1. On calcule $\overrightarrow{AB}\,(-2\,;\,1\,;\,5)$ et $\overrightarrow{AC}\,(-1\,;\,-2\,;\,0)$.

   La troisième coordonnée de $\overrightarrow{AC}$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AC}$ n'est pas le vecteur nul : ces vecteurs ne sont pas colinéaires. Les points $A$, $B$ et $C$ ne sont donc pas alignés : ils déterminent un plan.
2. Le repère est orthonormé, donc :

   $$\overrightarrow{AB}\,\cdot\,\overrightarrow{AC}\,=-2\times(-1)+1\times(-2)+5\times0$$

   Ce produit scalaire vaut $2-2+0=0$. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont orthogonaux, donc le triangle $ABC$ est rectangle en $A$.
3.
   1. On calcule les produits scalaires de $\vec{u}\,(2\,;\,-1\,;\,1)$ avec $\overrightarrow{AB}$ et $\overrightarrow{AC}$ :

      $$\vec{u}\,\cdot\,\overrightarrow{AB}\,=-4-1+5=0$$

      et

      $$\vec{u}\,\cdot\,\overrightarrow{AC}\,=-2+2+0=0$$

      Le vecteur $\vec{u}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. Il est donc normal à ce plan, et la droite $\Delta$, dirigée par $\vec{u}$, est orthogonale au plan $(ABC)$.
   2. Le vecteur $\vec{u}\,(2\,;\,-1\,;\,1)$ est normal au plan $(ABC)$. Ce plan a donc une équation de la forme :

      $$2x-y+z+e=0$$

      Le point $A(1\,;\,3\,;\,0)$ appartient au plan, donc $2\times1-3+0+e=0$, d'où $e=1$. Une équation du plan $(ABC)$ est bien $2x-y+z+1=0$.
   3. La droite $\Delta$ passe par $D(-2\,;\,2\,;\,1)$ et a pour vecteur directeur $\vec{u}\,(2\,;\,-1\,;\,1)$. Elle a pour représentation paramétrique :

      $$\begin{cases}x=-2+2t\\
      y=2-t\\
      z=1+t\end{cases}\quad\text{où }t\in\mathbb{R}$$
4. Le projeté orthogonal de $D$ sur le plan $(ABC)$ est le point d'intersection du plan et de la droite orthogonale au plan passant par $D$, c'est-à-dire $\Delta$.

   **Le point $H$ est sur $\Delta$.** On prend $t=\dfrac{2}{3}$ :
   - $x=-2+\dfrac{4}{3}=-\dfrac{2}{3}$ ;
   - $y=2-\dfrac{2}{3}=\dfrac{4}{3}$ ;
   - $z=1+\dfrac{2}{3}=\dfrac{5}{3}$.

   **Le point $H$ est dans le plan $(ABC)$.** On remplace dans l'équation du plan :

   $$2\times\left(-\dfrac{2}{3}\right)-\dfrac{4}{3}+\dfrac{5}{3}+1=-\dfrac{3}{3}+1=0$$

   Donc $H$ est bien le projeté orthogonal de $D$ sur le plan $(ABC)$.
5.
   1. Le point $H$ est le point de $\Delta$ de paramètre $t=\dfrac{2}{3}$, donc $\overrightarrow{DH}\,=\dfrac{2}{3}\vec{u}$. Or :

      $$\lVert\vec{u}\rVert=\sqrt{2^2+(-1)^2+1^2}=\sqrt{6}$$

      Donc $DH=\dfrac{2}{3}\times\sqrt{6}=\dfrac{2\sqrt{6}}{3}$.
   2. On prend pour base le triangle $ABC$. La hauteur correspondante est $DH$, car $H$ est le projeté orthogonal de $D$ sur le plan $(ABC)$.

      Le triangle $ABC$ est rectangle en $A$, avec :

      $$AB=\sqrt{(-2)^2+1^2+5^2}=\sqrt{30}$$

      et

      $$AC=\sqrt{(-1)^2+(-2)^2+0^2}=\sqrt{5}$$

      Son aire est donc :

      $$B=\dfrac{AB\times AC}{2}=\dfrac{\sqrt{150}}{2}=\dfrac{5\sqrt{6}}{2}$$

      On en déduit le volume du tétraèdre :

      $$V=\dfrac{1}{3}\times\dfrac{5\sqrt{6}}{2}\times\dfrac{2\sqrt{6}}{3}$$

      Or $5\sqrt{6}\times2\sqrt{6}=60$, donc $V=\dfrac{60}{18}=\dfrac{10}{3}$.

      Le volume du tétraèdre $ABCD$ est $\dfrac{10}{3}$ unités de volume.
6. La droite $d$ a pour vecteur directeur $\vec{v}\,(-2\,;\,-3\,;\,1)$. Le vecteur $\vec{u}$ est normal au plan $(ABC)$, et :

   $$\vec{u}\,\cdot\,\vec{v}\,=2\times(-2)-1\times(-3)+1\times1=0$$

   Le vecteur $\vec{v}$ est orthogonal à $\vec{u}$ : **la droite $d$ est parallèle au plan $(ABC)$**.

   De plus, pour $k=0$, on obtient le point de $d$ de coordonnées $(1\,;\,0\,;\,1)$. Or $2\times1-0+1+1=4$, qui n'est pas nul : ce point n'est pas dans le plan. La droite $d$ est donc strictement parallèle au plan $(ABC)$.
