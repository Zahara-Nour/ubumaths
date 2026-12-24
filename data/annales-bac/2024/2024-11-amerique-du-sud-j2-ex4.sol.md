**Partie 1 : Distance du point $O$ au plan $(ABC)$**

1. On calcule $\overrightarrow{AB}\,(-3\,;\,2\,;\,0)$ et $\overrightarrow{AC}\,(-3\,;\,0\,;\,2).$ Ces vecteurs ne sont pas colinéaires : la troisième coordonnée de $\overrightarrow{AB}$ est nulle, pas celle de $\overrightarrow{AC}$, et $\overrightarrow{AB}$ n'est pas nul. Ils dirigent donc le plan $(ABC).$

   Le repère est orthonormé, donc :

   $$\vec{n}\,\cdot\overrightarrow{AB}\,=2\times(-3)+3\times2+3\times0=0$$

   et

   $$\vec{n}\,\cdot\overrightarrow{AC}\,=2\times(-3)+3\times0+3\times2=0$$

   Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$ : il est normal à ce plan.
2. Le vecteur $\vec{n}\,(2\,;\,3\,;\,3)$ est normal au plan $(ABC)$, qui a donc une équation de la forme :

   $$2x+3y+3z+d=0$$

   Le point $A(3\,;\,0\,;\,0)$ appartient au plan, donc $2\times3+d=0$, d'où $d=-6.$ Une équation cartésienne du plan $(ABC)$ est bien $2x+3y+3z-6=0.$
3. La droite $d$ passe par $O(0\,;\,0\,;\,0)$ et a pour vecteur directeur $\vec{n}\,(2\,;\,3\,;\,3)$ :

   $$\begin{cases}x=2t\\
   y=3t\\
   z=3t\end{cases},\ t\in\mathbb{R}.$$
4. Le point $H$ est sur $d$, donc $H(2t\,;\,3t\,;\,3t)$ pour un certain réel $t.$ Il est aussi dans le plan $(ABC)$ :

   $$2\times2t+3\times3t+3\times3t-6=0$$

   c'est-à-dire $22t=6$, d'où $t=\dfrac{3}{11}.$

   Donc $H$ a pour coordonnées $\left(\dfrac{6}{11}\,;\,\dfrac{9}{11}\,;\,\dfrac{9}{11}\right).$
5. La droite $d$ passe par $O$ et est dirigée par un vecteur normal au plan $(ABC)$ : elle est orthogonale à ce plan. Le point $H$ est donc le projeté orthogonal de $O$ sur $(ABC)$, et la distance du point $O$ au plan $(ABC)$ est $OH.$

   Or $\overrightarrow{OH}\,=\dfrac{3}{11}\vec{n}$ et $\lVert\vec{n}\rVert=\sqrt{2^2+3^2+3^2}=\sqrt{22}.$ Donc :

   $$OH=\dfrac{3}{11}\lVert\vec{n}\rVert=\dfrac{3\sqrt{22}}{11}.$$

**Partie 2 : Démonstration de la propriété**

1. On prend pour base le triangle $OAB.$ Le repère est orthonormé, $A$ est sur l'axe des abscisses et $B$ sur l'axe des ordonnées, donc ce triangle est rectangle en $O$, avec $OA=3$ et $OB=2.$ Son aire est :

   $$\dfrac{OA\times OB}{2}=\dfrac{3\times2}{2}=3$$

   Le point $C$ est sur l'axe des cotes, donc la droite $(OC)$ est orthogonale au plan $(OAB).$ La hauteur relative à cette base est $OC=2.$ Le volume du tétraèdre est donc :

   $$V=\dfrac{1}{3}\times3\times2=2.$$
2. On prend maintenant pour base le triangle $ABC$, dont on note $\mathcal{A}$ l'aire. La hauteur relative à cette base est la distance du point $O$ au plan $(ABC)$, c'est-à-dire $OH.$ Donc :

   $$\dfrac{1}{3}\times\mathcal{A}\times\dfrac{3\sqrt{22}}{11}=2$$

   Cette égalité s'écrit $\mathcal{A}\times\dfrac{\sqrt{22}}{11}=2$, d'où :

   $$\mathcal{A}=\dfrac{22}{\sqrt{22}}=\sqrt{22}.$$
3. Les trois autres faces sont les triangles $OAB$, $OAC$ et $OBC.$ Comme le repère est orthonormé, ils sont tous les trois rectangles en $O.$

   L'aire de $OAB$ est $3$, d'après la question 1.

   L'aire de $OAC$ est $\dfrac{OA\times OC}{2}=\dfrac{3\times2}{2}=3.$

   L'aire de $OBC$ est $\dfrac{OB\times OC}{2}=\dfrac{2\times2}{2}=2.$

   La somme des carrés de ces aires est :

   $$3^2+3^2+2^2=9+9+4=22$$

   Le carré de l'aire du triangle $ABC$ est $\left(\sqrt{22}\right)^2=22.$ Les deux nombres sont égaux : la propriété est démontrée pour le tétraèdre $OABC.$
