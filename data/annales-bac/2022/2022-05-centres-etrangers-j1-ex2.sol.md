1. **Calcul d'un angle.**
   1. On soustrait les coordonnées :

      $\overrightarrow{AB}\,(0-2\,;\,2-0\,;\,1-3)$, soit $\overrightarrow{AB}\,(-2\,;\,2\,;\,-2).$

      $\overrightarrow{AC}\,(-1-2\,;\,-1-0\,;\,2-3)$, soit $\overrightarrow{AC}\,(-3\,;\,-1\,;\,-1).$

      Si ces vecteurs étaient colinéaires, il existerait un réel $k$ tel que $\overrightarrow{AC}\,=\,k\,\overrightarrow{AB}$. La première coordonnée donnerait $k=1{,}5$ et la deuxième $k=-0{,}5$ : c'est impossible.

      Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires, donc $A$, $B$ et $C$ ne sont pas alignés.
   2. Le repère est orthonormé, donc :

      $$AB=\sqrt{(-2)^2+2^2+(-2)^2}=\sqrt{12}=2\sqrt{3}$$

      et :

      $$AC=\sqrt{(-3)^2+(-1)^2+(-1)^2}=\sqrt{11}.$$
   3. Avec les coordonnées, le produit scalaire vaut :

      $$(-2)\times(-3)+2\times(-1)+(-2)\times(-1)=6$$

      Or $\overrightarrow{AB}\,\cdot\,\overrightarrow{AC}\,=\,AB\times AC\times\cos\widehat{BAC}$. Donc :

      $$\cos\widehat{BAC}=\dfrac{6}{2\sqrt{3}\times\sqrt{11}}=\dfrac{3}{\sqrt{33}}$$

      À la calculatrice, l'angle $\widehat{BAC}$ mesure environ $58{,}5°.$
2. **Calcul d'une aire.**
   1. Le plan $\mathcal{P}$ est perpendiculaire à $(AB)$, donc $\overrightarrow{AB}\,(-2\,;\,2\,;\,-2)$ est un vecteur normal à $\mathcal{P}$. Le vecteur $\vec{n}=-\dfrac{1}{2}\overrightarrow{AB}$, de coordonnées $(1\,;\,-1\,;\,1)$, l'est aussi. Le plan $\mathcal{P}$ a donc une équation de la forme :

      $$x-y+z+d=0$$

      Le point $C(-1\,;\,-1\,;\,2)$ appartient à $\mathcal{P}$, donc $-1+1+2+d=0$, d'où $d=-2.$

      Une équation de $\mathcal{P}$ est $x-y+z-2=0.$
   2. La droite $(AB)$ passe par $A(2\,;\,0\,;\,3)$ et a pour vecteur directeur $\vec{n}\,(1\,;\,-1\,;\,1)$, colinéaire à $\overrightarrow{AB}$. Une représentation paramétrique est :

      $$\begin{cases}x=2+t\\
      y=-t\\
      z=3+t\end{cases},\ t\in\mathbb{R}$$
   3. Le point $E$ appartient à $(AB)$ : ses coordonnées sont $(2+t\,;\,-t\,;\,3+t)$ pour un certain réel $t$. Il appartient aussi à $\mathcal{P}$, donc :

      $$(2+t)-(-t)+(3+t)-2=0$$

      Cette équation s'écrit $3t+3=0$, d'où $t=-1$. Le point $E$ a pour coordonnées $(1\,;\,1\,;\,2).$
   4. Le point $E$ est le projeté orthogonal de $C$ sur $(AB)$, donc $[CE]$ est la hauteur du triangle $ABC$ issue de $C.$

      On a $\overrightarrow{CE}\,(2\,;\,2\,;\,0)$, donc $CE=\sqrt{4+4+0}=2\sqrt{2}$. L'aire du triangle est :

      $$\dfrac{AB\times CE}{2}=\dfrac{2\sqrt{3}\times2\sqrt{2}}{2}=2\sqrt{6}.$$
3. **Calcul d'un volume.**
   1. On a $\overrightarrow{AF}\,(-1\,;\,-1\,;\,0)$. On cherche deux réels $a$ et $b$ tels que $\overrightarrow{AF}\,=\,a\,\overrightarrow{AB}\;+\;b\,\overrightarrow{AC}$, c'est-à-dire :

      $$\begin{cases}-2a-3b=-1\\
      2a-b=-1\\
      -2a-b=0\end{cases}$$

      La troisième ligne donne $b=-2a$. La deuxième devient $4a=-1$, donc $a=-\tfrac{1}{4}$ et $b=\tfrac{1}{2}$. La première est alors vérifiée : $-2\times\left(-\tfrac{1}{4}\right)-3\times\tfrac{1}{2}=-1.$

      On a donc :

      $$\overrightarrow{AF}\,=\,-\dfrac{1}{4}\overrightarrow{AB}\;+\;\dfrac{1}{2}\overrightarrow{AC}$$

      Les vecteurs $\overrightarrow{AB}$, $\overrightarrow{AC}$ et $\overrightarrow{AF}$ sont coplanaires, donc les points $A$, $B$, $C$ et $F$ le sont aussi.
   2. On a $\overrightarrow{FD}\,(2\,;\,-2\,;\,-4)$. Son produit scalaire avec $\overrightarrow{AB}$ est :

      $$2\times(-2)+(-2)\times2+(-4)\times(-2)=0$$

      et son produit scalaire avec $\overrightarrow{AC}$ est :

      $$2\times(-3)+(-2)\times(-1)+(-4)\times(-1)=0$$

      Le vecteur $\overrightarrow{FD}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. La droite $(FD)$ est donc orthogonale au plan $(ABC).$
   3. Le point $F$ appartient au plan $(ABC)$ et la droite $(FD)$ est orthogonale à ce plan. Donc $FD$ est la hauteur du tétraèdre $ABCD$ relative à la base $ABC$ :

      $$FD=\sqrt{2^2+(-2)^2+(-4)^2}=\sqrt{24}=2\sqrt{6}$$

      L'aire de la base est $2\sqrt{6}$, d'après la question 2. Le volume est donc :

      $$V=\dfrac{1}{3}\times2\sqrt{6}\times2\sqrt{6}=\dfrac{24}{3}=8.$$

      Le tétraèdre $ABCD$ a pour volume $8$ unités de volume.
