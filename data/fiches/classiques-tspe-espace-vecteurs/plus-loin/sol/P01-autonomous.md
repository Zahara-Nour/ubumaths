Tout se ramène à une même question : quels coefficients donnent le vecteur nul ? On y répond en écrivant une équation par coordonnée.

1. Pour tous réels $x$ et $y$ :

   $$x\vec{u}+y\vec{v}=(x\,;y\,;2x+y\,;-x+3y)$$

   **Le vecteur $\vec{w}$.** Ses deux premières coordonnées imposent $x=3$ et $y=-2$. On vérifie les deux autres : ~2*3-2=4~ et ~-3+3*(-2)=-9~. Donc $\vec{w}=3\vec{u}-2\vec{v}$ : c'est une combinaison linéaire de $\vec{u}$ et $\vec{v}$.

   **Le vecteur $\vec{r}$.** Ses deux premières coordonnées imposent $x=1$ et $y=1$. La troisième vaudrait alors ~2*1+1=3~, alors que celle de $\vec{r}$ est ~1~ : $\vec{r}$ n'est pas une combinaison linéaire de $\vec{u}$ et $\vec{v}$.

   **Les familles.** Si $x\vec{u}+y\vec{v}=\vec{0}$, les deux premières coordonnées donnent $x=0$ et $y=0$ : **la famille $(\vec{u},\vec{v})$ est libre**.

   Comme $3\vec{u}-2\vec{v}-\vec{w}=\vec{0}$, avec des coefficients qui ne sont pas tous nuls, **la famille $(\vec{u},\vec{v},\vec{w})$ est liée**.

   Supposons enfin $x\vec{u}+y\vec{v}+z\vec{r}=\vec{0}$. Si $z$ n'était pas nul, on aurait $\vec{r}=-\dfrac{x}{z}\vec{u}-\dfrac{y}{z}\vec{v}$, ce qui est impossible. Donc $z=0$. Il reste $x\vec{u}+y\vec{v}=\vec{0}$, donc $x=y=0$ car $(\vec{u},\vec{v})$ est libre : **la famille $(\vec{u},\vec{v},\vec{r})$ est libre**.

2. On note $\vec{u}$, $\vec{v}$ et $\vec{w}$ trois vecteurs quelconques, et on démontre les deux sens.

   Si la famille est liée, on a $x\vec{u}+y\vec{v}+z\vec{w}=\vec{0}$ avec au moins un coefficient non nul. Si c'est $z$, on divise par $z$ :

   $$\vec{w}=-\dfrac{x}{z}\vec{u}-\dfrac{y}{z}\vec{v}$$

   Si c'est $x$ ou $y$, on isole de même $\vec{u}$ ou $\vec{v}$. L'un des vecteurs est donc une combinaison linéaire des deux autres.

   Réciproquement, si par exemple $\vec{w}=x\vec{u}+y\vec{v}$, alors $x\vec{u}+y\vec{v}-\vec{w}=\vec{0}$, et le coefficient ~-1~ n'est pas nul : la famille est liée.

   Dans l'espace, trois vecteurs dont l'un est une combinaison linéaire des deux autres sont **coplanaires**. Une famille libre de trois vecteurs de l'espace est donc formée de trois vecteurs non coplanaires : c'est une base de l'espace.

   Soit maintenant trois vecteurs de $\mathbb{R}^2$. Il y a deux cas.

   - Deux d'entre eux sont colinéaires : l'un est le produit de l'autre par un réel. On lui ajoute ~0~ fois le troisième : c'est une combinaison linéaire des deux autres vecteurs.
   - Deux d'entre eux ne sont pas colinéaires : ils forment une base du plan, et le troisième est une combinaison linéaire de ces deux-là.

   Dans les deux cas, l'un des vecteurs est une combinaison linéaire des deux autres : **la famille est liée**.

3. Pour tous réels $x$, $y$, $z$ et $t$ :

   $$\begin{align*} &x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d} \\ &=(x+y+z+t\,;y+z+t\,;z+t\,;t) \end{align*}$$

   Soit $(x_1\,;x_2\,;x_3\,;x_4)$ un vecteur quelconque de $\mathbb{R}^4$. Il est égal à cette combinaison linéaire si et seulement si :

   $$\begin{cases} x+y+z+t=x_1 \\ y+z+t=x_2 \\ z+t=x_3 \\ t=x_4 \end{cases}$$

   En soustrayant à chaque ligne la suivante, on obtient un système équivalent :

   $$\begin{cases} x=x_1-x_2 \\ y=x_2-x_3 \\ z=x_3-x_4 \\ t=x_4 \end{cases}$$

   Il y a toujours une solution, et une seule : **la famille $(\vec{a},\vec{b},\vec{c},\vec{d})$ est une base de $\mathbb{R}^4$**.

   Pour $(5\,;3\,;2\,;-1)$, les coefficients sont ~5-3=2~, ~3-2=1~, ~2-(-1)=3~ et ~-1~ :

   $$(5\,;3\,;2\,;-1)=2\vec{a}+\vec{b}+3\vec{c}-\vec{d}$$

4. On note $\vec{q}=(0\,;0\,;2)$ le vecteur du dioxygène, $\vec{k}=(1\,;0\,;2)$ celui du dioxyde de carbone et $\vec{h}=(0\,;2\,;1)$ celui de l'eau. Avec $\vec{p}$, ce sont quatre vecteurs de $\mathbb{R}^3$ : d'après le résultat admis avec $n=3$, ils forment une famille liée. Il existe donc une combinaison linéaire nulle dont les coefficients ne sont pas tous nuls.

   On résout $x\vec{p}+y\vec{q}+z\vec{k}+t\vec{h}=\vec{0}$, avec une équation par sorte d'atome, dans l'ordre carbone, hydrogène, oxygène :

   $$\begin{cases} 3x+z=0 \\ 8x+2t=0 \\ 2y+2z+t=0 \end{cases}$$

   Les deux premières équations équivalent à $z=-3x$ et $t=-4x$. En remplaçant, la troisième équivaut à $2y-6x-4x=0$, donc à $y=5x$. Les combinaisons nulles sont donc celles dont les coefficients sont $x$, $5x$, $-3x$ et $-4x$, où $x$ est un réel quelconque. Pour $x=1$ :

   $$\vec{p}+5\vec{q}=3\vec{k}+4\vec{h}$$

   Chaque atome est compté autant de fois avant et après. La réaction équilibrée est donc :

   $$\text{C}_3\text{H}_8+5\,\text{O}_2\to3\,\text{CO}_2+4\,\text{H}_2\text{O}$$

   On contrôle : ~3~ atomes de carbone, ~8~ d'hydrogène et ~10~ d'oxygène de chaque côté.

   Le nombre $x$ de molécules de propane est un entier au moins égal à ~1~ : la valeur $x=1$ donne les plus petits entiers. Les autres solutions s'obtiennent toutes en multipliant les quatre coefficients par un même nombre : **à un facteur près, il n'y a qu'une façon d'équilibrer cette réaction**.
