1.
   1. Dans la représentation paramétrique de $d_2$, les coefficients du paramètre $k$ sont $2$, $1$ et $0$. Un vecteur directeur de $d_2$ est donc $\vec{v}\,(2\,;\,1\,;\,0)$.
   2. La troisième coordonnée de $\vec{v}$ est nulle, pas celle de $\vec{u}\,(1\,;\,-1\,;\,1)$, et $\vec{v}$ n'est pas nul : les vecteurs $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires. Les droites $d_1$ et $d_2$ ne sont donc pas parallèles.
   3. La droite $d_1$ passe par $H$ et a pour vecteur directeur $\vec{u}$. Elle a pour représentation paramétrique :

      $$\begin{cases}x=2+t\\
      y=3-t\\
      z=t\end{cases}\quad\text{où }t\in\mathbb{R}.$$

      Un point commun aux deux droites correspondrait à deux réels $t$ et $k$ tels que :

      $$\begin{cases}2+t=2k-3\\
      3-t=k\\
      t=5\end{cases}$$

      La troisième équation donne $t=5$, et la deuxième donne alors $k=-2$. Dans la première, on obtient $2+t=7$ d'un côté et $2k-3=-7$ de l'autre. Le système n'a pas de solution.

      Les droites $d_1$ et $d_2$ n'ont aucun point commun : elles ne sont pas sécantes.
   4. Les droites $d_1$ et $d_2$ ne sont ni parallèles, ni sécantes : elles sont **non coplanaires**.
2.
   1. Le repère est orthonormé. On calcule les deux produits scalaires :

      $$\vec{w}\,\cdot\,\vec{u}=-1\times1+2\times(-1)+3\times1=0$$

      et

      $$\vec{w}\,\cdot\,\vec{v}=-1\times2+2\times1+3\times0=0.$$

      Donc $\vec{w}$ est orthogonal à $\vec{u}$ et à $\vec{v}$.
   2. Un point de $d_2$ a pour coordonnées $(2k-3\,;\,k\,;\,5)$, avec $k$ réel. Il appartient au plan $P$ si et seulement si :

      $$\begin{array}{rcl}5(2k-3)+4k-5-22&=&0\\
      14k-42&=&0\\
      k&=&3.\end{array}$$

      Il y a donc un seul point commun. Pour $k=3$, ses coordonnées sont $x=2\times3-3=3$, $y=3$ et $z=5$ : c'est bien le point $M(3\,;\,3\,;\,5)$.
3.
   1. On cherche un point commun à $\Delta$ et $d_1$, c'est-à-dire deux réels $r$ et $t$ tels que :

      $$\begin{cases}-r+3=2+t\\
      2r+3=3-t\\
      3r+5=t\end{cases}$$

      La deuxième équation donne $t=-2r$. La troisième devient $3r+5=-2r$, donc $r=-1$, puis $t=2$. On vérifie la première : $-r+3=4$ et $2+t=4$. Le système a donc une unique solution.

      Pour $t=2$, le point de $d_1$ a pour coordonnées $(4\,;\,1\,;\,2)$. Les droites $\Delta$ et $d_1$ sont sécantes au point $L(4\,;\,1\,;\,2)$.

      De plus, leurs vecteurs directeurs $\vec{w}$ et $\vec{u}$ sont orthogonaux d'après la question **2.a)**. Les droites $\Delta$ et $d_1$ sont donc perpendiculaires en $L$.
   2. On vient de voir que $\Delta$ est perpendiculaire à $d_1$.

      Le point $M$ appartient à $\Delta$ et aussi à $d_2$, d'après la question **2.b)** : ces deux droites sont sécantes en $M$. Leurs vecteurs directeurs $\vec{w}$ et $\vec{v}$ sont orthogonaux, donc $\Delta$ est perpendiculaire à $d_2$.

      La droite $\Delta$ est perpendiculaire à la fois à $d_1$ et à $d_2$ : elle est solution du problème posé.
