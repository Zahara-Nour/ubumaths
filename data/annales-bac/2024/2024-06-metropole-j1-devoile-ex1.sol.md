1. $ABCDEFGH$ est un cube d'arête $4$, dont les arêtes issues de $A$ portent les axes du repère. On lit : $C(4\,;\,4\,;\,0)$, $F(4\,;\,0\,;\,4)$, $G(4\,;\,4\,;\,4)$ et $H(0\,;\,4\,;\,4)$.
2. Le point $I$ est le milieu de $[EF]$, avec $E(0\,;\,0\,;\,4)$ et $F(4\,;\,0\,;\,4)$, donc $I(2\,;\,0\,;\,4)$.

   La droite $(IC)$ passe par $I$ et a pour vecteur directeur $\overrightarrow{IC}\,(2\,;\,4\,;\,-4)$. Elle a donc pour représentation paramétrique :

   $$\begin{cases}x=2+2t\\
   y=4t\\
   z=4-4t\end{cases}\quad\text{où }t\in\mathbb{R}.$$
3.
   1. Le plan $\mathcal{P}$ est orthogonal à $(IC)$, donc $\overrightarrow{IC}\,(2\,;\,4\,;\,-4)$ est normal à ce plan. Le vecteur $\vec{n}\,=\dfrac{1}{2}\,\overrightarrow{IC}$, de coordonnées $(1\,;\,2\,;\,-2)$, l'est aussi. Le plan $\mathcal{P}$ a donc une équation de la forme :

      $$x+2y-2z+d=0$$

      Le point $G(4\,;\,4\,;\,4)$ appartient à $\mathcal{P}$, donc $4+8-8+d=0$, d'où $d=-4$. Une équation cartésienne de $\mathcal{P}$ est bien :

      $$x+2y-2z-4=0.$$
   2. Le point $J$ est le point de $(IC)$ dont les coordonnées vérifient l'équation de $\mathcal{P}$. On remplace $x$, $y$ et $z$ par leurs expressions en fonction de $t$ :

      $$(2+2t)+2\times4t-2(4-4t)-4=0$$

      On obtient $18t-10=0$, donc $t=\dfrac{5}{9}$. On reporte cette valeur dans la représentation paramétrique :

      $$x_J=2+\dfrac{10}{9}=\dfrac{28}{9}$$

      puis $y_J=\dfrac{20}{9}$ et $z_J=4-\dfrac{20}{9}=\dfrac{16}{9}$. Donc $J\left(\dfrac{28}{9}\,;\,\dfrac{20}{9}\,;\,\dfrac{16}{9}\right)$.

      Le point $J$ appartient à $\mathcal{P}$, et la droite $(CJ)$, qui est la droite $(IC)$, est orthogonale à $\mathcal{P}$. Donc $J$ est **le projeté orthogonal de $C$ sur le plan $\mathcal{P}$**.
   3. Avec les coordonnées de $K$, on calcule $0+2\times2-2\times0-4=0$. Donc $K$ appartient à $\mathcal{P}$.
   4. On vérifie que $B$ et $K$ appartiennent aux deux plans.

      **Dans le plan $\mathcal{P}$.** On vient de le voir pour $K$. Pour $B(4\,;\,0\,;\,0)$ : $4+0-0-4=0$, donc $B$ appartient à $\mathcal{P}$.

      **Dans le plan $(ABC)$.** Ce plan contient les points $A$, $B$ et $D$, dont la cote est nulle : il a pour équation $z=0$. Les points $B$ et $K$ ont une cote nulle, donc ils appartiennent à $(ABC)$.

      Les deux plans sont distincts, car $A(0\,;\,0\,;\,0)$ appartient à $(ABC)$ mais pas à $\mathcal{P}$ : $0+0-0-4\neq0$. Leur intersection est donc une droite. Elle passe par les points distincts $B$ et $K$ : c'est la droite $(BK)$.
4.
   1. On prend pour base le triangle $CBK$, dans le plan $(ABC)$. La droite $(CG)$ est orthogonale à ce plan, donc la hauteur est $CG=4$.

      Le point $K$ est sur $[AD]$, qui est parallèle à $(BC)$. Sa distance à la droite $(BC)$ est donc égale à $AB=4$. L'aire du triangle $CBK$ est :

      $$\dfrac{BC\times AB}{2}=\dfrac{4\times4}{2}=8$$

      Le volume de la pyramide $CBKG$ est donc :

      $$V=\dfrac{8\times4}{3}=\dfrac{32}{3}.$$
   2. On prend cette fois pour base le triangle $BKG$. Ses trois sommets appartiennent à $\mathcal{P}$, et $J$ est le projeté orthogonal de $C$ sur $\mathcal{P}$ : la hauteur est donc $CJ$.

      On calcule $CJ$. Le vecteur $\overrightarrow{CJ}$ a pour coordonnées $\left(-\dfrac{8}{9}\,;\,-\dfrac{16}{9}\,;\,\dfrac{16}{9}\right)$, c'est-à-dire $\overrightarrow{CJ}\,=-\dfrac{8}{9}\,\vec{n}$. Or $\lVert\vec{n}\rVert=\sqrt{1+4+4}=3$, donc :

      $$CJ=\dfrac{8}{9}\times3=\dfrac{8}{3}$$

      On note $\mathcal{A}$ l'aire du triangle $BKG$. Le volume de la pyramide est aussi égal à $\dfrac{1}{3}\times\mathcal{A}\times CJ$, donc :

      $$\dfrac{1}{3}\times\mathcal{A}\times\dfrac{8}{3}=\dfrac{32}{3}$$

      On en tire $\mathcal{A}=\dfrac{32\times3}{8}=12$. L'aire du triangle $BKG$ est bien égale à $12$.
   3. Le point $G$ appartient à $\mathcal{P}$ par définition de ce plan, et $B$ appartient à $\mathcal{P}$ d'après la question **3**. Une droite qui passe par deux points distincts d'un plan est incluse dans ce plan. Donc $(BG)$ est incluse dans $\mathcal{P}$.
   4. Le point $I'$ est sur l'arête $[EF]$, donc $I'(a\,;\,0\,;\,4)$ avec $a$ dans $[0\,;\,4]$.

      Le vecteur $\overrightarrow{I'C}\,(4-a\,;\,4\,;\,-4)$ est normal au plan $P'$. De plus, $\overrightarrow{BG}$ a pour coordonnées $(0\,;\,4\,;\,4)$. On calcule leur produit scalaire :

      $$(4-a)\times0+4\times4+(-4)\times4=0$$

      Les vecteurs $\overrightarrow{BG}$ et $\overrightarrow{I'C}$ sont orthogonaux, donc $\overrightarrow{BG}$ est un vecteur de la direction de $P'$. Comme $G$ appartient à $P'$, la droite $(BG)$ est incluse dans $P'$.

      **Oui**, on peut l'affirmer, quelle que soit la position de $I'$ sur l'arête $[EF]$.
