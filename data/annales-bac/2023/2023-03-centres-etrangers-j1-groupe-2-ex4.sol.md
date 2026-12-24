1. On calcule les coordonnées de deux vecteurs : $\overrightarrow{AB}\,(4\,;\,1\,;\,4)$ et $\overrightarrow{AC}\,(2\,;\,5\,;\,-6)$.

   Si $\overrightarrow{AB}\,=k\,\overrightarrow{AC}$, alors $4=2k$ donne $k=2$, mais $1=5k$ donne $k=\dfrac{1}{5}$ : c'est impossible. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires.

   Les points $A$, $B$ et $C$ ne sont donc pas alignés : ils définissent un plan $\mathcal{P}$.
2.
   1. Le repère est orthonormé. On calcule deux produits scalaires :

      $$\begin{array}{rcl}\vec{n}\,\cdot\overrightarrow{AB}&=&13\times4-16\times1-9\times4\\
      &=&52-16-36=0\end{array}$$

      et

      $$\begin{array}{rcl}\vec{n}\,\cdot\overrightarrow{AC}&=&13\times2-16\times5-9\times(-6)\\
      &=&26-80+54=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $\mathcal{P}$ : il est normal à $\mathcal{P}$.
   2. Le vecteur $\vec{n}\,(13\,;\,-16\,;\,-9)$ est normal à $\mathcal{P}$, donc $\mathcal{P}$ a une équation de la forme :

      $$13x-16y-9z+d=0$$

      Le point $A(-1\,;\,-3\,;\,2)$ appartient à $\mathcal{P}$, donc $-13+48-18+d=0$, d'où $d=-17.$ Une équation du plan $\mathcal{P}$ est bien $13x-16y-9z-17=0$.
3. La droite $\mathcal{D}$ est orthogonale à $\mathcal{P}$, donc $\vec{n}$ est un vecteur directeur de $\mathcal{D}$. Elle passe par $F(15\,;\,-16\,;\,-8)$. Une représentation paramétrique est :

   $$\begin{cases}x=15+13t\\
   y=-16-16t\\
   z=-8-9t\end{cases},\ t\in\mathbb{R}$$
4. La droite $\mathcal{D}$ est orthogonale à $\mathcal{P}$ : elle le coupe en un seul point. On vérifie que le point de coordonnées $(2\,;\,0\,;\,1)$ est ce point.

   **Il appartient à $\mathcal{D}$.** Pour $t=-1$, on obtient $x=15-13=2$, $y=-16+16=0$ et $z=-8+9=1$.

   **Il appartient à $\mathcal{P}$.** On a $13\times2-16\times0-9\times1-17=26-9-17=0$.

   Donc $E$ a pour coordonnées $(2\,;\,0\,;\,1)$.
5. La droite $(FE)$ est orthogonale à $\mathcal{P}$ et $E$ appartient à $\mathcal{P}$ : $E$ est le projeté orthogonal de $F$ sur $\mathcal{P}$. La distance de $F$ à $\mathcal{P}$ est donc $FE$.

   Le point $E$ correspond à $t=-1$, donc $\overrightarrow{FE}\,=-\vec{n}$. Ainsi :

   $$\begin{array}{rcl}FE&=&\lVert\vec{n}\rVert\\
   &=&\sqrt{13^2+(-16)^2+(-9)^2}\\
   &=&\sqrt{506}.\end{array}$$
6. Soit $M$ le point de $\mathcal{D}$ de paramètre $t$. Comme $\mathcal{D}$ est orthogonale à $\mathcal{P}$ et le coupe en $E$, le projeté orthogonal de $M$ sur $\mathcal{P}$ est $E$. La distance de $M$ à $\mathcal{P}$ est donc $EM$.

   Le point $E$ a pour paramètre $-1$, donc $\overrightarrow{EM}\,=(t+1)\,\vec{n}$ et :

   $$EM=|t+1|\times\lVert\vec{n}\rVert=|t+1|\times FE$$

   On cherche $M$ tel que $EM=\dfrac{1}{2}FE$, c'est-à-dire :

   $$|t+1|=\dfrac{1}{2}$$

   Donc $t+1=\dfrac{1}{2}$ ou $t+1=-\dfrac{1}{2}$, ce qui donne $t=-0{,}5$ ou $t=-1{,}5$.

   On remplace $t$ par ces deux valeurs dans la représentation paramétrique.

   – Pour $t=-0{,}5$ : $x=15-6{,}5=8{,}5$, $y=-16+8=-8$ et $z=-8+4{,}5=-3{,}5$.

   – Pour $t=-1{,}5$ : $x=15-19{,}5=-4{,}5$, $y=-16+24=8$ et $z=-8+13{,}5=5{,}5$.

   Il y a donc deux points, symétriques par rapport à $E$ : ils ont pour coordonnées $(8{,}5\,;\,-8\,;\,-3{,}5)$ et $(-4{,}5\,;\,8\,;\,5{,}5)$.
