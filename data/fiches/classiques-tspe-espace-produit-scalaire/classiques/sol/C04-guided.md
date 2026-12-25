Dans ce repère, tout se calcule avec des distances et des produits scalaires.

1.
   a. On a $\overrightarrow{AB}\begin{pmatrix}-1\\1\\0\end{pmatrix}$, $\overrightarrow{AC}\begin{pmatrix}-1\\0\\1\end{pmatrix}$ et $\overrightarrow{BC}\begin{pmatrix}0\\-1\\1\end{pmatrix}$. Donc $AB=AC=BC=\sqrt{2}$.

      Une arête joint deux sommets situés sur deux axes différents. Son vecteur a donc deux coordonnées égales à ~1~ ou ~-1~, et une coordonnée nulle. **Les douze arêtes ont pour longueur $\sqrt{2}$.**
   b. Chaque face a trois côtés de même longueur : **les huit faces sont des triangles équilatéraux de côté $\sqrt{2}$**. La hauteur d'une face est $\sqrt{2}\times\dfrac{\sqrt{3}}{2}=\dfrac{\sqrt{6}}{2}$, donc son aire est :

      $$\dfrac{1}{2}\times\sqrt{2}\times\dfrac{\sqrt{6}}{2}=\dfrac{\sqrt{12}}{4}=\dfrac{\sqrt{3}}{2}$$

      **L'aire totale est $8\times\dfrac{\sqrt{3}}{2}=4\sqrt{3}$.**

2. Les quatre côtés de $ABA'B'$ mesurent $\sqrt{2}$, et ses diagonales $[AA']$ et $[BB']$ se coupent en leur milieu ~O~ : c'est un losange. De plus, $AA'=BB'=2$. **Un losange dont les diagonales ont la même longueur est un carré.** Son aire est $(\sqrt{2})^2=2$.

   L'octaèdre est formé de deux pyramides de base $ABA'B'$, de sommets ~C~ et $C'$. Le vecteur $\overrightarrow{OC}$ est orthogonal à $\overrightarrow{OA}$ et à $\overrightarrow{OB}$, donc au plan de la base : chaque hauteur mesure ~OC=1~. Le volume est donc :

   $$2\times\dfrac{1}{3}\times2\times1=\dfrac{4}{3}$$

   Le volume du cube est $2^3=8$. **L'octaèdre a pour volume $\dfrac{4}{3}$ : il occupe $\dfrac{1}{6}$ du cube.**

3.
   a. $\overrightarrow{OS}\begin{pmatrix}1\\1\\1\end{pmatrix}$, donc :

      $$\begin{align*} \overrightarrow{OS}\cdot\overrightarrow{AB} &= -1+1=0 \\ \overrightarrow{OS}\cdot\overrightarrow{AC} &= -1+1=0 \end{align*}$$

      Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires et dirigent le plan $(ABC)$. **Donc $\overrightarrow{OS}$ est normal à ce plan.**

      D'une part, $\overrightarrow{OT}=\dfrac{1}{3}\overrightarrow{OS}$, donc $(OT)$ est orthogonale au plan $(ABC)$. D'autre part, $3\overrightarrow{AT}\begin{pmatrix}-2\\1\\1\end{pmatrix}$, donc $\overrightarrow{AT}\cdot\overrightarrow{OS}=0$ et ~T~ est dans le plan $(ABC)$. **Le point ~T~ est le projeté orthogonal de ~O~ sur $(ABC)$.**
   b. La distance de ~O~ au plan $(ABC)$ est :

      $$OT=\sqrt{\dfrac{1}{9}+\dfrac{1}{9}+\dfrac{1}{9}}=\dfrac{\sqrt{3}}{3}$$

      Les points $A'$, $B'$ et $C'$ sont les symétriques de ~A~, ~B~ et ~C~ par rapport à ~O~. Donc $\overrightarrow{A'B'}=-\overrightarrow{AB}$ et $\overrightarrow{A'C'}=-\overrightarrow{AC}$ : **les plans $(ABC)$ et $(A'B'C')$ sont parallèles**.

      Le projeté orthogonal de ~O~ sur $(A'B'C')$ est le symétrique de ~T~, noté $T'$. La droite $(TT')$ est orthogonale aux deux plans, et ~O~ est le milieu de $[TT']$. **La distance entre les deux plans est $TT'=2\,OT=\dfrac{2\sqrt{3}}{3}$.**

      On peut contrôler le volume : l'octaèdre est formé de huit pyramides de sommet ~O~, dont les bases sont les faces, et $8\times\dfrac{1}{3}\times\dfrac{\sqrt{3}}{2}\times\dfrac{\sqrt{3}}{3}=\dfrac{4}{3}$.

4. $I\left(\dfrac{1}{2}\,;\dfrac{1}{2}\,;0\right)$. Le triangle ~ABC~ est équilatéral, donc sa médiane $(IC)$ est aussi une hauteur : elle est perpendiculaire à $(AB)$. Il en est de même de $(IC')$ dans le triangle équilatéral $ABC'$. **L'angle entre les deux faces est donc $\widehat{CIC'}$.**

   Avec $\overrightarrow{IC}\begin{pmatrix}-0.5\\-0.5\\1\end{pmatrix}$ et $\overrightarrow{IC'}\begin{pmatrix}-0.5\\-0.5\\-1\end{pmatrix}$, on obtient :

   $$\begin{align*} \overrightarrow{IC}\cdot\overrightarrow{IC'} &= \dfrac{1}{4}+\dfrac{1}{4}-1=-\dfrac{1}{2} \\ IC^2 &= IC'^2=\dfrac{1}{4}+\dfrac{1}{4}+1=\dfrac{3}{2} \end{align*}$$

   Le cosinus de cet angle est donc $-\dfrac{1}{2}\times\dfrac{2}{3}=-\dfrac{1}{3}$. **L'angle entre les deux faces est environ $109.47°$.**

5.
   a. Les vecteurs des six arêtes sont :

      $$\overrightarrow{SU}\begin{pmatrix}0\\-2\\-2\end{pmatrix},\ \overrightarrow{SV}\begin{pmatrix}-2\\0\\-2\end{pmatrix},\ \overrightarrow{SW}\begin{pmatrix}-2\\-2\\0\end{pmatrix}$$

      $$\overrightarrow{UV}\begin{pmatrix}-2\\2\\0\end{pmatrix},\ \overrightarrow{UW}\begin{pmatrix}-2\\0\\2\end{pmatrix},\ \overrightarrow{VW}\begin{pmatrix}0\\-2\\2\end{pmatrix}$$

      Leur norme est $\sqrt{4+4}=2\sqrt{2}$. **Le tétraèdre ~SUVW~ est régulier, d'arête $2\sqrt{2}$.**

      Le milieu de $[SU]$ est $\left(\dfrac{1+1}{2}\,;\dfrac{1-1}{2}\,;\dfrac{1-1}{2}\right)$, c'est-à-dire ~A~. De même, les milieux de $[SV]$, $[SW]$, $[UV]$, $[UW]$ et $[VW]$ sont ~B~, ~C~, $C'$, $B'$ et $A'$. **Ce sont bien les six sommets de l'octaèdre.**
   b. Chaque coin retiré au cube est une pyramide dont trois arêtes de longueur ~2~ sont deux à deux perpendiculaires. Son volume est $\dfrac{1}{3}\times\dfrac{2\times2}{2}\times2=\dfrac{4}{3}$. **Le volume de ~SUVW~ est $8-4\times\dfrac{4}{3}=\dfrac{8}{3}$.**

      Le tétraèdre ~SABC~ est une réduction de ~SUVW~ de rapport $\dfrac{1}{2}$, car ~A~, ~B~ et ~C~ sont les milieux de $[SU]$, $[SV]$ et $[SW]$. Son volume est donc $\left(\dfrac{1}{2}\right)^3\times\dfrac{8}{3}=\dfrac{1}{3}$. Il en est de même des trois autres coins. Il reste :

      $$\dfrac{8}{3}-4\times\dfrac{1}{3}=\dfrac{4}{3}$$

      **On retrouve le volume de l'octaèdre.**
   c. Les triangles ~SUV~ et ~SUW~ sont équilatéraux, donc leurs médianes $(AV)$ et $(AW)$ sont perpendiculaires à $(SU)$ : **$\widehat{VAW}$ est l'angle entre ces deux faces**.

      Avec $\overrightarrow{AV}\begin{pmatrix}-2\\1\\-1\end{pmatrix}$ et $\overrightarrow{AW}\begin{pmatrix}-2\\-1\\1\end{pmatrix}$, on obtient :

      $$\begin{align*} \overrightarrow{AV}\cdot\overrightarrow{AW} &= 4-1-1=2 \\ AV^2 &= AW^2=6 \end{align*}$$

      **Le cosinus de cet angle est donc $\dfrac{2}{6}=\dfrac{1}{3}$**, et l'angle est environ $70.53°$.

      Les cosinus $\dfrac{1}{3}$ et $-\dfrac{1}{3}$ sont opposés, donc **la somme des deux angles est exactement $180°$**. Si on pose côte à côte un octaèdre et un tétraèdre réguliers de même arête, deux de leurs faces sont dans le prolongement l'une de l'autre.

6.
   a. Deux sommets voisins de ce cube ne diffèrent que par le signe d'une coordonnée. **Son arête mesure donc $\dfrac{1}{3}-\left(-\dfrac{1}{3}\right)=\dfrac{2}{3}$.** Son volume est $\left(\dfrac{2}{3}\right)^3=\dfrac{8}{27}$, et le cube de départ a pour volume ~8~ : **il en occupe $\dfrac{1}{27}$**.
   b. À chaque étape, l'arête est divisée par ~3~, donc le volume est divisé par ~27~. **Après ~n~ étapes, le volume du cube est $\dfrac{8}{27^n}$.** C'est une suite géométrique de raison $\dfrac{1}{27}$, comprise entre ~0~ et ~1~ : **le volume tend vers ~0~**.
