1. On calcule les coordonnées de deux vecteurs : $\overrightarrow{AB}\,(1\,;\,1\,;\,-4)$ et $\overrightarrow{AC}\,(0\,;\,1\,;\,-2)$.

   La première coordonnée de $\overrightarrow{AC}$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AC}$ n'est pas nul : ces vecteurs ne sont pas colinéaires. Les points $A$, $B$ et $C$ ne sont donc pas alignés, et ils définissent un plan.
2. On calcule les produits scalaires de $\vec{n}$ avec les deux vecteurs précédents :

   $$\vec{n}\,\cdot\,\overrightarrow{AB}\,=4\times1+4\times1+2\times(-4)=0$$

   et

   $$\vec{n}\,\cdot\,\overrightarrow{AC}\,=4\times0+4\times1+2\times(-2)=0$$

   Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$ : c'est un vecteur normal à ce plan.
3. Le plan $(ABC)$ a donc une équation de la forme $4x+4y+2z+d=0$. Le point $A(1\,;\,0\,;\,3)$ appartient au plan, donc $4+0+6+d=0$, d'où $d=-10$. Une équation cartésienne du plan $(ABC)$ est $4x+4y+2z-10=0$ ou, en divisant par $2$ :

   $$2x+2y+z-5=0.$$
4. On remplace par les coordonnées de $H(0\,;\,2\,;\,1)$ :

   $$2\times0+2\times2+1-5=0$$

   L'équation est vérifiée : le point $H$ appartient au plan $(ABC)$.
5. On a $\overrightarrow{AB}\,(1\,;\,1\,;\,-4)$ et $\overrightarrow{AH}\,(-1\,;\,2\,;\,-2)$. On calcule leur produit scalaire :

   $$\overrightarrow{AB}\,\cdot\,\overrightarrow{AH}\,=-1+2+8=9$$

   puis les longueurs :

   $$AB=\sqrt{1^2+1^2+(-4)^2}=\sqrt{18}=3\sqrt{2}$$

   et

   $$AH=\sqrt{(-1)^2+2^2+(-2)^2}=\sqrt{9}=3$$

   Or $\overrightarrow{AB}\,\cdot\,\overrightarrow{AH}\,=AB\times AH\times\cos\widehat{BAH}$, donc :

   $$\cos\widehat{BAH}=\dfrac{9}{3\sqrt{2}\times3}=\dfrac{1}{\sqrt{2}}=\dfrac{\sqrt{2}}{2}$$

   L'angle $\widehat{BAH}$ mesure $45^\circ$.
6. La droite $(d)$ est orthogonale au plan $(ABC).$ Elle a donc pour vecteur directeur $\vec{n}$ ou encore $\dfrac{1}{2}\,\vec{n}$, de coordonnées $(2\,;\,2\,;\,1)$. Elle passe par $H(0\,;\,2\,;\,1)$. Une représentation paramétrique de $(d)$ est :

   $$\begin{cases}x=2t\\
   y=2+2t\\
   z=1+t\end{cases}\quad\text{où }t\in\mathbb{R}$$
7. Le point $S$ appartient à $(d)$ : il existe un réel $t$ tel que $S(2t\,;\,2+2t\,;\,1+t)$.

   La droite $(d)$ est orthogonale au plan $(ABC)$ et le coupe en $H$. Le point $H$ est donc le projeté orthogonal de $S$ sur ce plan, et la distance entre $S$ et le plan $(ABC)$ est la longueur $SH$. Le vecteur $\overrightarrow{HS}$ a pour coordonnées $(2t\,;\,2t\,;\,t)$, donc :

   $$SH=\sqrt{(2t)^2+(2t)^2+t^2}=\sqrt{9t^2}=3\,|t|$$

   La condition $SH=6$ équivaut à $|t|=2$, c'est-à-dire $t=2$ ou $t=-2$. Or $x_S=2t$ est positive, donc $t=2$. On obtient :

   $$S(4\,;\,6\,;\,3).$$
