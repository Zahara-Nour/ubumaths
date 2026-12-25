Dans ce repère, tout se calcule avec des distances et des produits scalaires.

1. Une arête joint deux sommets situés sur deux axes différents. Son vecteur a donc deux coordonnées égales à ~1~ ou ~-1~, et une coordonnée nulle, comme $\overrightarrow{AB}\begin{pmatrix}-1\\1\\0\end{pmatrix}$. Les douze arêtes ont pour longueur $\sqrt{2}$. **Les huit faces sont donc des triangles équilatéraux de côté $\sqrt{2}$, superposables.**

   La hauteur d'une face est $\sqrt{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{6}}{2}$, donc son aire est $\dfrac{1}{2}\times\sqrt{2}\times\dfrac{\sqrt{6}}{2}=\dfrac{\sqrt{3}}{2}$. **L'aire totale est $8\times\dfrac{\sqrt{3}}{2}=4\sqrt{3}$.**

   Le quadrilatère $ABA'B'$ a quatre côtés de longueur $\sqrt{2}$, et ses diagonales, de même longueur ~2~, se coupent en leur milieu ~O~ : c'est un carré, d'aire ~2~. L'octaèdre est formé de deux pyramides de base $ABA'B'$, de sommets ~C~ et $C'$. Le vecteur $\overrightarrow{OC}$ est orthogonal à $\overrightarrow{OA}$ et à $\overrightarrow{OB}$, donc au plan de la base, et $OC=OC'=1$. Le volume est donc :

   $$2\times\dfrac{1}{3}\times2\times1=\dfrac{4}{3}$$

   Le volume du cube est $2^3=8$. **L'octaèdre a pour volume $\dfrac{4}{3}$ : il occupe $\dfrac{1}{6}$ du cube.**

2. $I\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$. Dans le triangle équilatéral ~ABC~, la médiane $(IC)$ est aussi une hauteur : **elle est perpendiculaire à $(AB)$**. **Il en est de même de $(IC')$** dans le triangle équilatéral $ABC'$.

   Avec $\overrightarrow{IC}\begin{pmatrix}-0.5\\-0.5\\1\end{pmatrix}$ et $\overrightarrow{IC'}\begin{pmatrix}-0.5\\-0.5\\-1\end{pmatrix}$, on obtient :

   $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IC'} &= \dfrac{1}{4}+\dfrac{1}{4}-1=-\dfrac{1}{2} \\ IC^2 &= IC'^2=\dfrac{1}{4}+\dfrac{1}{4}+1=\dfrac{3}{2} \end{align*}$$

   Le cosinus de cet angle est donc $-\dfrac{1}{2}\times\dfrac{2}{3}=-\dfrac{1}{3}$. **L'angle entre les deux faces est environ $109.47°$.**

3.
   a. Le centre ~T~ du triangle ~ABC~ vérifie $\overrightarrow{TA}+\overrightarrow{TB}+\overrightarrow{TC}=\vec{0}$, donc $\overrightarrow{OT}=\dfrac{1}{3}(\overrightarrow{OA}+\overrightarrow{OB}+\overrightarrow{OC})$ et $T\left(\dfrac{1}{3}\,;\dfrac{1}{3}\,;\dfrac{1}{3}\right)$. On calcule, avec $\overrightarrow{AC}\begin{pmatrix}-1\\0\\1\end{pmatrix}$ :

      $$\begin{align*} \overrightarrow{OT}\cdot\overrightarrow{AB} &= -\dfrac{1}{3}+\dfrac{1}{3}=0 \\ \overrightarrow{OT}\cdot\overrightarrow{AC} &= -\dfrac{1}{3}+\dfrac{1}{3}=0 \end{align*}$$

      Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires et dirigent le plan $(ABC)$ : **$(OT)$ est orthogonale à ce plan**. Comme ~T~ est dans ce plan, c'est le projeté orthogonal de ~O~. **La distance de ~O~ au plan $(ABC)$ est $OT=\sqrt{\dfrac{3}{9}}=\dfrac{\sqrt{3}}{3}$.**
   b. Chaque face a un sommet sur chacun des trois axes. Le même calcul donne pour centres les huit points $\left(\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\,;\pm\dfrac{1}{3}\right)$. Ce sont les images des sommets du cube par la réduction de centre ~O~ et de rapport $\dfrac{1}{3}$ : **ce sont les sommets d'un cube, d'arête $\dfrac{2}{3}$**. Son volume est $\dfrac{8}{27}$ : **il occupe $\dfrac{1}{27}$ du cube de départ**.
   c. À chaque étape, le volume est divisé par ~27~. Après ~n~ étapes, le cube occupe la fraction $\dfrac{1}{27^n}$ du cube de départ. On veut $27^n>10^9$. Or $27^6=387\,420\,489$ et $27^7=10\,460\,353\,203$, et la suite $(27^n)$ est croissante. **Il faut au moins ~7~ étapes.**
