1. On calcule les coordonnées de deux vecteurs : $\overrightarrow{AB}\,(1\,;\,3\,;\,-2)$ et $\overrightarrow{AC}\,(3\,;\,-1\,;\,0)$.

   La troisième coordonnée de $\overrightarrow{AC}$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AC}$ n'est pas le vecteur nul. Ces vecteurs ne sont donc pas colinéaires : les points $A$, $B$ et $C$ ne sont pas alignés.
2.
   1. Le repère est orthonormé, on calcule donc les produits scalaires avec les coordonnées :

      $$\vec{n}\,\cdot\overrightarrow{AB}\,=1\times1+3\times3+5\times(-2)=0$$

      et

      $$\vec{n}\,\cdot\overrightarrow{AC}\,=1\times3+3\times(-1)+5\times0=0$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. Il est donc orthogonal à ce plan.
   2. Le vecteur $\vec{n}\,(1\,;\,3\,;\,5)$ est normal au plan $(ABC)$. Ce plan a donc une équation de la forme :

      $$x+3y+5z+d=0$$

      Le point $A(-2\,;\,0\,;\,2)$ appartient au plan, donc $-2+3\times0+5\times2+d=0$, d'où $d=-8$. Une équation cartésienne du plan $(ABC)$ est bien $x+3y+5z-8=0$.
   3. On remplace $x$, $y$ et $z$ par les coordonnées de $D(0\,;\,0\,;\,3)$ :

      $$0+3\times0+5\times3-8=7$$

      Ce nombre n'est pas nul, donc $D$ n'appartient pas au plan $(ABC)$. Les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires.
3.
   1. La hauteur du tétraèdre $ABCD$ issue de $D$ est la droite passant par $D$ et orthogonale au plan $(ABC)$.

      D'après sa représentation paramétrique, la droite $\mathcal{D}_1$ a pour vecteur directeur $(1\,;\,3\,;\,5)$, c'est-à-dire $\vec{n}$. Elle est donc orthogonale au plan $(ABC)$.

      De plus, pour $t=0$, on obtient le point $(0\,;\,0\,;\,3)$, c'est-à-dire $D$ : la droite $\mathcal{D}_1$ passe par $D$.

      La droite $\mathcal{D}_1$ est donc la hauteur du tétraèdre issue de $D$.
   2. Un point est commun aux deux droites si et seulement s'il existe des réels $t$ et $s$ tels que :

      $$\begin{cases}t=1+3s\\
      3t=-1-5s\\
      3+5t=2-6s\end{cases}$$

      On remplace $t$ par $1+3s$ dans la deuxième équation :

      $$\begin{array}{rcl}3(1+3s)=-1-5s&\iff&14s=-4\\
      &\iff&s=-\dfrac{2}{7}\end{array}$$

      Alors $t=1+3\times\left(-\dfrac{2}{7}\right)=\dfrac{1}{7}$.

      On vérifie la troisième équation : $3+5\times\dfrac{1}{7}=\dfrac{26}{7}$ et $2-6\times\left(-\dfrac{2}{7}\right)=\dfrac{26}{7}$. Ces deux nombres sont égaux.

      Le système a une unique solution : les droites $\mathcal{D}_1$ et $\mathcal{D}_2$ ont un unique point commun, elles sont **sécantes**. En remplaçant $t$ par $\dfrac{1}{7}$ dans la représentation de $\mathcal{D}_1$, on obtient les coordonnées du point d'intersection :

      $$\left(\dfrac{1}{7}\,;\,\dfrac{3}{7}\,;\,\dfrac{26}{7}\right).$$
4.
   1. Le point $H$ est l'intersection du plan $(ABC)$ et de la droite passant par $D$ orthogonale à ce plan, c'est-à-dire $\mathcal{D}_1$. Il a donc pour coordonnées $(t\,;\,3t\,;\,3+5t)$, où $t$ vérifie :

      $$\begin{array}{cl}&t+3\times3t+5(3+5t)-8=0\\
      \iff&35t+7=0\\
      \iff&t=-\dfrac{1}{5}\end{array}$$

      Donc $H\left(-\dfrac{1}{5}\,;\,-\dfrac{3}{5}\,;\,2\right)$.
   2. La distance du point $D$ au plan $(ABC)$ est la distance $DH$. Or $\overrightarrow{DH}\,=-\dfrac{1}{5}\vec{n}$, et $\lVert\vec{n}\rVert=\sqrt{1^2+3^2+5^2}=\sqrt{35}$. Donc :

      $$DH=\dfrac{1}{5}\lVert\vec{n}\rVert=\dfrac{\sqrt{35}}{5}\approx1{,}18.$$
