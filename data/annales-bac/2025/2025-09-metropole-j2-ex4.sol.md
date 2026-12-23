1.
   1. On calcule $\overrightarrow{AB}\,(-5\,;\,2\,;\,-5)$ et $\overrightarrow{AC}\,(-4\,;\,5\,;\,2)$.

      Si $\overrightarrow{AC}\,=\,k\,\overrightarrow{AB}$, alors $-4=-5k$ donne $k=0{,}8$, et $5=2k$ donne $k=2{,}5$. C'est impossible : ces vecteurs ne sont pas colinéaires.

      Les points $A$, $B$ et $C$ ne sont donc pas alignés.
   2. Les points $A$, $B$ et $C$ ne sont pas alignés : ils définissent le plan $(ABC)$. On teste si $D(-3\,;\,-4\,;\,6)$ appartient à ce plan :

      $$29\times(-3)+30\times(-4)-17\times6=-309$$

      Comme $-309\neq35$, le point $D$ n'appartient pas au plan $(ABC)$. Les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires.
2.
   1. On note $I$ le milieu de $[AB]$. Ses coordonnées sont les moyennes de celles de $A$ et de $B$ :

      $$I\left(\dfrac{4-1}{2}\,;\,\dfrac{-1+1}{2}\,;\,\dfrac{3-2}{2}\right)$$

      Donc $I(1{,}5\,;\,0\,;\,0{,}5)$.
   2. Le plan $P_1$ est orthogonal à la droite $(AB)$, donc $\overrightarrow{AB}\,(-5\,;\,2\,;\,-5)$ est un vecteur normal à $P_1$. Le vecteur opposé, de coordonnées $(5\,;\,-2\,;\,5)$, l'est aussi. Le plan $P_1$ a donc une équation de la forme :

      $$5x-2y+5z=d$$

      Il passe par $I(1{,}5\,;\,0\,;\,0{,}5)$, donc $d=5\times1{,}5-2\times0+5\times0{,}5=10$. Une équation cartésienne de $P_1$ est bien $5x-2y+5z=10$.
3.
   1. Le repère est orthonormé, avec $C(0\,;\,4\,;\,5)$ et $D(-3\,;\,-4\,;\,6)$. Pour $C$ :

      $$\begin{array}{rcl}MC^2&=&x^2+(y-4)^2+(z-5)^2\\
      &=&x^2+y^2+z^2-8y-10z+41\end{array}$$

      et pour $D$ :

      $$\begin{array}{rcl}MD^2&=&(x+3)^2+(y+4)^2+(z-6)^2\\
      &=&x^2+y^2+z^2\\
      &&+\,6x+8y-12z+61\end{array}$$

      Le plan $P_2$ est l'ensemble des points équidistants de $C$ et de $D$. Un point $M$ appartient donc à $P_2$ si et seulement si $MC=MD$, c'est-à-dire $MC^2=MD^2$. Les termes $x^2$, $y^2$ et $z^2$ se simplifient :

      $$-8y-10z+41=6x+8y-12z+61$$

      On regroupe les termes, puis on divise par $2$ :

      $$\begin{array}{rcl}-6x-16y+2z&=&20\\
      -3x-8y+z&=&10\end{array}$$

      Une équation cartésienne de $P_2$ est bien $-3x-8y+z=10$.
   2. Le plan $P_1$ a pour vecteur normal $\vec{n}_1\,(5\,;\,-2\,;\,5)$ et le plan $P_2$ a pour vecteur normal $\vec{n}_2\,(-3\,;\,-8\,;\,1)$.

      Si $\vec{n}_1\,=\,k\,\vec{n}_2$, alors $5=-3k$ donne $k$ négatif, et $-2=-8k$ donne $k$ positif. C'est impossible : ces vecteurs ne sont pas colinéaires.

      Les plans $P_1$ et $P_2$ ne sont donc pas parallèles : ils sont sécants.
4. Soit $t$ un réel et $M(-2-1{,}9t\,;\,t\,;\,4+2{,}3t)$ le point de $\Delta$ de paramètre $t$.

   **$\Delta$ est contenue dans $P_1$ :**

   $$\begin{array}{rl}&5(-2-1{,}9t)-2t+5(4+2{,}3t)\\
   =&-10-9{,}5t-2t+20+11{,}5t\\
   =&10\end{array}$$

   **$\Delta$ est contenue dans $P_2$ :**

   $$\begin{array}{rl}&-3(-2-1{,}9t)-8t+(4+2{,}3t)\\
   =&6+5{,}7t-8t+4+2{,}3t\\
   =&10\end{array}$$

   Tous les points de $\Delta$ appartiennent à $P_1$ et à $P_2$. Or $P_1$ et $P_2$ sont sécants : leur intersection est une droite. Cette droite est donc $\Delta$.
5. Un point de $\Delta$ de paramètre $t$ appartient à $P_3$ si et seulement si :

   $$8(-2-1{,}9t)-10t-4(4+2{,}3t)=-15$$

   On développe et on réduit :

   $$\begin{array}{rcl}-16-15{,}2t-10t-16-9{,}2t&=&-15\\
   -32-34{,}4t&=&-15\\
   -34{,}4t&=&17\end{array}$$

   Cette équation a une unique solution : $t=-\dfrac{17}{34{,}4}=-\dfrac{85}{172}$.

   La droite $\Delta$ et le plan $P_3$ ont donc exactement un point commun : ils sont sécants.
6. On note $K$ le point d'intersection de $\Delta$ et de $P_3$. Chaque plan médiateur est l'ensemble des points équidistants des extrémités du segment :

   - $KA=KB$, car $K$ appartient à $\Delta$, donc à $P_1$ ;
   - $KC=KD$, car $K$ appartient à $\Delta$, donc à $P_2$ ;
   - $KA=KC$, car $K$ appartient à $P_3$.

   On en déduit $KA=KB=KC=KD$ : le point $K$ est à égale distance des quatre points.

   D'après la question **1.b**, les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires. Il existe donc un unique point situé à égale distance de ces quatre points : c'est $H$. Donc $K=H$.

   *Remarque :* en remplaçant $t$ par $-\dfrac{85}{172}$, on obtient $H\left(-\dfrac{365}{344}\,;\,-\dfrac{85}{172}\,;\,\dfrac{985}{344}\right)$.
