1.
   1. On calcule $\overrightarrow{AB}\,(2\,;\,-1\,;\,3)$ et $\overrightarrow{AC}\,(1\,;\,-2\,;\,0)$.

      Ces vecteurs ne sont pas colinéaires : la troisième coordonnée de $\overrightarrow{AC}$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AC}$ n'est pas nul. Les points $A$, $B$ et $C$ ne sont donc pas alignés : ils définissent un plan.
   2. On calcule $\overrightarrow{CD}\,(2\,;\,1\,;\,-1)$. Le repère est orthonormé, donc :

      $$\overrightarrow{CD}\,\cdot\overrightarrow{AB}\,=2\times2+1\times(-1)-1\times3=0$$

      et de même :

      $$\overrightarrow{CD}\,\cdot\overrightarrow{AC}\,=2\times1+1\times(-2)-1\times0=0$$

      Le vecteur $\overrightarrow{CD}$ est orthogonal à deux vecteurs non colinéaires du plan $\mathcal{P}$. La droite $(CD)$ est donc orthogonale au plan $\mathcal{P}$.

      Comme $C$ appartient à $\mathcal{P}$, le point $C$ est le **projeté orthogonal** du point $D$ sur le plan $\mathcal{P}$.
   3. Le vecteur $\overrightarrow{CD}\,(2\,;\,1\,;\,-1)$ est normal à $\mathcal{P}$. Le plan a donc une équation de la forme :

      $$2x+y-z+d=0$$

      Le point $A(1\,;\,0\,;\,-1)$ appartient à $\mathcal{P}$, donc $2\times1+0-(-1)+d=0$, d'où $d=-3$. Une équation cartésienne de $\mathcal{P}$ est bien $2x+y-z-3=0$.
2.
   1. Le repère est orthonormé, donc :

      $$CD=\sqrt{2^2+1^2+(-1)^2}=\sqrt{6}.$$
   2. Soit $M$ un point de $\mathcal{P}$ différent de $C$. La droite $(CD)$ est orthogonale à $\mathcal{P}$, donc elle est orthogonale à la droite $(CM)$. Le triangle $MCD$ est rectangle en $C$ et, d'après le théorème de Pythagore :

      $$MD^2=CD^2+CM^2=6+CM^2$$

      Comme $M$ est différent de $C$, $CM^2>0$, donc $MD^2>6$ et $MD>\sqrt{6}$.

      **Il n'existe aucun point** $M$ de $\mathcal{P}$, différent de $C$, tel que $MD=\sqrt{6}$.
3.
   1. Soit $t$ un réel. On remplace $x$, $y$ et $z$ par les coordonnées $(0\,;\,2+t\,;\,-1+t)$ du point de $\Delta$ de paramètre $t$ :

      $$\begin{array}{l}2\times0+(2+t)-(-1+t)-3\\
      =2+t+1-t-3\\
      =0\end{array}$$

      Tous les points de $\Delta$ vérifient l'équation de $\mathcal{P}$ : la droite $\Delta$ est incluse dans le plan $\mathcal{P}$.
   2. La droite $\Delta$ est dirigée par $\vec{u}\,(0\,;\,1\,;\,1)$. Le point $H$ est le point de $\Delta$ tel que $\overrightarrow{DH}$ et $\vec{u}$ sont orthogonaux.

      On note $t$ le paramètre de $H$ : $H(0\,;\,2+t\,;\,-1+t)$, donc $\overrightarrow{DH}\,(-4\,;\,3+t\,;\,1+t)$. Alors :

      $$\begin{array}{l}\overrightarrow{DH}\,\cdot\,\vec{u}\\
      =-4\times0+(3+t)+(1+t)\\
      =4+2t\end{array}$$

      Ce produit scalaire est nul lorsque $4+2t=0$, c'est-à-dire $t=-2$. Le point $H$ est donc bien le point de $\Delta$ associé à $t=-2$.
   3. La distance du point $D$ à la droite $\Delta$ est la longueur $DH$. Pour $t=-2$, $\overrightarrow{DH}$ a pour coordonnées $(-4\,;\,1\,;\,-1)$, donc :

      $$DH=\sqrt{(-4)^2+1^2+(-1)^2}=\sqrt{18}=3\sqrt{2}.$$
