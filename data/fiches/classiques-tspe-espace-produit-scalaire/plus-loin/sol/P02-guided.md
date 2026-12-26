Autour d'un sommet, les angles des faces ne peuvent pas être trop grands : cette contrainte ne laisse que cinq possibilités. Le produit scalaire permet ensuite de contrôler l'une d'elles, l'icosaèdre.

1.
   a. On trace toutes les diagonales issues d'un sommet du polygone. Elles le découpent en $p-2$ triangles : un pour chaque côté, sauf les deux côtés issus de ce sommet. La somme des angles de chaque triangle est $180^\circ$, donc la somme des angles du polygone est $180^\circ\times(p-2)$.

      Dans un polygone régulier, les $p$ angles sont égaux. **Chacun mesure $\dfrac{180^\circ\times(p-2)}{p}$.**

   b. On obtient $60^\circ$ pour $p=3$, $90^\circ$ pour $p=4$, $\dfrac{540^\circ}{5}=108^\circ$ pour $p=5$ et $\dfrac{720^\circ}{6}=120^\circ$ pour $p=6$.

2.
   a. Autour d'un sommet, il y a $q$ angles égaux à $\dfrac{180^\circ\times(p-2)}{p}$. Leur somme est strictement inférieure à $360^\circ$ :

      $$q\times\dfrac{180(p-2)}{p}<360$$

      On divise par $180$, qui est positif : **$\dfrac{q(p-2)}{p}<2$**.

   b. On multiplie par $p$, qui est positif : $q(p-2)<2p$, c'est-à-dire $pq-2q-2p<0$. Or :

      $$(p-2)(q-2)=pq-2p-2q+4$$

      En ajoutant $4$ aux deux membres de l'inégalité, on obtient **$(p-2)(q-2)<4$**.

   c. Les nombres $p-2$ et $q-2$ sont des entiers supérieurs ou égaux à $1$, et leur produit vaut $1$, $2$ ou $3$. Les produits possibles sont $1\times1$, $1\times2$, $1\times3$, $2\times1$ et $3\times1$. En ajoutant $2$ à chaque facteur, on trouve **cinq couples** :

      $$(3\,;3)\,,\ (3\,;4)\,,\ (3\,;5)\,,\ (4\,;3)\,,\ (5\,;3)$$

3.
   a. Le cube a $8$ sommets, $12$ arêtes et $6$ faces : $8-12+6=2$. **La formule est vérifiée.**

   b. **Les côtés des faces.** Il y a $F$ faces, et chacune a $p$ côtés : cela fait $pF$ côtés. Mais chaque arête est un côté de deux faces, donc on l'a comptée deux fois. Ainsi, **$pF=2E$**.

      **Les extrémités des arêtes.** Autour d'un sommet, il y a autant d'arêtes que de faces, c'est-à-dire $q$ : cela fait $qS$ extrémités. Mais chaque arête a deux extrémités, donc **$qS=2E$**.

   c. On remplace $S$ par $\dfrac{2E}{q}$ et $F$ par $\dfrac{2E}{p}$ dans la formule d'Euler, puis on multiplie par $pq$ :

      $$\begin{align*} \dfrac{2E}{q}-E+\dfrac{2E}{p} &= 2 \\ 2pE-pqE+2qE &= 2pq \\ E(2p+2q-pq) &= 2pq \end{align*}$$

      Or $4-(p-2)(q-2)=2p+2q-pq$, et ce nombre est strictement positif d'après la question 2) b). On peut diviser : **$E=\dfrac{2pq}{4-(p-2)(q-2)}$**.

   d. Par exemple, pour $(3\,;5)$ : $E=\dfrac{2\times3\times5}{4-1\times3}=30$, puis $S=\dfrac{2\times30}{5}=12$ et $F=\dfrac{2\times30}{3}=20$.

      | $(p\,;q)$ | $S$ | $E$ | $F$ | Solide |
      | --- | --- | --- | --- | --- |
      | $(3\,;3)$ | $4$ | $6$ | $4$ | tétraèdre |
      | $(3\,;4)$ | $6$ | $12$ | $8$ | octaèdre |
      | $(3\,;5)$ | $12$ | $30$ | $20$ | icosaèdre |
      | $(4\,;3)$ | $8$ | $12$ | $6$ | cube |
      | $(5\,;3)$ | $20$ | $30$ | $12$ | dodécaèdre |

   e. L'expression de $E$ ne change pas quand on échange $p$ et $q$. Comme $S=\dfrac{2E}{q}$ et $F=\dfrac{2E}{p}$, **les nombres $S$ et $F$ s'échangent**. Le cube et l'octaèdre vont ainsi par deux, comme le dodécaèdre et l'icosaèdre. Le tétraèdre est son propre partenaire.

4.
   a. On développe le carré :

      $$\begin{align*} \phi^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ &= \dfrac{1+\sqrt{5}}{2}+1 \end{align*}$$

      **Donc $\phi^2=\phi+1$.** Les coordonnées de chacun des douze points sont, dans un certain ordre et au signe près, $0$, $1$ et $\phi$. Sa distance à $O$ est donc $\sqrt{0+1+\phi^2}=\sqrt{\phi+2}$. **Les douze points sont à la distance $\sqrt{\phi+2}$ de $O$.**

   b. On a $\overrightarrow{AB}\begin{pmatrix}0\\-2\\0\end{pmatrix}$, donc $AB=2$. De plus :

      $$\overrightarrow{AC}\begin{pmatrix}\phi\\-1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{AD}\begin{pmatrix}1\\\phi-1\\-\phi\end{pmatrix}$$

      $$\overrightarrow{BC}\begin{pmatrix}\phi\\1\\1-\phi\end{pmatrix}\,,\ \overrightarrow{CD}\begin{pmatrix}1-\phi\\\phi\\-1\end{pmatrix}$$

      Pour ces quatre vecteurs, les carrés des coordonnées sont, dans un certain ordre, $\phi^2$, $1$ et $(\phi-1)^2$. Leur somme est :

      $$\begin{align*} \phi^2+1+(\phi-1)^2 &= 2\phi^2-2\phi+2 \\ &= 2(\phi+1)-2\phi+2 \\ &= 4 \end{align*}$$

      Donc $AC=AD=BC=CD=2$. Enfin $\overrightarrow{DG}\begin{pmatrix}-2\\0\\0\end{pmatrix}$, donc $DG=2$. **Toutes ces longueurs sont égales à $2$.**

      Les points $C$ et $H$ ont des abscisses opposées et les mêmes autres coordonnées. Il en est de même pour $D$ et $G$, et l'abscisse de $A$ et de $B$ est nulle. Changer le signe de toutes les abscisses ne change pas les distances, donc $AH=AC$, $AG=AD$, $GH=DC$ et $HB=CB$. **Ainsi $AG=AH=2$ et $GH=HB=2$.**

   c. On calcule avec $\overrightarrow{OA}\begin{pmatrix}0\\1\\\phi\end{pmatrix}$. Pour $B$ :

      $$\overrightarrow{OB}\cdot\overrightarrow{OA}=-1+\phi^2=\phi$$

      Pour $C$ et $H$, on obtient $0+0+1\times\phi=\phi$. Pour $D$ et $G$, on obtient $0+\phi\times1+0=\phi$. **Les cinq produits scalaires sont égaux à $\phi$.**

      Soit $M$ l'un des points $C$, $D$, $G$ et $H$. Alors :

      $$\begin{align*} \overrightarrow{BM}\cdot\overrightarrow{OA} &= \overrightarrow{OM}\cdot\overrightarrow{OA}-\overrightarrow{OB}\cdot\overrightarrow{OA} \\ &= \phi-\phi=0 \end{align*}$$

      Donc $M$ est dans le plan passant par $B$ et de vecteur normal $\overrightarrow{OA}$. **Les points $B$, $C$, $D$, $G$ et $H$ sont dans ce plan.** Ils y forment un pentagone dont les cinq côtés mesurent $2$.

   d. D'après la question b), les triangles $ABC$, $ACD$, $ADG$, $AGH$ et $AHB$ ont tous leurs côtés de longueur $2$ : **cinq triangles équilatéraux superposables se rejoignent en $A$**.

      On admet qu'il en est de même aux onze autres sommets et que le polyèdre est convexe. C'est donc un polyèdre régulier, avec $p=3$ et $q=5$ : **l'icosaèdre existe**.

5.
   a. Les triangles $ABC$ et $ABH$ sont équilatéraux, et $I$ est le milieu de leur côté commun $[AB]$. Dans un triangle équilatéral, une médiane est aussi une hauteur : $(IC)$ et $(IH)$ sont perpendiculaires à $(AB)$. **L'angle entre les deux faces est donc l'angle $CIH$.**

   b. Le milieu de $[AB]$ est $I(0\,;0\,;\phi)$, donc :

      $$\overrightarrow{IC}\begin{pmatrix}\phi\\0\\1-\phi\end{pmatrix}\,,\ \overrightarrow{IH}\begin{pmatrix}-\phi\\0\\1-\phi\end{pmatrix}$$

      $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IH} &= -\phi^2+(1-\phi)^2 \\ &= 1-2\phi \\ &= 1-(1+\sqrt{5}) \\ &= -\sqrt{5} \end{align*}$$

      $$\begin{align*} IC^2 &= \phi^2+(1-\phi)^2 \\ &= 2\phi^2-2\phi+1 \\ &= 2(\phi+1)-2\phi+1 \\ &= 3 \end{align*}$$

      Le même calcul donne $IH^2=3$. **On a bien $\overrightarrow{IC}\cdot\overrightarrow{IH}=-\sqrt{5}$ et $IC^2=IH^2=3$.**

   c. Soit $t$ la mesure de l'angle $CIH$. On écrit le produit scalaire avec cet angle :

      $$\begin{align*} \cos(t) &= \dfrac{\overrightarrow{IC}\cdot\overrightarrow{IH}}{IC\times IH} \\ &= -\dfrac{\sqrt{5}}{3} \end{align*}$$

      La calculatrice donne $t\approx138.19^\circ$. **L'angle entre les deux faces est d'environ $138.19^\circ$.**

6. Chaque tétraèdre a $4$ faces, et les deux faces collées disparaissent : il reste **$6$ faces, qui sont des triangles équilatéraux superposables**.

   Les deux sommets qui n'appartiennent pas à la face commune sont entourés de $3$ faces. Chacun des trois autres sommets touche $2$ faces de chaque tétraèdre, donc il est entouré de $4$ faces. Le nombre de faces n'est pas le même autour de chaque sommet : **ce solide n'est pas un polyèdre régulier**.

   Des faces régulières et superposables ne suffisent donc pas. **La condition sur le nombre $q$ de faces autour de chaque sommet est nécessaire dans la définition.**
