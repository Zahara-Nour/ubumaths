1.
   1. On calcule deux vecteurs du plan $(CAD)$ : $\overrightarrow{CA}\,(5\,;\,5\,;\,-10)$ et $\overrightarrow{CD}\left(0\,;\,0\,;\,-\dfrac{25}{2}\right)$.

      Ils ne sont pas colinéaires : la première coordonnée de $\overrightarrow{CD}$ est nulle, pas celle de $\overrightarrow{CA}$, et $\overrightarrow{CD}$ n'est pas nul. De plus :

      $$\vec{n}_1\,\cdot\overrightarrow{CA}\,=1\times5+(-1)\times5+0=0$$

      et

      $$\vec{n}_1\,\cdot\overrightarrow{CD}\,=0+0+0\times\left(-\dfrac{25}{2}\right)=0$$

      Le vecteur $\vec{n}_1$ est orthogonal à deux vecteurs non colinéaires du plan $(CAD)$ : c'est un vecteur normal à ce plan.
   2. Comme $\vec{n}_1\,(1\,;\,-1\,;\,0)$ est normal au plan $(CAD)$, ce plan a une équation de la forme $x-y+d=0$, où $d$ est un réel.

      Le point $C(0\,;\,0\,;\,10)$ appartient au plan, donc $0-0+d=0$, d'où $d=0$.

      Une équation cartésienne du plan $(CAD)$ est bien $x-y=0$.
2.
   1. On cherche le paramètre $t$ du point de $\mathcal{D}$ qui appartient au plan $(CAD)$. Il vérifie $x-y=0$ :

      $$\begin{array}{rcl}\tfrac{5}{2}t-\left(5-\tfrac{5}{2}t\right)=0&\iff&5t-5=0\\
      &\iff&t=1\end{array}$$

      Pour $t=1$, on obtient $x=\dfrac{5}{2}$, $y=5-\dfrac{5}{2}=\dfrac{5}{2}$ et $z=0$. Donc $H\left(\dfrac{5}{2}\,;\,\dfrac{5}{2}\,;\,0\right)$.
   2. D'après la question précédente, $H$ appartient au plan $(CAD)$. De plus :

      $$\overrightarrow{BH}\left(\dfrac{5}{2}\,;\,-\dfrac{5}{2}\,;\,0\right)\quad\text{donc}\quad\overrightarrow{BH}\,=\dfrac{5}{2}\,\vec{n}_1$$

      Le vecteur $\overrightarrow{BH}$ est colinéaire à $\vec{n}_1$, donc la droite $(BH)$ est orthogonale au plan $(CAD)$.

      Le point $H$ est donc le projeté orthogonal de $B$ sur le plan $(CAD)$.
3.
   1. On a $\overrightarrow{HA}\left(\dfrac{5}{2}\,;\,\dfrac{5}{2}\,;\,0\right)$ et $\overrightarrow{HB}\left(-\dfrac{5}{2}\,;\,\dfrac{5}{2}\,;\,0\right)$. Donc :

      $$\overrightarrow{HA}\,\cdot\overrightarrow{HB}\,=-\dfrac{25}{4}+\dfrac{25}{4}+0=0$$

      Les vecteurs $\overrightarrow{HA}$ et $\overrightarrow{HB}$ sont orthogonaux : le triangle $ABH$ est rectangle en $H$.
   2. On calcule les longueurs des côtés de l'angle droit. Le repère est orthonormé :

      $$HA=\sqrt{\dfrac{25}{4}+\dfrac{25}{4}+0}=\sqrt{\dfrac{25}{2}}$$

      De même, $HB=\sqrt{\dfrac{25}{2}}$. L'aire du triangle $ABH$ est donc :

      $$\dfrac{HA\times HB}{2}=\dfrac{1}{2}\times\dfrac{25}{2}=\dfrac{25}{4}.$$
4.
   1. Les points $A$, $B$ et $H$ ont une cote nulle et ne sont pas alignés : le plan $(ABH)$ est le plan d'équation $z=0$. Le vecteur $\vec{k}\,(0\,;\,0\,;\,1)$ est normal à ce plan.

      Or $\overrightarrow{OC}\,(0\,;\,0\,;\,10)$, donc $\overrightarrow{OC}\,=10\,\vec{k}$ : la droite $(CO)$ est orthogonale au plan $(ABH)$. Elle passe par le sommet $C$.

      Donc $(CO)$ est la hauteur du tétraèdre $ABCH$ issue de $C$.
   2. Le point $O$ appartient au plan $z=0$ : c'est le pied de cette hauteur. On prend pour base le triangle $ABH$, d'aire $\dfrac{25}{4}$. La hauteur relative à cette base est $CO=10.$ Donc :

      $$V=\dfrac{1}{3}\times\dfrac{25}{4}\times10=\dfrac{125}{6}$$

      Le volume du tétraèdre $ABCH$ est $\dfrac{125}{6}$ unités de volume.
5. On calcule le même volume en prenant pour base le triangle $ABC$. La hauteur relative à cette base est alors la distance $d$ du point $H$ au plan $(ABC)$.

   **Aire de $ABC$.** Ce triangle est rectangle en $B.$ On a $\overrightarrow{BA}\,(5\,;\,0\,;\,0)$ et $\overrightarrow{BC}\,(0\,;\,-5\,;\,10)$, donc $BA=5$ et :

   $$BC=\sqrt{0+25+100}=\sqrt{125}=5\sqrt{5}$$

   L'aire du triangle $ABC$ est donc $\dfrac{5\times5\sqrt{5}}{2}=\dfrac{25\sqrt{5}}{2}$.

   **Distance.** Le volume vaut $\dfrac{125}{6}$, donc :

   $$\dfrac{1}{3}\times\dfrac{25\sqrt{5}}{2}\times d=\dfrac{125}{6}$$

   c'est-à-dire $25\sqrt{5}\times d=125$. On en déduit :

   $$d=\dfrac{125}{25\sqrt{5}}=\dfrac{5}{\sqrt{5}}=\sqrt{5}$$

   La distance du point $H$ au plan $(ABC)$ est $\sqrt{5}$.
