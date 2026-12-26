Un point est à égale distance de quatre points quand il est dans trois plans médiateurs : on coupe les deux premiers, puis on coupe la droite obtenue par le troisième.

1. **Le plan médiateur.** $I$ est le milieu de $[AB]$, donc $\overrightarrow{MA}+\overrightarrow{MB}=2\,\overrightarrow{MI}$. Ainsi :

   $$\begin{align*} MB^2-MA^2 &= \left(\overrightarrow{MB}-\overrightarrow{MA}\right)\cdot\left(\overrightarrow{MB}+\overrightarrow{MA}\right) \\ &= \overrightarrow{AB}\cdot\left(2\,\overrightarrow{MI}\right) \\ &= -2\,\overrightarrow{IM}\cdot\overrightarrow{AB} \end{align*}$$

   Des distances sont positives, donc $MA=MB$ équivaut à $\overrightarrow{IM}\cdot\overrightarrow{AB}=0$ : **le point $M$ est dans le plan médiateur de $[AB]$**.

   **Deux plans.** Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont normaux aux plans médiateurs de $[AB]$ et de $[AC]$. Ils ne sont pas colinéaires, car $A$, $B$ et $C$ ne sont pas alignés. Les deux plans ne sont donc pas parallèles : ils se coupent selon une droite $\Delta$. C'est l'ensemble des points à égale distance de $A$, $B$ et $C$.

   Soit $\vec{d}$ un vecteur directeur de $\Delta$. La droite $\Delta$ est contenue dans les deux plans, donc $\vec{d}\cdot\overrightarrow{AB}=0$ et $\vec{d}\cdot\overrightarrow{AC}=0$. Comme $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont deux vecteurs non colinéaires du plan $(ABC)$, le vecteur $\vec{d}$ est normal à ce plan.

   **Le troisième plan.** Si $\Delta$ était parallèle au plan médiateur de $[AD]$, ou contenue dans ce plan, $\vec{d}$ serait orthogonal à son vecteur normal $\overrightarrow{AD}$. On aurait $\overrightarrow{AD}\cdot\vec{d}=0$, donc $D$ serait dans le plan $(ABC)$ : c'est impossible. La droite $\Delta$ coupe donc le plan médiateur de $[AD]$ en un seul point $\Omega$, qui est le seul point à égale distance de $A$, $B$, $C$ et $D$.

   **Conclusion.** La sphère de centre $\Omega$ et de rayon $\Omega A$ passe par les quatre points. Réciproquement, le centre d'une sphère passant par ces points est à égale distance des quatre : c'est $\Omega$, et le rayon est $\Omega A$. **Une seule sphère passe par $A$, $B$, $C$ et $D$.**

2. **L'équivalence.** Comme $\overrightarrow{IM}=\overrightarrow{AM}-\dfrac{1}{2}\overrightarrow{AB}$ :

   $$\overrightarrow{IM}\cdot\overrightarrow{AB}=\overrightarrow{AM}\cdot\overrightarrow{AB}-\dfrac{AB^2}{2}$$

   Donc $MA=MB$ équivaut à $\overrightarrow{AM}\cdot\overrightarrow{AB}=\dfrac{AB^2}{2}$. On a le même résultat avec $C$ ou $D$ à la place de $B$.

   **Le centre.** On a $\overrightarrow{AB}\begin{pmatrix}4\\0\\0\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}6\\6\\0\end{pmatrix}$ et $\overrightarrow{AD}\begin{pmatrix}0\\2\\6\end{pmatrix}$, donc $AB^2=16$, $AC^2=72$ et $AD^2=40$. Les coordonnées de $\Omega(x\,;y\,;z)$ vérifient :

   $$\begin{align*} 4x &= 8 \\ 6x+6y &= 36 \\ 2y+6z &= 20 \end{align*}$$

   On trouve $x=2$, puis $y=6-2=4$, puis $z=\dfrac{20-8}{6}=2$. **Le centre est $\Omega(2\,;4\,;2)$.**

   **Le rayon.** Comme $A$ est l'origine du repère :

   $$\begin{align*} \Omega A &= \sqrt{2^2+4^2+2^2} \\ &= \sqrt{24}=2\sqrt{6} \end{align*}$$

   **Le rayon est $2\sqrt{6}\approx4.90$.**

3. **Dans un cube.** Dans un repère orthonormé, on considère le cube d'arête $c$ dont les sommets ont pour coordonnées $0$ ou $c$. On choisit $A(0\,;0\,;0)$, $B(c\,;c\,;0)$, $C(c\,;0\,;c)$ et $D(0\,;c\,;c)$. Alors :

   $$\overrightarrow{AB}\begin{pmatrix}c\\c\\0\end{pmatrix}\,,\ \overrightarrow{AC}\begin{pmatrix}c\\0\\c\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}0\\c\\c\end{pmatrix}$$

   $$\overrightarrow{BC}\begin{pmatrix}0\\-c\\c\end{pmatrix}\,,\ \overrightarrow{BD}\begin{pmatrix}-c\\0\\c\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}-c\\c\\0\end{pmatrix}$$

   Les six arêtes ont pour longueur $\sqrt{c^2+c^2}=c\sqrt{2}$.

   Le vecteur $\vec{n}\begin{pmatrix}1\\-1\\-1\end{pmatrix}$ est orthogonal à $\overrightarrow{AB}$ et à $\overrightarrow{AC}$, qui ne sont pas colinéaires : il est normal au plan $(ABC)$. Or $\vec{n}\cdot\overrightarrow{AD}=-2c\neq0$, donc $D$ n'est pas dans ce plan. Ainsi, $ABCD$ est un tétraèdre régulier, d'arête $a=c\sqrt{2}$.

   **La sphère.** Soit $\Omega$ le point de coordonnées $\dfrac{c}{2}$, $\dfrac{c}{2}$ et $\dfrac{c}{2}$. Pour chaque sommet $M$ du cube, les coordonnées de $\overrightarrow{\Omega M}$ sont égales à $\dfrac{c}{2}$ ou à $-\dfrac{c}{2}$, donc $\Omega M=\sqrt{\dfrac{3c^2}{4}}=\dfrac{c\sqrt{3}}{2}$. La sphère de centre $\Omega$ et de rayon $\dfrac{c\sqrt{3}}{2}$ passe par $A$, $B$, $C$ et $D$ : c'est la sphère circonscrite, d'après la question 1). Avec $c=\dfrac{a}{\sqrt{2}}$ :

   $$\begin{align*} \dfrac{c\sqrt{3}}{2} &= \dfrac{a\sqrt{3}}{2\sqrt{2}} \\ &= \dfrac{a\sqrt{3}\times\sqrt{2}}{4} \\ &= \dfrac{a\sqrt{6}}{4} \end{align*}$$

   Deux tétraèdres réguliers de même arête sont superposables : le résultat est vrai pour tous. **Le rayon est $\dfrac{a\sqrt{6}}{4}$.**

4. **Une arête.** Soit $I$ le milieu de $[AB]$. On a $\overrightarrow{\Omega I}=\dfrac{1}{2}\left(\overrightarrow{\Omega A}+\overrightarrow{\Omega B}\right)$, donc :

   $$\begin{align*} \overrightarrow{IN} &= \overrightarrow{\Omega N}-\overrightarrow{\Omega I} \\ &= \dfrac{1}{2}\left(\overrightarrow{\Omega C}+\overrightarrow{\Omega D}\right) \end{align*}$$

   L'arête opposée à $[AB]$ est $[CD]$, et $\overrightarrow{CD}=\overrightarrow{\Omega D}-\overrightarrow{\Omega C}$ :

   $$\begin{align*} \overrightarrow{IN}\cdot\overrightarrow{CD} &= \dfrac{1}{2}\left(\overrightarrow{\Omega D}+\overrightarrow{\Omega C}\right)\cdot\left(\overrightarrow{\Omega D}-\overrightarrow{\Omega C}\right) \\ &= \dfrac{1}{2}\left(\Omega D^2-\Omega C^2\right) \\ &= 0 \end{align*}$$

   En effet, $\Omega C=\Omega D$, car $C$ et $D$ sont sur la sphère circonscrite. Donc $N$ est dans le plan passant par $I$ et de vecteur normal $\overrightarrow{CD}$ : c'est le plan associé à $[AB]$.

   **Les six arêtes.** Les quatre sommets jouent le même rôle dans la définition de $N$, et ils sont tous à la même distance de $\Omega$. Le même calcul est donc valable pour chaque arête et son arête opposée. **Le point $N$ est dans les six plans.**

   **L'exemple.** Avec $\Omega(2\,;4\,;2)$ :

   $$\overrightarrow{\Omega A}\begin{pmatrix}-2\\-4\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega B}\begin{pmatrix}2\\-4\\-2\end{pmatrix}$$

   $$\overrightarrow{\Omega C}\begin{pmatrix}4\\2\\-2\end{pmatrix}\,,\ \overrightarrow{\Omega D}\begin{pmatrix}-2\\-2\\4\end{pmatrix}$$

   La somme de ces vecteurs a pour coordonnées $2$, $-8$ et $-2$, donc $\overrightarrow{\Omega N}\begin{pmatrix}1\\-4\\-1\end{pmatrix}$ et **$N(3\,;0\,;1)$**.

   Le milieu de $[AB]$ est $I(2\,;0\,;0)$, donc $\overrightarrow{IN}\begin{pmatrix}1\\0\\1\end{pmatrix}$. Avec $\overrightarrow{CD}\begin{pmatrix}-6\\-4\\6\end{pmatrix}$, le produit scalaire vaut :

   $$1\times(-6)+0\times(-4)+1\times6=0$$

   **Le point $N$ est bien dans le plan passant par $I$ et orthogonal à $(CD)$.**
