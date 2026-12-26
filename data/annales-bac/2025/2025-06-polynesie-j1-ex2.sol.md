1. L'avion Bêta touche le sol au point de $d_B$ dont la cote $z$ est nulle : $11-4t=0$, donc $t=\dfrac{11}{4}$. Alors :
   - $x=-11+5\times\dfrac{11}{4}=\dfrac{11}{4}$ ;
   - $y=-5+\dfrac{11}{4}=-\dfrac{9}{4}$.

   Le point cherché est $S\left(\dfrac{11}{4}\,;\,-\dfrac{9}{4}\,;\,0\right)$.
2.
   1. La droite $d_A$ passe par $A(-7\,;\,1\,;\,7)$ et a pour vecteur directeur $\vec{u}\,(2\,;\,-1\,;\,-3)$. Elle a pour représentation paramétrique :

      $$\begin{cases}x=-7+2k\\
      y=1-k\\
      z=7-3k\end{cases}\quad\text{où }k\in\mathbb{R}$$
   2. Les avions ne peuvent se rencontrer qu'en un point commun à $d_A$ et $d_B$. On cherche donc $k$ et $t$ tels que :

      $$\begin{cases}-7+2k=-11+5t\\
      1-k=-5+t\\
      7-3k=11-4t\end{cases}$$

      La deuxième équation donne $k=6-t$. On remplace dans la première : $-7+12-2t=-11+5t$, donc $7t=16$. On obtient $t=\dfrac{16}{7}$, puis $k=6-\dfrac{16}{7}=\dfrac{26}{7}$.

      On vérifie la troisième équation avec ces valeurs :

      $$7-3k=7-\dfrac{78}{7}=-\dfrac{29}{7}$$

      et, de l'autre côté :

      $$11-4t=11-\dfrac{64}{7}=\dfrac{13}{7}$$

      Ces nombres sont différents : le système n'a pas de solution. Les droites $d_A$ et $d_B$ n'ont aucun point commun, donc **les deux avions ne peuvent pas entrer en collision** s'ils suivent ces trajectoires.
3.
   1. On prend $k=2$ dans la représentation paramétrique de $d_A$ : $x=-7+4=-3$, $y=1-2=-1$ et $z=7-6=1$. Le point $E$ appartient donc à $d_A$ : l'avion Alpha passe par cette position.
   2. Le plan $P_E$ est perpendiculaire à $d_A$, donc $\vec{u}\,(2\,;\,-1\,;\,-3)$ est un vecteur normal de $P_E$. Le plan a une équation de la forme :

      $$2x-y-3z+d=0$$

      Le point $E(-3\,;\,-1\,;\,1)$ appartient au plan, donc $2\times(-3)-(-1)-3\times1+d=0$, c'est-à-dire $-8+d=0$. On obtient $d=8$. Une équation de $P_E$ est bien $2x-y-3z+8=0$.
   3. **Le point $F$ est sur $d_B$.** On prend $t=2$ : $x=-11+10=-1$, $y=-5+2=-3$ et $z=11-8=3$. Ce sont les coordonnées de $F$.

      **Le point $F$ est dans $P_E$.** On remplace dans l'équation du plan :

      $$2\times(-1)-(-3)-3\times3+8=0$$

      **C'est le seul point commun.** La droite $d_B$ a pour vecteur directeur $\vec{v}\,(5\,;\,1\,;\,-4)$. On calcule :

      $$\vec{u}\,\cdot\,\vec{v}\,=2\times5-1\times1-3\times(-4)=21$$

      Ce produit scalaire n'est pas nul, donc $d_B$ n'est pas parallèle à $P_E$ : elle le coupe en un seul point.

      Le point $F$ est donc le point d'intersection de $P_E$ et de $d_B$.
   4. Le vecteur $\overrightarrow{EF}$ a pour coordonnées $(2\,;\,-2\,;\,2)$. Le repère est orthonormé, donc :

      $$EF=\sqrt{2^2+(-2)^2+2^2}=\sqrt{12}=2\sqrt{3}$$

      L'unité est le kilomètre et $2\sqrt{3}\approx3{,}4641$. La distance $EF$ vaut donc environ $3\,464~\text{m}$, à $1~\text{m}$ près.
4. La distance de sécurité est $3\times1\,852=5\,556~\text{m}$. Or $EF\approx3\,464~\text{m}$, et $3\,464<5\,556$ : **la distance de sécurité n'est pas respectée**.
