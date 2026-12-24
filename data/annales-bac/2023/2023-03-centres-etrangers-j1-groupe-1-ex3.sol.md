1. D'après la définition du repère, $\overrightarrow{AB}\,=4\vec{i}$, $\overrightarrow{AD}\,=4\vec{j}$ et $\overrightarrow{AE}\,=8\vec{k}$. De plus, $\overrightarrow{BF}\,=\dfrac{1}{2}\overrightarrow{AE}\,=4\vec{k}$. Donc $E(0\,;\,0\,;\,8)$ et $F(4\,;\,0\,;\,4)$.

   $I$ est le milieu de $[EF]$ : ses coordonnées sont $\left(\dfrac{0+4}{2}\,;\,\dfrac{0+0}{2}\,;\,\dfrac{8+4}{2}\right)$, donc $I(2\,;\,0\,;\,6)$.

   $J$ est le milieu de $[AE]$, donc $J(0\,;\,0\,;\,4)$.
2.
   1. Comme $ABFEDCGH$ est un prisme droit, $\overrightarrow{FG}\,=\,\overrightarrow{AD}\,=4\vec{j}$, donc $G(4\,;\,4\,;\,4)$. On en déduit $\overrightarrow{IG}\,(2\,;\,4\,;\,-2)$ et $\overrightarrow{IJ}\,(-2\,;\,0\,;\,-2)$.

      Ces deux vecteurs ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{IJ}$ est nulle, pas celle de $\overrightarrow{IG}$, et $\overrightarrow{IJ}$ n'est pas nul. Ils dirigent donc le plan $(IGJ)$. De plus :

      $$\begin{array}{rcl}\vec{n}\,\cdot\overrightarrow{IG}&=&-2+4-2=0\\
      \vec{n}\,\cdot\overrightarrow{IJ}&=&2+0-2=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(IGJ)$ : il est normal à ce plan.
   2. Le plan $(IGJ)$ a pour vecteur normal $\vec{n}$, donc il a une équation de la forme $-x+y+z+d=0$.

      Le point $J(0\,;\,0\,;\,4)$ appartient au plan, donc $4+d=0$, d'où $d=-4$. Une équation cartésienne du plan $(IGJ)$ est :

      $$-x+y+z-4=0.$$
3. La droite $d$ est perpendiculaire au plan $(IGJ)$, donc $\vec{n}$ est un vecteur directeur de $d$.

   De plus, $\overrightarrow{EH}\,=\,\overrightarrow{AD}\,=4\vec{j}$, donc $H(0\,;\,4\,;\,8)$. Une représentation paramétrique de $d$ est :

   $$\begin{cases}x=-t\\
   y=4+t\\
   z=8+t\end{cases}\quad\text{où }t\in\mathbb{R}$$
4. Le point $L$ est l'intersection de la droite $d$ et du plan $(IGJ)$. On cherche le paramètre $t$ du point de $d$ qui appartient au plan :

   $$\begin{array}{rcl}-(-t)+(4+t)+(8+t)-4&=&0\\
   3t+8&=&0\\
   t&=&-\dfrac{8}{3}\end{array}$$

   On remplace $t$ par cette valeur :

   $$x=\dfrac{8}{3},\quad y=4-\dfrac{8}{3}=\dfrac{4}{3},\quad z=8-\dfrac{8}{3}=\dfrac{16}{3}$$

   Donc $L\left(\dfrac{8}{3}\,;\,\dfrac{4}{3}\,;\,\dfrac{16}{3}\right)$.
5. La distance du point $H$ au plan $(IGJ)$ est la longueur $HL$, puisque $L$ est le projeté orthogonal de $H$ sur ce plan.

   La question précédente donne $\overrightarrow{HL}\,=-\dfrac{8}{3}\vec{n}$, avec $\lVert\vec{n}\rVert=\sqrt{(-1)^2+1^2+1^2}=\sqrt{3}$. Donc :

   $$HL=\dfrac{8}{3}\lVert\vec{n}\rVert=\dfrac{8\sqrt{3}}{3}.$$
6. On calcule le produit scalaire des vecteurs $\overrightarrow{IG}\,(2\,;\,4\,;\,-2)$ et $\overrightarrow{IJ}\,(-2\,;\,0\,;\,-2)$ :

   $$\overrightarrow{IG}\,\cdot\overrightarrow{IJ}\,=2\times(-2)+4\times0-2\times(-2)=0$$

   Les vecteurs $\overrightarrow{IG}$ et $\overrightarrow{IJ}$ sont orthogonaux : le triangle $IGJ$ est rectangle en $I$.
7. On prend pour base le triangle $IGJ$. La hauteur correspondante est $HL$.

   **Aire de la base.** On calcule les deux côtés de l'angle droit :

   $$IG=\sqrt{2^2+4^2+(-2)^2}=\sqrt{24}=2\sqrt{6}$$

   et

   $$IJ=\sqrt{(-2)^2+0^2+(-2)^2}=\sqrt{8}=2\sqrt{2}.$$

   L'aire du triangle rectangle $IGJ$ est donc :

   $$\dfrac{IG\times IJ}{2}=\dfrac{2\sqrt{6}\times2\sqrt{2}}{2}=2\sqrt{12}=4\sqrt{3}.$$

   **Volume.** On applique la formule rappelée dans l'énoncé :

   $$V=\dfrac{1}{3}\times4\sqrt{3}\times\dfrac{8\sqrt{3}}{3}=\dfrac{32\times3}{9}=\dfrac{32}{3}.$$

   Le volume du tétraèdre $IGJH$ est $\dfrac{32}{3}$ unités de volume.
