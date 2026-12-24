**Partie 1. Première méthode**

1. Dans le repère $(A\,;\overrightarrow{AB},\overrightarrow{AD},\overrightarrow{AE})$, on a $A(0\,;\,0\,;\,0)$, $B(1\,;\,0\,;\,0)$ et $G(1\,;\,1\,;\,1)$.
2. Les coordonnées des vecteurs utiles sont $\overrightarrow{BK}\left(-1\,;\,\tfrac{1}{2}\,;\,\tfrac{1}{2}\right)$, $\overrightarrow{AI}\left(\tfrac{1}{2}\,;\,0\,;\,1\right)$ et $\overrightarrow{AG}\,(1\,;\,1\,;\,1)$.

   Les vecteurs $\overrightarrow{AI}$ et $\overrightarrow{AG}$ ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{AI}$ est nulle, pas celle de $\overrightarrow{AG}$, et $\overrightarrow{AI}$ n'est pas nul. Ils dirigent donc le plan $(AIG)$.

   Le repère est orthonormé, donc :

   $$\overrightarrow{BK}\,\cdot\,\overrightarrow{AI}\,=\,-1\times\dfrac{1}{2}+\dfrac{1}{2}\times0+\dfrac{1}{2}\times1=0$$

   et :

   $$\overrightarrow{BK}\,\cdot\,\overrightarrow{AG}\,=\,-1\times1+\dfrac{1}{2}\times1+\dfrac{1}{2}\times1=0$$

   Le vecteur $\overrightarrow{BK}$ est orthogonal à deux vecteurs non colinéaires du plan $(AIG)$. La droite $(BK)$ est donc orthogonale au plan $(AIG)$.
3. D'après la question précédente, $\overrightarrow{BK}$ est normal au plan $(AIG)$. Le vecteur $\vec{n}\,=-2\,\overrightarrow{BK}$, de coordonnées $(2\,;\,-1\,;\,-1)$, l'est aussi. Le plan a donc une équation de la forme $2x-y-z+d=0$.

   Le point $A(0\,;\,0\,;\,0)$ appartient au plan, donc $d=0$. Une équation cartésienne du plan $(AIG)$ est bien $2x-y-z=0$.
4. La droite $(BK)$ passe par $B(1\,;\,0\,;\,0)$ et a pour vecteur directeur $\vec{n}\,(2\,;\,-1\,;\,-1)$. Une représentation paramétrique est :

   $$\begin{cases}x=1+2t\\
   y=-t\\
   z=-t\end{cases},\ t\in\mathbb{R}$$
5. La droite $(BK)$ passe par $B$ et est orthogonale au plan $(AIG)$. Le point $L$ est donc l'intersection de cette droite et de ce plan. On cherche le réel $t$ tel que :

   $$2(1+2t)-(-t)-(-t)=0$$

   On réduit : $2+6t=0$, donc $t=-\dfrac{1}{3}$. On remplace dans la représentation paramétrique :

   $$x=1-\dfrac{2}{3}=\dfrac{1}{3},\quad y=\dfrac{1}{3},\quad z=\dfrac{1}{3}$$

   Le point $L$ a bien pour coordonnées $\left(\dfrac{1}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{1}{3}\right)$.
6. La distance du point $B$ au plan $(AIG)$ est la longueur $BL$, car $L$ est le projeté orthogonal de $B$ sur ce plan. Les coordonnées de $\overrightarrow{BL}$ sont $\left(-\tfrac{2}{3}\,;\,\tfrac{1}{3}\,;\,\tfrac{1}{3}\right)$. On obtient :

   $$BL=\sqrt{\dfrac{4}{9}+\dfrac{1}{9}+\dfrac{1}{9}}=\sqrt{\dfrac{6}{9}}=\dfrac{\sqrt{6}}{3}.$$

**Partie 2. Deuxième méthode**

1.
   1. Les points $A$, $I$ et $B$ appartiennent au plan de la face $ABFE$. Dans le cube, l'arête $[GF]$ est orthogonale à cette face, et $F$ appartient à ce plan. Donc $F$ est le projeté orthogonal de $G$ sur le plan $(AIB)$ : $[GF]$ est la hauteur du tétraèdre $ABIG$ relative à la base $AIB$.
   2. On calcule l'aire du triangle $AIB$ en prenant $[AB]$ pour base. Le point $I$ est sur $[EF]$, parallèle à $[AB]$, donc la hauteur issue de $I$ est égale à $AE=1$. L'aire de $AIB$ vaut donc $\dfrac{1\times1}{2}=\dfrac{1}{2}$.

      Comme $GF=1$, le volume du tétraèdre est, en unité de volume :

      $$V=\dfrac{1}{3}\times\dfrac{1}{2}\times1=\dfrac{1}{6}.$$
2. Le triangle $AIG$ est isocèle en $I$ et $O$ est le milieu de $[AG]$. La médiane $[IO]$ est donc aussi la hauteur issue de $I$ : le triangle $AOI$ est rectangle en $O$.

   On a $AO=\dfrac{AG}{2}=\dfrac{\sqrt{3}}{2}$. D'après le théorème de Pythagore :

   $$IO^2=AI^2-AO^2=\dfrac{5}{4}-\dfrac{3}{4}=\dfrac{1}{2}$$

   Donc $IO=\dfrac{1}{\sqrt{2}}=\dfrac{\sqrt{2}}{2}$. L'aire du triangle $AIG$ est :

   $$\dfrac{AG\times IO}{2}=\dfrac{1}{2}\times\sqrt{3}\times\dfrac{\sqrt{2}}{2}=\dfrac{\sqrt{6}}{4}$$

   Cette aire est bien égale à $\dfrac{\sqrt{6}}{4}$ unité d'aire.
3. On note $h$ la distance du point $B$ au plan $(AIG)$. C'est la hauteur du tétraèdre $ABIG$ relative à la base $AIG$. Son volume s'écrit donc aussi :

   $$V=\dfrac{1}{3}\times\dfrac{\sqrt{6}}{4}\times h=\dfrac{\sqrt{6}}{12}\,h$$

   Or $V=\dfrac{1}{6}$, donc :

   $$h=\dfrac{1}{6}\times\dfrac{12}{\sqrt{6}}=\dfrac{2}{\sqrt{6}}=\dfrac{2\sqrt{6}}{6}=\dfrac{\sqrt{6}}{3}$$

   La distance du point $B$ au plan $(AIG)$ est $\dfrac{\sqrt{6}}{3}$ : on retrouve le résultat de la partie 1.
