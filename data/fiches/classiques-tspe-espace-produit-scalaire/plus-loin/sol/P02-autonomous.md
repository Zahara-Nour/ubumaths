Autour d'un sommet, les angles des faces ne peuvent pas être trop grands : cette contrainte ne laisse que cinq possibilités. Le produit scalaire permet ensuite de contrôler l'une d'elles, l'icosaèdre.

1. **L'angle d'une face.** Les diagonales issues d'un sommet découpent un polygone convexe à $p$ côtés en $p-2$ triangles. La somme de ses angles est donc $180^\circ\times(p-2)$. Dans un polygone régulier, les $p$ angles sont égaux : **chacun mesure $\dfrac{180^\circ\times(p-2)}{p}$**.

   **L'inégalité.** Autour d'un sommet, il y a $q$ angles de cette mesure, et leur somme est strictement inférieure à $360^\circ$ :

   $$q\times\dfrac{180(p-2)}{p}<360$$

   On divise par $180$ et on multiplie par $p$, qui sont positifs : $q(p-2)<2p$, donc $pq-2p-2q<0$. On ajoute $4$ aux deux membres. Comme $pq-2p-2q+4=(p-2)(q-2)$, on obtient :

   $$(p-2)(q-2)<4$$

   **Les couples.** Les nombres $p-2$ et $q-2$ sont des entiers supérieurs ou égaux à $1$, et leur produit vaut $1$, $2$ ou $3$. Les produits possibles sont $1\times1$, $1\times2$, $1\times3$, $2\times1$ et $3\times1$. En ajoutant $2$ à chaque facteur, on trouve **cinq couples** :

   $$(3\,;3)\,,\ (3\,;4)\,,\ (3\,;5)\,,\ (4\,;3)\,,\ (5\,;3)$$

2. **Compter de deux façons.** Les $F$ faces ont chacune $p$ côtés, et chaque arête est un côté de deux faces : $pF=2E$. Autour de chacun des $S$ sommets, il y a autant d'arêtes que de faces, c'est-à-dire $q$, et chaque arête a deux extrémités : $qS=2E$. Donc **$F=\dfrac{2E}{p}$ et $S=\dfrac{2E}{q}$**.

   **Les arêtes.** On remplace dans la formule d'Euler, puis on multiplie par $pq$ :

   $$\begin{align*} \dfrac{2E}{q}-E+\dfrac{2E}{p} &= 2 \\ E(2p+2q-pq) &= 2pq \end{align*}$$

   Or $2p+2q-pq=4-(p-2)(q-2)$, qui est strictement positif d'après la question 1). Donc :

   $$E=\dfrac{2pq}{4-(p-2)(q-2)}$$

   Par exemple, pour $(3\,;5)$ : $E=\dfrac{2\times3\times5}{4-1\times3}=30$, puis $S=\dfrac{2\times30}{5}=12$ et $F=\dfrac{2\times30}{3}=20$.

   | $(p\,;q)$ | $S$ | $E$ | $F$ | Solide |
   | --- | --- | --- | --- | --- |
   | $(3\,;3)$ | $4$ | $6$ | $4$ | tétraèdre |
   | $(3\,;4)$ | $6$ | $12$ | $8$ | octaèdre |
   | $(3\,;5)$ | $12$ | $30$ | $20$ | icosaèdre |
   | $(4\,;3)$ | $8$ | $12$ | $6$ | cube |
   | $(5\,;3)$ | $20$ | $30$ | $12$ | dodécaèdre |

   Quand on échange $p$ et $q$, les nombres $S$ et $F$ s'échangent aussi.

3. **Le nombre d'or.** On développe le carré :

   $$\begin{align*} \phi^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ &= \phi+1 \end{align*}$$

   **Les triangles.** On a $\overrightarrow{AB}\begin{pmatrix}0\\-2\\0\end{pmatrix}$ et $\overrightarrow{DG}\begin{pmatrix}-2\\0\\0\end{pmatrix}$, donc $AB=DG=2$. De plus :

   $$\overrightarrow{AC}\begin{pmatrix}\phi\\-1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}1\\\phi-1\\-\phi\end{pmatrix}$$

   $$\overrightarrow{BC}\begin{pmatrix}\phi\\1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}1-\phi\\\phi\\-1\end{pmatrix}$$

   Pour ces quatre vecteurs, les carrés des coordonnées sont, dans un certain ordre, $\phi^2$, $1$ et $(\phi-1)^2$. Leur somme est :

   $$\begin{align*} \phi^2+1+(\phi-1)^2 &= 2\phi^2-2\phi+2 \\ &= 2(\phi+1)-2\phi+2 \\ &= 4 \end{align*}$$

   Donc $AC=AD=BC=CD=2$.

   Les points $C$ et $H$ ont des abscisses opposées et les mêmes autres coordonnées. Il en est de même pour $D$ et $G$, et l'abscisse de $A$ et de $B$ est nulle. Changer le signe de toutes les abscisses ne change pas les distances, donc $AH=AC$, $AG=AD$, $GH=DC$ et $HB=CB$. Ces quatre longueurs sont égales à $2$.

   Les triangles $ABC$, $ACD$, $ADG$, $AGH$ et $AHB$ ont tous leurs côtés de longueur $2$ : **cinq triangles équilatéraux superposables se rejoignent en $A$**.

   **Le plan.** On calcule avec $\overrightarrow{OA}\begin{pmatrix}0\\1\\\phi\end{pmatrix}$. Pour $B$ :

   $$\overrightarrow{OB}\cdot\overrightarrow{OA}=-1+\phi^2=\phi$$

   Pour $C$ et $H$, on obtient $1\times\phi=\phi$. Pour $D$ et $G$, on obtient $\phi\times1=\phi$. Soit $M$ l'un des points $C$, $D$, $G$ et $H$. Alors :

   $$\begin{align*} \overrightarrow{BM}\cdot\overrightarrow{OA} &= \overrightarrow{OM}\cdot\overrightarrow{OA}-\overrightarrow{OB}\cdot\overrightarrow{OA} \\ &= \phi-\phi=0 \end{align*}$$

   **Les cinq points sont donc dans le plan passant par $B$ et de vecteur normal $\overrightarrow{OA}$.** Ils y forment un pentagone dont les cinq côtés mesurent $2$.

   On admet qu'il en est de même aux onze autres sommets et que le polyèdre est convexe. C'est donc un polyèdre régulier, avec $p=3$ et $q=5$ : **l'icosaèdre existe**.

4. **L'angle à calculer.** Les triangles $ABC$ et $ABH$ sont équilatéraux, et $I$ est le milieu de leur côté commun $[AB]$. Une médiane d'un triangle équilatéral est aussi une hauteur : $(IC)$ et $(IH)$ sont perpendiculaires à $(AB)$. L'angle entre les deux faces est donc l'angle $CIH$.

   **Les vecteurs.** On a $I(0\,;0\,;\phi)$, donc :

   $$\overrightarrow{IC}\begin{pmatrix}\phi\\0\\1-\phi\end{pmatrix}\,,\ \overrightarrow{IH}\begin{pmatrix}-\phi\\0\\1-\phi\end{pmatrix}$$

   $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IH} &= -\phi^2+(1-\phi)^2 \\ &= 1-2\phi \\ &= -\sqrt{5} \end{align*}$$

   $$\begin{align*} IC^2 &= \phi^2+(1-\phi)^2 \\ &= 2(\phi+1)-2\phi+1 \\ &= 3 \end{align*}$$

   Le même calcul donne $IH^2=3$.

   **L'angle.** Soit $t$ la mesure de l'angle $CIH$. On en déduit :

   $$\begin{align*} \cos(t) &= \dfrac{\overrightarrow{IC}\cdot\overrightarrow{IH}}{IC\times IH} \\ &= -\dfrac{\sqrt{5}}{3} \end{align*}$$

   **L'angle entre les deux faces est d'environ $138.19^\circ$.**
