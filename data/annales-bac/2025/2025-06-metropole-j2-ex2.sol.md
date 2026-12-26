**Partie A**

1. On montre que $S$ appartient aux deux droites, puis que ces droites ne sont pas confondues.

   - **Sur $d$.** Pour $t=-1$, on obtient $x=\dfrac{3}{2}-2=-\dfrac{1}{2}$, $y=2-1=1$ et $z=3+1=4$. Donc $S$ appartient à $d$.
   - **Sur $d'$.** Pour $s=-\dfrac{1}{2}$, on obtient $x=-\dfrac{1}{2}$, $y=\dfrac{3}{2}-\dfrac{1}{2}=1$ et $z=3+1=4$. Donc $S$ appartient à $d'$.
   - **Directions.** La droite $d$ a pour vecteur directeur $\vec{u}\,(2\,;\,1\,;\,-1)$ et la droite $d'$ a pour vecteur directeur $\vec{v}\,(1\,;\,1\,;\,-2)$. Leurs deuxièmes coordonnées sont égales, mais pas les premières : ces vecteurs ne sont pas colinéaires.

   Les droites $d$ et $d'$ ne sont pas parallèles et ont $S$ pour point commun : elles sont sécantes en $S$.
2.
   1. On calcule $\overrightarrow{AB}(2\,;\,-3\,;\,1)$ et $\overrightarrow{AC}(2\,;\,-1\,;\,0)$. Ces vecteurs ne sont pas colinéaires : leurs premières coordonnées sont égales, mais pas les deuxièmes. Ils dirigent donc le plan $(ABC)$. De plus :

      $$\vec{n}\cdot\overrightarrow{AB}=1\times2+2\times(-3)+4\times1=0$$

      $$\vec{n}\cdot\overrightarrow{AC}=1\times2+2\times(-1)+4\times0=0$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$ : il est normal à ce plan.
   2. Le vecteur $\vec{n}\,(1\,;\,2\,;\,4)$ est normal au plan $(ABC)$, qui a donc une équation de la forme :

      $$x+2y+4z+d=0$$

      Le point $A(-1\,;\,2\,;\,1)$ appartient au plan, donc $-1+4+4+d=0$, d'où $d=-7$. Une équation du plan $(ABC)$ est bien $x+2y+4z-7=0$.
   3. On remplace $x$, $y$ et $z$ par les coordonnées de $S$ :

      $$-\dfrac{1}{2}+2\times1+4\times4-7=\dfrac{21}{2}$$

      Ce nombre n'est pas nul, donc $S$ n'appartient pas au plan $(ABC)$. Les points $A$, $B$, $C$ et $S$ ne sont pas coplanaires.
3.
   1. On vérifie deux conditions.

      - **$H$ appartient au plan $(ABC)$.** En effet, $-1+2\times0+4\times2-7=0$.
      - **$(SH)$ est orthogonale au plan $(ABC)$.** On calcule $\overrightarrow{HS}\left(\dfrac{1}{2}\,;\,1\,;\,2\right)$. On constate que $\overrightarrow{HS}=\dfrac{1}{2}\,\vec{n}$ : ce vecteur est normal au plan $(ABC)$.

      Donc $H$ est le projeté orthogonal de $S$ sur le plan $(ABC)$.
   2. Le projeté orthogonal de $S$ sur le plan $(ABC)$ est le point de ce plan le plus proche de $S$. Donc, pour tout point $M$ du plan, $SM\geqslant SH$.

      Or $\lVert \vec{n}\rVert=\sqrt{1^2+2^2+4^2}=\sqrt{21}$, donc :

      $$SH=\dfrac{1}{2}\lVert \vec{n}\rVert=\dfrac{\sqrt{21}}{2}$$

      Ainsi, $SM\geqslant\dfrac{\sqrt{21}}{2}$ pour tout point $M$ du plan $(ABC)$ : aucun point $M$ de ce plan ne vérifie $SM<\dfrac{\sqrt{21}}{2}$.

**Partie B**

1. On calcule $\overrightarrow{CS}\left(-\dfrac{3}{2}\,;\,0\,;\,3\right)$. L'égalité $\overrightarrow{CM}=k\,\overrightarrow{CS}$ donne :

   $$\begin{cases}x_M-1=-\dfrac{3}{2}k\\
   y_M-1=0\\
   z_M-1=3k\end{cases}$$

   Donc $M\left(1-\dfrac{3}{2}k\,;\,1\,;\,1+3k\right)$.
2. Le triangle $MAB$ est rectangle en $M$ lorsque $\overrightarrow{MA}\cdot\overrightarrow{MB}=0$. Les coordonnées de ces vecteurs sont :

   - $\overrightarrow{MA}\left(-2+\dfrac{3}{2}k\,;\,1\,;\,-3k\right)$ ;
   - $\overrightarrow{MB}\left(\dfrac{3}{2}k\,;\,-2\,;\,1-3k\right)$.

   On calcule séparément les trois produits de coordonnées :

   - $\left(-2+\dfrac{3}{2}k\right)\times\dfrac{3}{2}k=-3k+\dfrac{9}{4}k^2$ ;
   - $1\times(-2)=-2$ ;
   - $-3k(1-3k)=-3k+9k^2$.

   On les additionne :

   $$\overrightarrow{MA}\cdot\overrightarrow{MB}=\dfrac{45}{4}k^2-6k-2$$

   On résout l'équation $\dfrac{45}{4}k^2-6k-2=0$. Son discriminant est :

   $$\Delta=(-6)^2-4\times\dfrac{45}{4}\times(-2)=126$$

   Il est strictement positif : l'équation a deux solutions réelles.

   $$k_1=\dfrac{6-\sqrt{126}}{22{,}5}\approx-0{,}23$$

   $$k_2=\dfrac{6+\sqrt{126}}{22{,}5}\approx0{,}77$$

   Seule $k_2$ appartient à l'intervalle $[0\,;\,1]$. Le point $M$ correspondant est distinct de $A$ et de $B$, car sa deuxième coordonnée est $1$, alors que celles de $A$ et de $B$ sont $2$ et $-1$. Le triangle $MAB$ est donc bien défini.

   **Il existe un point $M$ du segment $[CS]$, et un seul, tel que le triangle $MAB$ soit rectangle en $M$** : c'est le point obtenu pour $k=k_2$.
