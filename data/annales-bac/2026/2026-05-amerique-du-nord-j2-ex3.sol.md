1. Pour $t=0$, la représentation paramétrique de $\Delta$ donne $x=1$, $y=1$ et $z=1$ : la droite $\Delta$ passe par $C$.

   Si $A(4\,;\,2\,;\,2)$ était sur $\Delta$, la deuxième équation donnerait $1+t=2$, donc $t=1$. Mais pour $t=1$, $x=1+2\times1=3$, et non $4$. La droite $\Delta$ ne passe donc pas par $A$.
2.
   1. La droite $\Delta$ a pour vecteur directeur $\vec{u}\,(2\,;\,1\,;\,2)$. Elle est perpendiculaire au plan $\mathcal{P}$, donc $\vec{u}$ est un vecteur normal à $\mathcal{P}$. Ce plan a une équation de la forme :

      $$2x+y+2z+d=0$$

      Le point $A(4\,;\,2\,;\,2)$ appartient à $\mathcal{P}$, donc $8+2+4+d=0$, d'où $d=-14$. Une équation de $\mathcal{P}$ est bien $2x+y+2z-14=0$.
   2. On remplace par les coordonnées de chaque point.

      Pour $B(5\,;\,-2\,;\,3)$ : $2\times5+(-2)+2\times3-14=0$. Donc $\mathcal{P}$ passe par $B$.

      Pour $C(1\,;\,1\,;\,1)$ : $2\times1+1+2\times1-14=-9$. Ce nombre n'est pas nul, donc $\mathcal{P}$ ne passe pas par $C$.
3.
   1. On vérifie deux propriétés.

      **Appartenance au plan.** Pour $D(3\,;\,2\,;\,3)$, on calcule $2\times3+2+2\times3-14=0$. Donc $D$ appartient à $\mathcal{P}$.

      **Orthogonalité.** Le vecteur $\overrightarrow{CD}$ a pour coordonnées $(2\,;\,1\,;\,2)$ : il est égal à $\vec{u}$, qui est normal à $\mathcal{P}$. La droite $(CD)$ est donc orthogonale à $\mathcal{P}$.

      Le point $D$ est donc le projeté orthogonal de $C$ sur le plan $\mathcal{P}$.
   2. Les points $A$, $B$ et $D$ appartiennent au plan $\mathcal{P}$. On vérifie qu'ils ne sont pas alignés : $\overrightarrow{AB}\,(1\,;\,-4\,;\,1)$ et $\overrightarrow{AD}\,(-1\,;\,0\,;\,1)$ ne sont pas colinéaires, car la deuxième coordonnée de $\overrightarrow{AD}$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AD}$ n'est pas nul.

      Le plan $(ABD)$ est donc le plan $\mathcal{P}$. Or $C$ n'appartient pas à $\mathcal{P}$. Les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires.
   3. Le repère est orthonormé, donc :

      $$\begin{array}{l}\overrightarrow{AB}\,\cdot\,\overrightarrow{AD}\\
      =1\times(-1)+(-4)\times0+1\times1\\
      =0.\end{array}$$
   4. On choisit la base $ABD$. D'après la question précédente, le triangle $ABD$ est rectangle en $A$. On calcule :

      $$AB=\sqrt{1^2+(-4)^2+1^2}=\sqrt{18}=3\sqrt{2}$$

      et $AD=\sqrt{(-1)^2+0^2+1^2}=\sqrt{2}$. L'aire de la base est donc :

      $$\dfrac{AB\times AD}{2}=\dfrac{3\sqrt{2}\times\sqrt{2}}{2}=3$$

      La droite $(CD)$ est orthogonale au plan $(ABD)$, donc la hauteur est $CD=\sqrt{2^2+1^2+2^2}=3$. Ainsi :

      $$V=\dfrac{1}{3}\times3\times3=3.$$

      Le volume du tétraèdre $ABCD$ est de 3 unités de volume.
4.
   1. On note $H'$ le point de coordonnées $\left(\dfrac{73}{29}\,;\,-\dfrac{4}{29}\,;\,\dfrac{51}{29}\right).$ On montre que $H'$ est sur la droite $(BC)$ et que $(AH')$ est orthogonale à $(BC)$.

      **Alignement.** On a $\overrightarrow{BC}\,(-4\,;\,3\,;\,-2)$. On calcule $\overrightarrow{BH'}$ avec $B(5\,;\,-2\,;\,3)$ :

      $$\overrightarrow{BH'}\,\left(-\dfrac{72}{29}\,;\,\dfrac{54}{29}\,;\,-\dfrac{36}{29}\right)$$

      Donc $\overrightarrow{BH'}\,=\,\dfrac{18}{29}\overrightarrow{BC}$ : les points $B$, $C$ et $H'$ sont alignés.

      **Orthogonalité.** Avec $A(4\,;\,2\,;\,2)$ :

      $$\overrightarrow{AH'}\,\left(-\dfrac{43}{29}\,;\,-\dfrac{62}{29}\,;\,-\dfrac{7}{29}\right)$$

      On calcule le produit scalaire avec $\overrightarrow{BC}$ :

      $$\begin{array}{rcl}\overrightarrow{AH'}\,\cdot\,\overrightarrow{BC}&=&\dfrac{172-186+14}{29}\\
      &=&0\end{array}$$

      La droite $(AH')$ est orthogonale à $(BC)$. Le point $H'$ est donc le projeté orthogonal de $A$ sur $(BC)$ : c'est le point $H$.
   2. La droite $(AH)$ est perpendiculaire à $(BC)$, donc $AH$ est la hauteur du triangle $ABC$ relative à la base $[BC]$. On calcule les deux longueurs.

      $$BC=\sqrt{(-4)^2+3^2+(-2)^2}=\sqrt{29}$$

      et

      $$\begin{array}{rcl}AH&=&\dfrac{\sqrt{43^2+62^2+7^2}}{29}\\
      \;\\
      &=&\dfrac{\sqrt{5742}}{29}\end{array}$$

      Or $5742=29\times198$, donc :

      $$BC\times AH=\dfrac{\sqrt{29}\times\sqrt{29}\times\sqrt{198}}{29}=\sqrt{198}$$

      Enfin, $\sqrt{198}=\sqrt{9\times22}=3\sqrt{22}$. L'aire du triangle $ABC$ est bien :

      $$\dfrac{BC\times AH}{2}=\dfrac{3\sqrt{22}}{2}.$$
   3. On prend maintenant $ABC$ pour base du tétraèdre $ABCD$. La hauteur correspondante est la distance $d$ du point $D$ au plan $(ABC)$. Le volume, égal à $3$, s'écrit donc aussi :

      $$3=\dfrac{1}{3}\times\dfrac{3\sqrt{22}}{2}\times d=\dfrac{\sqrt{22}}{2}\,d$$

      On en déduit :

      $$d=\dfrac{6}{\sqrt{22}}=\dfrac{6\sqrt{22}}{22}=\dfrac{3\sqrt{22}}{11}.$$

      La distance du point $D$ au plan $(ABC)$ est $\dfrac{3\sqrt{22}}{11}$, soit environ $1{,}28$.
