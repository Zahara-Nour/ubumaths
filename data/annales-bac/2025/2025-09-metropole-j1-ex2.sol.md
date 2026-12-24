**Partie A**

1. $ABCDEFGH$ est un cube, donc la droite $(FG)$ est orthogonale au plan $(ABF)$.

   Comme $\overrightarrow{BM}\,=\,\overrightarrow{AB}$, le point $M$ appartient à la droite $(AB)$, donc au plan $(ABF)$. La droite $(FM)$ est ainsi contenue dans le plan $(ABF)$.

   La droite $(FG)$ est donc orthogonale à $(FM)$. Ces deux droites se coupent en $F$, donc elles sont perpendiculaires.
2. On a $\overrightarrow{AM}\,=\,\overrightarrow{AB}+\overrightarrow{BM}\,=\,2\overrightarrow{AB}$. Dans le cube, $\overrightarrow{AB}\,=\,\overrightarrow{HG}$. Donc :

   $$\overrightarrow{AM}\,=\,2\overrightarrow{HG}$$

   Les vecteurs $\overrightarrow{AM}$ et $\overrightarrow{HG}$ sont colinéaires, donc les droites $(AM)$ et $(HG)$ sont parallèles. Deux droites parallèles sont contenues dans un même plan : les points $A$, $M$, $G$ et $H$ sont coplanaires.

**Partie B**

1. Dans ce repère, $B(1\,;\,0\,;\,0)$, $G(1\,;\,1\,;\,1)$ et $H(0\,;\,1\,;\,1)$. Comme $\overrightarrow{AM}\,=\,2\overrightarrow{AB}$, on a $M(2\,;\,0\,;\,0)$. Donc :

   - $\overrightarrow{GM}\,(1\,;\,-1\,;\,-1)$ ;
   - $\overrightarrow{AH}\,(0\,;\,1\,;\,1)$.

   La première coordonnée de $\overrightarrow{AH}$ est nulle, pas celle de $\overrightarrow{GM}$, et $\overrightarrow{AH}$ n'est pas nul. Ces deux vecteurs ne sont pas colinéaires.
2.
   1. La droite $(GM)$ passe par $G(1\,;\,1\,;\,1)$ et a pour vecteur directeur $\overrightarrow{GM}\,(1\,;\,-1\,;\,-1)$. Elle a donc pour représentation paramétrique :

      $$\begin{cases}x=1+t\\
      y=1-t\\
      z=1-t\end{cases}\quad\text{avec }t\in\mathbb{R}.$$
   2. Le point de coordonnées $(0\,;\,2\,;\,2)$ appartient à la droite $(GM)$ : on l'obtient avec $t=-1$, car $1+t=0$ et $1-t=2$. Il appartient aussi à la droite $(AH)$ : on l'obtient avec $k=2$.

      Les vecteurs $\overrightarrow{GM}$ et $\overrightarrow{AH}$ ne sont pas colinéaires, donc les deux droites ne sont pas confondues : elles ont au plus un point commun. Leur point d'intersection est donc $N(0\,;\,2\,;\,2)$.
3.
   1. On a $\overrightarrow{AM}\,(2\,;\,0\,;\,0)$ et $\overrightarrow{AN}\,(0\,;\,2\,;\,2)$. Le repère est orthonormé, donc :

      $$\overrightarrow{AM}\,\cdot\,\overrightarrow{AN}\,=\,2\times0+0\times2+0\times2=0$$

      Les vecteurs $\overrightarrow{AM}$ et $\overrightarrow{AN}$ sont orthogonaux : le triangle $AMN$ est rectangle en $A$.
   2. Les côtés de l'angle droit mesurent :

      $$\begin{array}{rcl}AM&=&\sqrt{2^2+0^2+0^2}=2\\
      AN&=&\sqrt{0^2+2^2+2^2}=\sqrt{8}=2\sqrt{2}\end{array}$$

      L'aire du triangle $AMN$ est donc, en unités d'aire :

      $$\dfrac{AM\times AN}{2}=\dfrac{2\times2\sqrt{2}}{2}=2\sqrt{2}.$$
4.
   1. $J$ est le centre du carré $BCGF$, donc le milieu de la diagonale $[BG]$. Avec $B(1\,;\,0\,;\,0)$ et $G(1\,;\,1\,;\,1)$, on obtient :

      $$J\left(1\,;\,\dfrac{1}{2}\,;\,\dfrac{1}{2}\right).$$
   2. On a $F(1\,;\,0\,;\,1)$, donc $\overrightarrow{FJ}\,\left(0\,;\,\dfrac{1}{2}\,;\,-\dfrac{1}{2}\right)$. On calcule d'une part :

      $$\overrightarrow{FJ}\,\cdot\,\overrightarrow{AM}\,=\,0\times2+\dfrac{1}{2}\times0-\dfrac{1}{2}\times0=0$$

      et d'autre part :

      $$\overrightarrow{FJ}\,\cdot\,\overrightarrow{AN}\,=\,0\times0+\dfrac{1}{2}\times2-\dfrac{1}{2}\times2=0$$

      Les vecteurs $\overrightarrow{AM}$ et $\overrightarrow{AN}$ sont orthogonaux et non nuls, donc non colinéaires : ils dirigent le plan $(AMN)$. Le vecteur $\overrightarrow{FJ}$ est non nul et orthogonal à ces deux vecteurs : c'est un vecteur normal au plan $(AMN)$.
   3. Le vecteur de coordonnées $(0\,;\,1\,;\,-1)$, égal à $2\overrightarrow{FJ}$, est aussi normal au plan $(AMN)$. Ce plan a donc une équation de la forme $y-z+d=0$. Il passe par $A(0\,;\,0\,;\,0)$, donc $d=0$. Le plan $(AMN)$ a pour équation :

      $$y-z=0$$

      Le point $J$ a deux dernières coordonnées égales à $\dfrac{1}{2}$, et $\dfrac{1}{2}-\dfrac{1}{2}=0$ : $J$ appartient au plan $(AMN)$.

      De plus, $\overrightarrow{FJ}$ est normal à ce plan, donc la droite $(FJ)$ est orthogonale au plan $(AMN)$. Le point $J$ est donc le projeté orthogonal de $F$ sur le plan $(AMN)$.
5. **Tétraèdre $AMNF$.** On prend pour base le triangle $AMN$, d'aire $2\sqrt{2}$. D'après la question **4**, la hauteur relative à cette base est $FJ$ :

   $$FJ=\sqrt{0^2+\left(\dfrac{1}{2}\right)^2+\left(-\dfrac{1}{2}\right)^2}=\sqrt{\dfrac{1}{2}}=\dfrac{\sqrt{2}}{2}$$

   Le volume du tétraèdre est donc :

   $$V_1=\dfrac{1}{3}\times2\sqrt{2}\times\dfrac{\sqrt{2}}{2}=\dfrac{2}{3}$$

   **Pyramide $BCGFM$.** On prend pour base le carré $BCGF$, de côté $1$ et d'aire $1$. La droite $(BM)$, qui est la droite $(AB)$, est orthogonale au plan $(BCG)$. La hauteur relative à cette base est donc $BM=AB=1$. Le volume de la pyramide est :

   $$V_2=\dfrac{1}{3}\times1\times1=\dfrac{1}{3}$$

   On a bien $V_1=2V_2$ : le volume du tétraèdre $AMNF$ est le double de celui de la pyramide $BCGFM$.
