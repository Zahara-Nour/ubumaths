1.
   1. Les coordonnées du milieu $I$ de $[AB]$ sont les moyennes de celles de $A$ et de $B$ :

      $$x_I=\dfrac{-3+2}{2}=-\dfrac{1}{2}$$

      De même, $y_I=\tfrac{0+2}{2}=1$ et $z_I=\tfrac{-1+0}{2}=-\tfrac{1}{2}$.

      Donc $I\left(-\dfrac{1}{2}\,;\,1\,;\,-\dfrac{1}{2}\right)$.
   2. Le plan $\mathcal{P}$ est orthogonal à $(AB)$, donc le vecteur $\overrightarrow{AB}\,(5\,;\,2\,;\,1)$ est normal à $\mathcal{P}$. Une équation du plan est donc de la forme :

      $$5x+2y+z+d=0$$

      Le point $I$ appartient à $\mathcal{P}$ :

      $$5\times\left(-\dfrac{1}{2}\right)+2\times1-\dfrac{1}{2}+d=0$$

      On obtient $-1+d=0$, d'où $d=1$. Le plan $\mathcal{P}$ admet bien pour équation $5x+2y+z+1=0$.
   3. On remplace $x$, $y$ et $z$ par les coordonnées de chaque point dans $5x+2y+z+1$.

      Pour $C$ : $5\times(-1)+2\times\dfrac{1}{2}+3+1=0$. Donc $C$ appartient à $\mathcal{P}$.

      Pour $D$ : $5\times(-6)+2\times0-1+1=-30$. Ce nombre n'est pas nul, donc $D$ n'appartient pas à $\mathcal{P}$.
2.
   1. La droite $\Delta$ est orthogonale à $\mathcal{P}$, donc elle est dirigée par le vecteur normal $\overrightarrow{AB}\,(5\,;\,2\,;\,1)$. Elle passe par $D(-6\,;\,0\,;\,-1)$. Une représentation paramétrique de $\Delta$ est donc :

      $$\begin{cases}x=-6+5k\\
      y=2k\\
      z=-1+k\end{cases}\quad(k\in\mathbb{R}).$$
   2. Le point $H$ est le point d'intersection de $\Delta$ et de $\mathcal{P}$. On cherche donc le réel $k$ tel que :

      $$5(-6+5k)+2\times2k+(-1+k)+1=0$$

      Cette équation s'écrit $30k-30=0$, d'où $k=1$. En remplaçant $k$ par $1$ dans la représentation paramétrique de $\Delta$, on obtient $H(-1\,;\,2\,;\,0)$.
   3. Comme $H$ est le projeté orthogonal de $D$ sur $\mathcal{P}$, la distance de $D$ à $\mathcal{P}$ est $DH$. Or $\overrightarrow{DH}$ a pour coordonnées $(5\,;\,2\,;\,1)$, donc :

      $$DH=\sqrt{5^2+2^2+1^2}=\sqrt{30}.$$
3. **Les droites sont orthogonales.** On lit un vecteur directeur sur chaque représentation paramétrique : $\vec{u}\,(1\,;\,1\,;\,-7)$ pour $(CI)$ et $\vec{v}\,(5\,;\,-12\,;\,-1)$ pour $(d)$. On calcule leur produit scalaire :

   $$\vec{u}\,\cdot\,\vec{v}\,=\,5-12+7\,=\,0$$

   Les vecteurs sont orthogonaux, donc les droites $(CI)$ et $(d)$ le sont aussi.

   **Les droites sont sécantes.** On cherche des réels $t$ et $s$ qui donnent le même point :

   $$\begin{cases}-1+t=-1+5s\\
   \tfrac{1}{2}+t=2-12s\\
   3-7t=-s\end{cases}$$

   La première équation donne $t=5s$. La deuxième devient $\tfrac{1}{2}+5s=2-12s$, c'est-à-dire $17s=\tfrac{3}{2}$. Donc :

   $$s=\dfrac{3}{34}\quad\text{et}\quad t=5s=\dfrac{15}{34}$$

   On vérifie la troisième équation avec ces valeurs :

   $$3-7t=\dfrac{102-105}{34}=-\dfrac{3}{34}=-s$$

   Le système a donc une solution : les deux droites ont un point commun. Il a pour coordonnées $\left(-\dfrac{19}{34}\,;\,\dfrac{16}{17}\,;\,-\dfrac{3}{34}\right)$.

   Les droites $(d)$ et $(CI)$ sont sécantes et orthogonales : elles se coupent bien orthogonalement.
