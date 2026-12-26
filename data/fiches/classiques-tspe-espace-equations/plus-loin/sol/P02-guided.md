Tout repose sur le projeté orthogonal du centre : la distance du centre au plan, comparée au rayon, dit si le plan coupe la sphère, la touche ou l'évite.

1.
   a. On remplace dans l'équation de la sphère, puis on développe :

      $$\begin{align*} (x-1)^2+(y-2)^2+(z-2)^2 &= 9 \\ x^2-2x+1+y^2-4y+4+z^2-4z+4 &= 9 \\ x^2+y^2+z^2-2x-4y-4z &= 0 \end{align*}$$

      Ces égalités sont équivalentes : **la dernière est une équation de $S$**.

   b. Pour $O(0\,;0\,;0)$, le premier membre est nul. Pour $A(3\,;3\,;4)$ :

      $$9+9+16-6-12-16=0$$

      **Les points $O$ et $A$ sont sur $S$.**

2.
   a. La droite $(\Omega H)$ est orthogonale au plan $P$, et $\overrightarrow{HM}$ est un vecteur de ce plan : $\overrightarrow{\Omega H}\cdot\overrightarrow{HM}=0$. Donc :

      $$\begin{align*} \Omega M^2 &= \left(\overrightarrow{\Omega H}+\overrightarrow{HM}\right)^2 \\ &= \Omega H^2+2\,\overrightarrow{\Omega H}\cdot\overrightarrow{HM}+HM^2 \\ &= h^2+HM^2 \end{align*}$$

   b. Un point $M$ du plan $P$ est sur la sphère quand $\Omega M^2=R^2$, c'est-à-dire quand $HM^2=R^2-h^2$.

      Si $h>R$, le nombre $R^2-h^2$ est strictement négatif : **il n'y a aucun point commun**.

      Si $h<R$, l'égalité équivaut à $HM=\sqrt{R^2-h^2}$ : **les points communs forment le cercle du plan $P$ de centre $H$ et de rayon $\sqrt{R^2-h^2}$**.

      Si $h=R$, l'égalité s'écrit $HM=0$ : **le seul point commun est $H$, et $P$ est tangent à la sphère en $H$**.

   c. Soit $P$ le plan passant par $A$ et de vecteur normal $\overrightarrow{\Omega A}$. La droite $(\Omega A)$ est orthogonale à $P$ et coupe $P$ en $A$. Le projeté orthogonal de $\Omega$ sur $P$ est donc $A$, et $h=\Omega A=R$. D'après la question b), $P$ est tangent à la sphère en $A$.

      Réciproquement, soit $P$ un plan tangent à la sphère en $A$. Il a un seul point commun avec elle : d'après la question b), $h=R$ et ce point est $H$. Donc $H=A$, et le vecteur non nul $\overrightarrow{\Omega A}$ est normal à $P$. **Le plan tangent en $A$ est donc le plan passant par $A$ et de vecteur normal $\overrightarrow{\Omega A}$, et lui seul.**

3.
   a. Le vecteur $\overrightarrow{\Omega A}\begin{pmatrix}2\\1\\2\end{pmatrix}$ est normal au plan tangent, qui a une équation de la forme $2x+y+2z+d=0$. Le point $A$ est dans ce plan : $6+3+8+d=0$, donc $d=-17$. **Le plan tangent à $S$ en $A$ a pour équation $2x+y+2z-17=0$.**

   b. Le centre est $O$, donc $\overrightarrow{ON}\begin{pmatrix}x_0\\y_0\\z_0\end{pmatrix}$ est normal au plan tangent. Un point $M(x\,;y\,;z)$ est dans ce plan quand $\overrightarrow{NM}\cdot\overrightarrow{ON}=0$. Or :

      $$\begin{align*} \overrightarrow{NM}\cdot\overrightarrow{ON} &= \overrightarrow{OM}\cdot\overrightarrow{ON}-\overrightarrow{ON}\cdot\overrightarrow{ON} \\ &= x_0x+y_0y+z_0z-ON^2 \end{align*}$$

      Comme $N$ est sur la sphère, $ON^2=R^2$. **Le plan tangent en $N$ a pour équation $x_0x+y_0y+z_0z=R^2$.**

4.
   a. Le vecteur $\vec{n}$ est normal au plan $Q$, donc à tout plan parallèle à $Q$. D'après la question 2) c), $\overrightarrow{\Omega K}$ est normal au plan tangent en $K$. Deux vecteurs normaux à un même plan sont colinéaires : $\overrightarrow{\Omega K}=k\,\vec{n}$, où $k$ est un réel.

      On a $\Omega K=3$ et $\|\vec{n}\|=\sqrt{1+4+4}=3$, donc $|k|=1$ : $k=1$ ou $k=-1$. On ajoute $\vec{n}$ ou $-\vec{n}$ aux coordonnées de $\Omega(1\,;2\,;2)$. **Les points de contact possibles sont $(2\,;4\,;0)$ et $(0\,;0\,;4)$.**

   b. Les plans cherchés ont une équation de la forme $x+2y-2z+d=0$.

      Le point $(2\,;4\,;0)$ donne $2+8+d=0$, donc $d=-10$. Le point $(0\,;0\,;4)$ donne $-8+d=0$, donc $d=8$.

      Chacun de ces plans passe par un point de $S$, et le vecteur qui va de $\Omega$ à ce point, $\vec{n}$ ou $-\vec{n}$, lui est normal : il est tangent à $S$. Il est parallèle à $Q$. **Les deux plans ont pour équations $x+2y-2z-10=0$ et $x+2y-2z+8=0$.**

5.
   a. On a $\overrightarrow{\Omega T}\begin{pmatrix}0\\0\\5\end{pmatrix}$, donc **$\Omega T=5$**. Les droites $(TB)$ et $(\Omega B)$ sont perpendiculaires : le triangle $\Omega BT$ est rectangle en $B$. D'après le théorème de Pythagore :

      $$\begin{align*} TB^2 &= \Omega T^2-\Omega B^2 \\ &= 25-9=16 \end{align*}$$

      **Donc $TB=4$.**

   b. On utilise $\overrightarrow{\Omega B}\cdot\overrightarrow{BT}=0$ :

      $$\begin{align*} \overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T} &= \overrightarrow{\Omega B}\cdot\left(\overrightarrow{\Omega B}+\overrightarrow{BT}\right) \\ &= \Omega B^2+0 \\ &= 9 \end{align*}$$

      Soit $z$ la cote de $B$. Les deux premières coordonnées de $\overrightarrow{\Omega T}$ sont nulles, donc $5(z-2)=9$. **La cote de $B$ est $z=2+\dfrac{9}{5}=\dfrac{19}{5}$.**

   c. D'après la question b), tout point de contact est sur $S$ et dans le plan $P$ d'équation $z=\dfrac{19}{5}$.

      Réciproquement, soit $B$ un point de $S$ et de $P$. Alors $\overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T}=5\times\dfrac{9}{5}=9$ et $\Omega B^2=9$, donc :

      $$\begin{align*} \overrightarrow{\Omega B}\cdot\overrightarrow{BT} &= \overrightarrow{\Omega B}\cdot\overrightarrow{\Omega T}-\Omega B^2 \\ &= 0 \end{align*}$$

      La droite $(TB)$ est perpendiculaire à $(\Omega B)$ : elle est tangente à $S$ en $B$.

      L'ensemble cherché est donc l'intersection de $S$ et de $P$. Le vecteur de coordonnées $0$, $0$ et $1$ est normal à $P$. Le projeté orthogonal de $\Omega$ sur $P$ est donc $H\left(1\,;2\,;\dfrac{19}{5}\right)$, et $h=\dfrac{9}{5}$. Comme $h<3$, la question 2) b) donne un cercle de rayon :

      $$\begin{align*} \sqrt{9-\dfrac{81}{25}} &= \sqrt{\dfrac{144}{25}} \\ &= \dfrac{12}{5} \end{align*}$$

      **C'est le cercle du plan $z=\dfrac{19}{5}$, de centre $\left(1\,;2\,;\dfrac{19}{5}\right)$ et de rayon $\dfrac{12}{5}$.**

6.
   a. On a $\Omega B=6371$ et $\Omega T=6371+400=6771$. Le triangle $\Omega BT$ est rectangle en $B$ :

      $$\begin{align*} TB &= \sqrt{6771^2-6371^2} \\ &= \sqrt{5256800} \\ &\approx 2293 \end{align*}$$

      **L'horizon est à environ $2293$ km de la station.**

   b. Dans le triangle $\Omega BT$ rectangle en $B$ :

      $$\cos\left(B\Omega T\right)=\dfrac{\Omega B}{\Omega T}=\dfrac{6371}{6771}$$

      **L'angle $B\Omega T$ mesure environ $19.8^\circ$.**

      Le point situé juste sous la station est sur le segment $[\Omega T]$. L'arc de cercle cherché a pour rayon $6371$ km et pour angle au centre $B\Omega T$. On garde la valeur non arrondie de l'angle dans la calculatrice :

      $$2\pi\times6371\times\dfrac{B\Omega T}{360^\circ}\approx2201$$

      **Les astronautes voient donc la Terre jusqu'à environ $2201$ km du point situé juste sous eux**, loin de la moitié du globe.
