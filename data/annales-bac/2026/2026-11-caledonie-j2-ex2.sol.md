**Partie A**

1. On cherche un réel $t$ qui donne les coordonnées de $C(1\,;\,0\,;\,2)$. L'égalité $4t-3=1$ donne $t=1$. Pour $t=1$, on a aussi $y=5-5=0$ et $z=1+1=2$. Donc $C$ appartient à $\Delta$.
2. Un point de $\Delta$ de paramètre $t$ appartient au plan $P$ si et seulement si $x-3=0$, c'est-à-dire :

   $$(4t-3)-3=0$$

   Cette équation a une unique solution, $t=\dfrac{3}{2}$. La droite $\Delta$ coupe donc le plan $P$ en un seul point $F$. Ses coordonnées sont $x=3$, $y=5\times\tfrac{3}{2}-5=\tfrac{5}{2}$ et $z=\tfrac{3}{2}+1=\tfrac{5}{2}$. Donc :

   $$F\left(3\,;\,\dfrac{5}{2}\,;\,\dfrac{5}{2}\right).$$
3. On calcule les coordonnées de deux vecteurs du plan : $\overrightarrow{AB}\,(1\,;\,2\,;\,2)$ et $\overrightarrow{AD}\,(0\,;\,1\,;\,2)$. Ils ne sont pas colinéaires, car la première coordonnée de $\overrightarrow{AD}$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AD}$ n'est pas nul. Les points $A$, $B$ et $D$ définissent donc bien un plan.

   On calcule les produits scalaires :

   $$\vec{u}\;\cdot\;\overrightarrow{AB}\;=\,2\times1-2\times2+1\times2\,=\,0$$

   et

   $$\vec{u}\;\cdot\;\overrightarrow{AD}\;=\,2\times0-2\times1+1\times2\,=\,0$$

   Le vecteur $\vec{u}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABD)$ : c'est un vecteur normal à ce plan.

   Le plan $(ABD)$ a donc une équation de la forme $2x-2y+z+d=0$. Il passe par $A(1\,;\,0\,;\,1)$, donc $2-0+1+d=0$, d'où $d=-3$. Une équation cartésienne du plan $(ABD)$ est :

   $$2x-2y+z-3=0.$$
4. On remplace par les coordonnées de $E(3\,;\,2\,;\,1)$ :

   $$2\times3-2\times2+1-3=0$$

   Le point $E$ appartient donc au plan $(ABD)$.
5. Les points $A$, $B$ et $D$ sont dans le plan $(ABD)$, et $E$ aussi d'après la question 4. Les droites $(AB)$ et $(DE)$ sont donc coplanaires. Elles sont soit parallèles, soit sécantes.

   Elles ont pour vecteurs directeurs $\overrightarrow{AB}\,(1\,;\,2\,;\,2)$ et $\overrightarrow{DE}\,(2\,;\,1\,;\,-2)$. Pour passer de $\overrightarrow{AB}$ à $\overrightarrow{DE}$, il faudrait multiplier la première coordonnée par $2$, mais la deuxième par $\dfrac{1}{2}$ : ces vecteurs ne sont pas colinéaires, donc les droites ne sont pas parallèles.

   **Les droites $(AB)$ et $(DE)$ sont sécantes.**

**Partie B**

1. **$H$ appartient à $(AB)$.** Le vecteur $\overrightarrow{AH}$ a pour coordonnées $\left(\tfrac{1}{2}\,;\,1\,;\,1\right)$, donc $\overrightarrow{AH}\;=\;\tfrac{1}{2}\,\overrightarrow{AB}$. Ces vecteurs sont colinéaires, donc $H$ appartient à la droite $(AB)$.

   **$H$ appartient à $S$.** Le vecteur $\overrightarrow{\Omega H}$ a pour coordonnées $\left(0\,;\,-\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$, donc :

   $$\Omega H=\sqrt{0+\dfrac{1}{4}+\dfrac{1}{4}}=\sqrt{\dfrac{1}{2}}=\dfrac{\sqrt{2}}{2}$$

   Cette distance est égale au rayon : $H$ appartient à la sphère $S$.
2. On calcule le produit scalaire de $\overrightarrow{\Omega H}$ et de $\overrightarrow{AB}$ :

   $$\overrightarrow{\Omega H}\;\cdot\;\overrightarrow{AB}\;=\,0\times1-\dfrac{1}{2}\times2+\dfrac{1}{2}\times2\,=\,0$$

   La droite $(\Omega H)$ est donc perpendiculaire à $(AB)$ en $H$ : le point $H$ est le projeté orthogonal de $\Omega$ sur la droite $(AB)$.

   Soit $M$ un point de $(AB)$ différent de $H$. Le triangle $\Omega HM$ est rectangle en $H$. D'après le théorème de Pythagore :

   $$\Omega M^2=\Omega H^2+HM^2$$

   Comme $HM>0$, on a $\Omega M>\Omega H$. La distance $\Omega M$ est donc strictement supérieure au rayon de la sphère, et $M$ n'appartient pas à $S$.

   Le point $H$ est donc le seul point commun à la droite $(AB)$ et à la sphère $S$.
