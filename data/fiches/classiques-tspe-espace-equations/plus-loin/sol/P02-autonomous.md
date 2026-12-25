Tout repose sur le projeté orthogonal du centre : la distance du centre au plan, comparée au rayon, dit si le plan coupe la sphère, la touche ou l'évite.

1. **Les points communs.** Soit $M$ un point de $P$. La droite $(\Omega H)$ est orthogonale à $P$, donc $\overrightarrow{\Omega H}\cdot\overrightarrow{HM}=0$. Ainsi :

   $$\begin{align*} \Omega M^2 &= \left(\overrightarrow{\Omega H}+\overrightarrow{HM}\right)^2 \\ &= \Omega H^2+2\,\overrightarrow{\Omega H}\cdot\overrightarrow{HM}+HM^2 \\ &= h^2+HM^2 \end{align*}$$

   Le point $M$ est sur la sphère quand $\Omega M^2=R^2$, c'est-à-dire quand $HM^2=R^2-h^2$.

   Si $h>R$, ce nombre est strictement négatif : **il n'y a aucun point commun**.

   Si $h<R$, on obtient $HM=\sqrt{R^2-h^2}$ : **les points communs forment le cercle du plan $P$ de centre $H$ et de rayon $\sqrt{R^2-h^2}$**.

   Si $h=R$, on obtient $HM=0$ : **le seul point commun est $H$, et $P$ est tangent à la sphère en $H$**.

   **Le plan tangent.** Soit $P$ le plan passant par $A$ et de vecteur normal $\overrightarrow{\Omega A}$. Le projeté orthogonal de $\Omega$ sur $P$ est $A$, donc $h=\Omega A=R$ : $P$ est tangent à la sphère en $A$.

   Réciproquement, si un plan $P$ est tangent à la sphère en $A$, il a un seul point commun avec elle. On est donc dans le cas $h=R$, et ce point est $H$. Donc $H=A$, et le vecteur non nul $\overrightarrow{\Omega A}$ est normal à $P$. **Le plan tangent en $A$ est donc le plan passant par $A$ et de vecteur normal $\overrightarrow{\Omega A}$, et lui seul.**

2. **Le centre et le rayon.** On fait apparaître des carrés : $x^2-2x=(x-1)^2-1$, $y^2-4y=(y-2)^2-4$ et $z^2-4z=(z-2)^2-4$. L'équation de $S$ équivaut donc à :

   $$(x-1)^2+(y-2)^2+(z-2)^2=9$$

   **La sphère $S$ a pour centre $\Omega(1\,;2\,;2)$ et pour rayon $3$.**

   **Le plan tangent.** Le point $A$ est sur $S$, car $9+9+16-6-12-16=0$. Le vecteur $\overrightarrow{\Omega A}\begin{pmatrix}2\\1\\2\end{pmatrix}$ est normal au plan tangent, qui a une équation de la forme $2x+y+2z+d=0$. Le point $A$ donne $6+3+8+d=0$, donc $d=-17$. **Le plan tangent à $S$ en $A$ a pour équation $2x+y+2z-17=0$.**

3. **Les points de contact.** Le vecteur $\vec{n}\begin{pmatrix}1\\2\\-2\end{pmatrix}$ est normal au plan donné, donc à tout plan qui lui est parallèle. Soit $K$ le point de contact d'un plan cherché. D'après la question 1), $\overrightarrow{\Omega K}$ est normal à ce plan, donc colinéaire à $\vec{n}$ : $\overrightarrow{\Omega K}=k\,\vec{n}$, où $k$ est un réel.

   Or $\Omega K=3$ et $\|\vec{n}\|=\sqrt{1+4+4}=3$, donc $|k|=1$. On ajoute $\vec{n}$ ou $-\vec{n}$ aux coordonnées de $\Omega$ : **les points de contact possibles sont $(2\,;4\,;0)$ et $(0\,;0\,;4)$**.

   **Les plans.** Ils ont une équation de la forme $x+2y-2z+d=0$. Le point $(2\,;4\,;0)$ donne $2+8+d=0$, donc $d=-10$. Le point $(0\,;0\,;4)$ donne $-8+d=0$, donc $d=8$.

   Réciproquement, chacun de ces plans passe par un point de $S$, et le vecteur qui va de $\Omega$ à ce point lui est normal : il est tangent à $S$. **Il y a deux plans : $x+2y-2z-10=0$, tangent en $(2\,;4\,;0)$, et $x+2y-2z+8=0$, tangent en $(0\,;0\,;4)$.**

4. **La distance.** La droite $(TB)$ est tangente à la sphère en $B$ : le triangle $\Omega BT$ est rectangle en $B$. On a $\Omega B=6371$ et $\Omega T=6371+400=6771$. D'après le théorème de Pythagore :

   $$\begin{align*} TB &= \sqrt{6771^2-6371^2} \\ &= \sqrt{5256800} \\ &\approx 2293 \end{align*}$$

   **L'horizon est à environ $2293$ km de la station.**

   **L'arc.** Dans le même triangle :

   $$\cos\left(B\Omega T\right)=\dfrac{\Omega B}{\Omega T}=\dfrac{6371}{6771}$$

   L'angle $B\Omega T$ mesure environ $19.8^\circ$. Le point situé juste sous la station est sur le segment $[\Omega T]$. L'arc a donc pour rayon $6371$ km et pour angle au centre $B\Omega T$. Avec la valeur non arrondie de l'angle :

   $$2\pi\times6371\times\dfrac{B\Omega T}{360^\circ}\approx2201$$

   **L'arc mesure environ $2201$ km** : les astronautes ne voient pas la moitié du globe, loin de là.
