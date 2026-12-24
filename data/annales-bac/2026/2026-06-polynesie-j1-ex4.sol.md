1.
   1. On calcule $\overrightarrow{AB}\,(-1\,;\,1\,;\,3)$ et $\overrightarrow{AC}\,(-3\,;\,2\,;\,1)$.

      Pour passer de la première coordonnée de $\overrightarrow{AB}$ à celle de $\overrightarrow{AC}$, on multiplie par $3.$ Or $3\times1=3$, et la deuxième coordonnée de $\overrightarrow{AC}$ est $2$. Les deux vecteurs ne sont donc pas colinéaires.

      Les points $A$, $B$ et $C$ ne sont pas alignés : ils définissent un plan.
   2. On calcule les produits scalaires de $\vec{n}$ avec deux vecteurs non colinéaires du plan $(ABC)$ :

      $$\begin{array}{l}\vec{n}\,\cdot\,\overrightarrow{AB}\,=5\times(-1)+8\times1-1\times3=0\\
      \vec{n}\,\cdot\,\overrightarrow{AC}\,=5\times(-3)+8\times2-1\times1=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$, donc c'est un vecteur normal à ce plan.
   3. Le vecteur $\vec{n}\,(5\,;\,8\,;\,-1)$ est normal au plan $(ABC)$, donc ce plan a une équation de la forme :

      $$5x+8y-z+d=0$$

      Le point $A(1\,;\,2\,;\,-1)$ appartient au plan, donc $5\times1+8\times2-(-1)+d=0$, d'où $d=-22$.

      Une équation cartésienne du plan $(ABC)$ est bien $5x+8y-z-22=0$.
   4. On remplace par les coordonnées de $D(8\,;\,2\,;\,-11)$ :

      $$5\times8+8\times2-(-11)-22=45$$

      Ce nombre n'est pas nul : le point $D$ n'appartient pas au plan $(ABC)$.
2.
   1. La droite $\Delta$ est orthogonale au plan $(ABC)$, donc le vecteur normal $\vec{n}\,(5\,;\,8\,;\,-1)$ est un vecteur directeur de $\Delta$. De plus, $\Delta$ passe par $D(8\,;\,2\,;\,-11)$. Une représentation paramétrique de $\Delta$ est donc bien :

      $$\begin{cases}x=8+5t\\
      y=2+8t\\
      z=-11-t\end{cases}\quad\text{avec }t\in\mathbb{R}.$$
   2. Le point de $\Delta$ de paramètre $t$ appartient au plan $(ABC)$ si et seulement si :

      $$5(8+5t)+8(2+8t)-(-11-t)-22=0$$

      On développe et on réduit : $90t+45=0$, donc $t=-\dfrac{1}{2}$.

      On remplace $t$ par cette valeur dans la représentation paramétrique :

      $$\begin{cases}x=8-\tfrac{5}{2}=\tfrac{11}{2}\\
      \;\\
      y=2-4=-2\\
      \;\\
      z=-11+\tfrac{1}{2}=-\tfrac{21}{2}\end{cases}$$

      Le point $E$ a bien pour coordonnées $\left(\dfrac{11}{2}\,;\,-2\,;\,-\dfrac{21}{2}\right)$.
   3. Le point $E$ est le point de $\Delta$ de paramètre $-\dfrac{1}{2}$, donc $\overrightarrow{DE}\,=-\dfrac{1}{2}\vec{n}$. Ainsi :

      $$DE=\dfrac{1}{2}\lVert\vec{n}\rVert=\dfrac{1}{2}\sqrt{5^2+8^2+(-1)^2}=\dfrac{\sqrt{90}}{2}$$

      Comme $\sqrt{90}=3\sqrt{10}$, la distance du point $D$ au plan $(ABC)$ est :

      $$DE=\dfrac{3\sqrt{10}}{2}.$$
3.
   1. Il faut montrer deux choses : le point $H$ est sur la droite $(BC)$, et la droite $(AH)$ est perpendiculaire à $(BC)$.

      **Le point H est sur la droite (BC).** L'entrée 2 remplace $x$, $y$ et $z$ par les coordonnées de $H$ dans la représentation paramétrique de $(BC)$. La sortie 2 donne une solution commune aux trois équations, $k=\dfrac{1}{3}$. Donc $H$ appartient à $(BC)$.

      **Les vecteurs sont orthogonaux.** La droite $(BC)$ est dirigée par $\overrightarrow{BC}\,(-2\,;\,1\,;\,-2)$. Le vecteur $\overrightarrow{AH}$ a pour coordonnées :

      $$\left(-\dfrac{2}{3}-1\,;\,\dfrac{10}{3}-2\,;\,\dfrac{4}{3}-(-1)\right)$$

      L'entrée 1 est donc le calcul de $\overrightarrow{AH}\,\cdot\,\overrightarrow{BC}$, et la sortie 1 indique que ce produit scalaire est nul. La droite $(AH)$ est perpendiculaire à $(BC)$.

      Le point $H$ est donc le projeté orthogonal du point $A$ sur la droite $(BC).$

      *Remarque :* le sujet distribué affichait par erreur $k=-\tfrac{1}{3}$ dans la sortie 2. L'équation $-2k=-\tfrac{2}{3}$ donne bien $k=\tfrac{1}{3}$. L'énoncé a été corrigé ici, ainsi que des parenthèses mal placées dans les entrées 3 et 4.
   2. L'entrée 3 calcule la longueur $AH$, à partir des coordonnées de $\overrightarrow{AH}$ : la sortie 3 donne $AH=\sqrt{10}$. L'entrée 4 calcule la longueur $BC$ : la sortie 4 donne $BC=3$.

      D'après la question 3.a, $[AH]$ est la hauteur issue de $A$ dans le triangle $ABC$. L'aire de ce triangle est :

      $$\mathcal{B}=\dfrac{BC\times AH}{2}=\dfrac{3\sqrt{10}}{2}$$

      On choisit $ABC$ comme base du tétraèdre $ABCD$. La hauteur relative à cette base est la distance du point $D$ au plan $(ABC)$, c'est-à-dire $DE=\dfrac{3\sqrt{10}}{2}$. Donc :

      $$\mathcal{V}=\dfrac{1}{3}\times\dfrac{3\sqrt{10}}{2}\times\dfrac{3\sqrt{10}}{2}$$

      Le produit des deux dernières fractions est $\dfrac{9\times10}{4}=22{,}5$. On obtient :

      $$\mathcal{V}=\dfrac{22{,}5}{3}=7{,}5$$

      Le volume du tétraèdre $ABCD$ est égal à $7{,}5$ unités de volume.
