Un point est à égale distance de quatre points quand il est dans trois plans médiateurs : on coupe les deux premiers, puis on coupe la droite obtenue par le troisième.

1.
   a. $I$ est le milieu de $[AB]$, donc $\overrightarrow{MA}+\overrightarrow{MB}=2\,\overrightarrow{MI}$. On factorise une différence de deux carrés :

      $$\begin{align*} MB^2-MA^2 &= \left(\overrightarrow{MB}-\overrightarrow{MA}\right)\cdot\left(\overrightarrow{MB}+\overrightarrow{MA}\right) \\ &= \overrightarrow{AB}\cdot\left(2\,\overrightarrow{MI}\right) \\ &= -2\,\overrightarrow{IM}\cdot\overrightarrow{AB} \end{align*}$$

      Des distances sont positives, donc $MA=MB$ équivaut à $MB^2-MA^2=0$, c'est-à-dire à $\overrightarrow{IM}\cdot\overrightarrow{AB}=0$. Or cette égalité caractérise les points du plan passant par $I$ et de vecteur normal $\overrightarrow{AB}$. **Le plan médiateur de $[AB]$ est l'ensemble des points $M$ tels que $MA=MB$.**

   b. On a $\overrightarrow{IM}=\overrightarrow{AM}-\overrightarrow{AI}$ et $\overrightarrow{AI}=\dfrac{1}{2}\overrightarrow{AB}$, donc :

      $$\begin{align*} \overrightarrow{IM}\cdot\overrightarrow{AB} &= \overrightarrow{AM}\cdot\overrightarrow{AB}-\dfrac{1}{2}\overrightarrow{AB}\cdot\overrightarrow{AB} \\ &= \overrightarrow{AM}\cdot\overrightarrow{AB}-\dfrac{AB^2}{2} \end{align*}$$

      D'après la question a), $MA=MB$ équivaut à $\overrightarrow{IM}\cdot\overrightarrow{AB}=0$, donc à **$\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$**.

2.
   a. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont normaux à ces deux plans. Ils ne sont pas colinéaires, car $A$, $B$ et $C$ ne sont pas alignés. Les deux plans ne sont donc pas parallèles : **ils se coupent selon une droite $\Delta$**.

      Un point $M$ est sur $\Delta$ quand il est dans les deux plans, c'est-à-dire quand $MA=MB$ et $MA=MC$. Donc **$\Delta$ est l'ensemble des points à égale distance de $A$, $B$ et $C$**.

   b. La droite $\Delta$ est contenue dans le plan médiateur de $[AB]$, de vecteur normal $\overrightarrow{AB}$ : donc $\vec{d}\cdot\overrightarrow{AB}=0$. Elle est aussi contenue dans le plan médiateur de $[AC]$ : donc $\vec{d}\cdot\overrightarrow{AC}=0$.

      Le vecteur non nul $\vec{d}$ est orthogonal aux deux vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$, qui sont non colinéaires et dirigent le plan $(ABC)$. **C'est un vecteur normal au plan $(ABC)$.**

   c. Si $\Delta$ était parallèle au plan médiateur de $[AD]$, ou contenue dans ce plan, alors $\vec{d}$ serait orthogonal à un vecteur normal de ce plan, $\overrightarrow{AD}$. On aurait $\overrightarrow{AD}\cdot\vec{d}=0$. Comme $\vec{d}$ est normal au plan $(ABC)$, qui passe par $A$, le point $D$ serait dans le plan $(ABC)$.

      C'est impossible, car $ABCD$ est un tétraèdre. **La droite $\Delta$ coupe donc le plan médiateur de $[AD]$ en un seul point.**

   d. Un point est à égale distance de $A$, $B$, $C$ et $D$ quand il est sur $\Delta$ (il est alors à égale distance de $A$, $B$ et $C$) et dans le plan médiateur de $[AD]$. D'après la question c), **il existe un tel point $\Omega$, et un seul**.

      La sphère de centre $\Omega$ et de rayon $\Omega A$ passe par les quatre points. Réciproquement, si une sphère passe par ces points, son centre est à égale distance des quatre : c'est $\Omega$, et son rayon est $\Omega A$. **Une seule sphère passe par $A$, $B$, $C$ et $D$.**

3.
   a. On a $\overrightarrow{AB}\begin{pmatrix}4\\0\\0\end{pmatrix}$ et $\overrightarrow{AC}\begin{pmatrix}6\\6\\0\end{pmatrix}$. Ces vecteurs ne sont pas colinéaires : la deuxième coordonnée est nulle pour le premier, pas pour le second. De plus $\vec{k}\cdot\overrightarrow{AB}=0$ et $\vec{k}\cdot\overrightarrow{AC}=0$ : **$\vec{k}$ est normal au plan $(ABC)$**.

      On a $\overrightarrow{AD}\begin{pmatrix}0\\2\\6\end{pmatrix}$, donc $\overrightarrow{AD}\cdot\vec{k}=6\neq0$ : **$D$ n'est pas dans le plan $(ABC)$**.

   b. Le point $\Omega(x\,;y\,;z)$ est dans les plans médiateurs de $[AB]$, $[AC]$ et $[AD]$. On calcule $AB^2=16$, $AC^2=6^2+6^2=72$ et $AD^2=2^2+6^2=40$. D'après la question 1) b) :

      $$\begin{align*} 4x &= 8 \\ 6x+6y &= 36 \\ 2y+6z &= 20 \end{align*}$$

      La première équation donne $x=2$. La deuxième donne $x+y=6$, donc $y=4$. La troisième donne $6z=20-8=12$, donc $z=2$. **Le centre est $\Omega(2\,;4\,;2)$.**

   c. Comme $A$ est l'origine du repère :

      $$\begin{align*} \Omega A &= \sqrt{2^2+4^2+2^2} \\ &= \sqrt{24}=2\sqrt{6} \end{align*}$$

      **Le rayon est $2\sqrt{6}\approx4.90$.** De même, $\overrightarrow{\Omega D}\begin{pmatrix}-2\\-2\\4\end{pmatrix}$, donc $\Omega D^2=4+4+16=24$ : on retrouve $\Omega D=2\sqrt{6}$.

4.
   a. Soit $\Omega(x\,;y\,;z)$ le centre. Avec $AB^2=p^2$, $AC^2=q^2$ et $AD^2=s^2$, la question 1) b) donne :

      $$\begin{align*} px &= \dfrac{p^2}{2} \\ qy &= \dfrac{q^2}{2} \\ sz &= \dfrac{s^2}{2} \end{align*}$$

      Comme $p$, $q$ et $s$ ne sont pas nuls, **$\Omega\left(\dfrac{p}{2}\,;\dfrac{q}{2}\,;\dfrac{s}{2}\right)$**. Le rayon est :

      $$\begin{align*} \Omega A &= \sqrt{\dfrac{p^2}{4}+\dfrac{q^2}{4}+\dfrac{s^2}{4}} \\ &= \dfrac{1}{2}\sqrt{p^2+q^2+s^2} \end{align*}$$

      Soit $M$ un sommet du pavé. Son abscisse vaut $0$ ou $p$, son ordonnée $0$ ou $q$, sa cote $0$ ou $s$. Les coordonnées de $\overrightarrow{\Omega M}$ sont donc $\pm\dfrac{p}{2}$, $\pm\dfrac{q}{2}$ et $\pm\dfrac{s}{2}$. Leurs carrés ne dépendent pas des signes : $\Omega M=\Omega A$. **La sphère passe par les huit sommets du pavé.**

   b. Les vecteurs portés par les six arêtes ont deux coordonnées égales à $c$ ou $-c$, et une coordonnée nulle :

      $$\overrightarrow{AB}\begin{pmatrix}c\\c\\0\end{pmatrix}\,,\ \overrightarrow{AC}\begin{pmatrix}c\\0\\c\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}0\\c\\c\end{pmatrix}$$

      $$\overrightarrow{BC}\begin{pmatrix}0\\-c\\c\end{pmatrix}\,,\ \overrightarrow{BD}\begin{pmatrix}-c\\0\\c\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}-c\\c\\0\end{pmatrix}$$

      Les six arêtes ont donc la même longueur, $\sqrt{c^2+c^2}=c\sqrt{2}$ : ce sont des diagonales de faces du cube.

      De plus $\vec{n}\cdot\overrightarrow{AB}=c-c=0$ et $\vec{n}\cdot\overrightarrow{AC}=c-c=0$. Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires, donc $\vec{n}$ est normal au plan $(ABC)$. Or $\vec{n}\cdot\overrightarrow{AD}=-2c\neq0$ : $D$ n'est pas dans ce plan. **$ABCD$ est un tétraèdre régulier d'arête $a=c\sqrt{2}$.**

   c. On applique la question a) au cube, avec $p=q=s=c$. La sphère qui passe par les huit sommets du cube passe par $A$, $B$, $C$ et $D$. D'après la question 2) d), c'est la sphère circonscrite à $ABCD$. Son rayon est $\dfrac{1}{2}\sqrt{3c^2}=\dfrac{c\sqrt{3}}{2}$. Comme $c=\dfrac{a}{\sqrt{2}}$ :

      $$\begin{align*} \dfrac{c\sqrt{3}}{2} &= \dfrac{a\sqrt{3}}{2\sqrt{2}} \\ &= \dfrac{a\sqrt{3}\times\sqrt{2}}{4} \\ &= \dfrac{a\sqrt{6}}{4} \end{align*}$$

      Deux tétraèdres réguliers de même arête sont superposables : le résultat est vrai pour tous. **Le rayon est $\dfrac{a\sqrt{6}}{4}$.**

5.
   a. $I$ est le milieu de $[AB]$, donc $\overrightarrow{\Omega I}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}\right)$. Ainsi :

      $$\begin{align*} \overrightarrow{IN} &= \overrightarrow{\Omega N}-\overrightarrow{\Omega I} \\ &= \dfrac{1}{2}\left(\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right) \end{align*}$$

   b. On écrit $\overrightarrow{CD}=\overrightarrow{\Omega D}-\overrightarrow{\Omega C}$ :

      $$\begin{align*} \overrightarrow{IN}\cdot\overrightarrow{CD} &= \dfrac{1}{2}\left(\overrightarrow{\Omega D}+\overrightarrow{\Omega C}\right)\cdot\left(\overrightarrow{\Omega D}-\overrightarrow{\Omega C}\right) \\ &= \dfrac{1}{2}\left(\Omega D^2-\Omega C^2\right) \\ &= 0 \end{align*}$$

      En effet, $C$ et $D$ sont sur la sphère de centre $\Omega$, donc $\Omega C=\Omega D$. Le plan passant par $I$ et orthogonal à $(CD)$ a pour vecteur normal $\overrightarrow{CD}$ : **le point $N$ est dans ce plan**.

   c. Les quatre sommets jouent le même rôle dans la définition de $N$, et ils sont tous à la même distance de $\Omega$. Le calcul des questions a) et b) reste donc valable quand on remplace $[AB]$ par une autre arête et $[CD]$ par l'arête opposée. **Le point $N$ est commun aux six plans.**

   d. Avec $\Omega(2\,;4\,;2)$, on obtient :

      $$\overrightarrow{\Omega A}\begin{pmatrix}-2\\-4\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega B}\begin{pmatrix}2\\-4\\-2\end{pmatrix}$$

      $$\overrightarrow{\Omega C}\begin{pmatrix}4\\2\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega D}\begin{pmatrix}-2\\-2\\4\end{pmatrix}$$

      La somme de ces vecteurs a pour coordonnées $2$, $-8$ et $-2$, donc $\overrightarrow{\Omega N}\begin{pmatrix}1\\-4\\-1\end{pmatrix}$ et **$N(3\,;0\,;1)$**.

      Le milieu de $[AB]$ est $I(2\,;0\,;0)$, donc $\overrightarrow{IN}\begin{pmatrix}1\\0\\1\end{pmatrix}$. On a aussi $\overrightarrow{CD}\begin{pmatrix}-6\\-4\\6\end{pmatrix}$. Le produit scalaire vaut :

      $$1\times(-6)+0\times(-4)+1\times6=0$$

      **Le point $N$ est bien dans le plan passant par $I$ et orthogonal à $(CD)$.**
