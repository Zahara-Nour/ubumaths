Tout se ramène à une même question : quels coefficients donnent le vecteur nul ? On y répond en écrivant une équation par coordonnée.

1.
   a. On calcule coordonnée par coordonnée :

      $$2\vec{u}-\vec{v}=(2\,;-1\,;3\,;-5)$$

   b. Pour tous réels $x$ et $y$ :

      $$x\vec{u}+y\vec{v}=(x\,;y\,;2x+y\,;-x+3y)$$

      Les deux premières coordonnées de $\vec{w}$ imposent $x=3$ et $y=-2$. On vérifie les deux autres : ~2*3-2=4~ et ~-3+3*(-2)=-9~. Donc **$\vec{w}=3\vec{u}-2\vec{v}$**.

   c. Si $\vec{r}=x\vec{u}+y\vec{v}$, les deux premières coordonnées imposent $x=1$ et $y=1$. La troisième vaudrait alors ~2*1+1=3~, alors que celle de $\vec{r}$ est ~1~. C'est impossible : **$\vec{r}$ n'est pas une combinaison linéaire de $\vec{u}$ et $\vec{v}$**.

   d. Si $x\vec{u}+y\vec{v}=\vec{0}$, les deux premières coordonnées donnent $x=0$ et $y=0$ : **la famille $(\vec{u},\vec{v})$ est libre**.

      D'après la question 1) b), $3\vec{u}-2\vec{v}-\vec{w}=\vec{0}$, avec des coefficients qui ne sont pas tous nuls : **la famille $(\vec{u},\vec{v},\vec{w})$ est liée**.

2.
   a. On démontre les deux sens. On note $\vec{u}$ et $\vec{v}$ deux vecteurs quelconques.

      Si la famille est liée, il existe $x$ et $y$, non tous les deux nuls, tels que $x\vec{u}+y\vec{v}=\vec{0}$. Si $x\neq0$, alors $\vec{u}=-\dfrac{y}{x}\vec{v}$ ; sinon $y\neq0$ et $\vec{v}=-\dfrac{x}{y}\vec{u}$. Dans les deux cas, les vecteurs sont colinéaires.

      Réciproquement, si les vecteurs sont colinéaires, l'un est le produit de l'autre par un réel, par exemple $\vec{v}=x\vec{u}$. Alors $x\vec{u}-\vec{v}=\vec{0}$, et le coefficient ~-1~ n'est pas nul : la famille est liée.

   b. Le raisonnement est le même avec trois vecteurs $\vec{u}$, $\vec{v}$ et $\vec{w}$.

      Si la famille est liée, on a $x\vec{u}+y\vec{v}+z\vec{w}=\vec{0}$ avec au moins un coefficient non nul. Si c'est $z$, on divise par $z$ :

      $$\vec{w}=-\dfrac{x}{z}\vec{u}-\dfrac{y}{z}\vec{v}$$

      Si c'est $x$ ou $y$, on isole de même $\vec{u}$ ou $\vec{v}$. L'un des vecteurs est donc une combinaison linéaire des deux autres.

      Réciproquement, si par exemple $\vec{w}=x\vec{u}+y\vec{v}$, alors $x\vec{u}+y\vec{v}-\vec{w}=\vec{0}$, et le coefficient ~-1~ n'est pas nul : la famille est liée.

   c. D'après la question 2) b) et le rappel, trois vecteurs de l'espace forment une famille liée si et seulement s'ils sont coplanaires. Donc ils forment une famille libre si et seulement s'ils ne sont **pas coplanaires**, c'est-à-dire si et seulement s'ils forment une base de l'espace.

3.
   a. On additionne coordonnée par coordonnée :

      $$\begin{align*} &x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d} \\ &=(x+y+z+t\,;y+z+t\,;z+t\,;t) \end{align*}$$

      Si ce vecteur est nul, on lit à partir de la dernière coordonnée : $t=0$, puis $z=0$, puis $y=0$, puis $x=0$. **La famille est libre.**

   b. On cherche $x$, $y$, $z$ et $t$ tels que :

      $$\begin{cases} x+y+z+t=x_1 \\ y+z+t=x_2 \\ z+t=x_3 \\ t=x_4 \end{cases}$$

      En soustrayant à chaque ligne la suivante, on obtient un système équivalent :

      $$\begin{cases} x=x_1-x_2 \\ y=x_2-x_3 \\ z=x_3-x_4 \\ t=x_4 \end{cases}$$

      Il y a toujours une solution, et une seule : tout vecteur de $\mathbb{R}^4$ s'écrit d'une seule façon comme combinaison linéaire de $\vec{a}$, $\vec{b}$, $\vec{c}$ et $\vec{d}$. **La famille $(\vec{a},\vec{b},\vec{c},\vec{d})$ est une base de $\mathbb{R}^4$.**

   c. Les coefficients sont ~5-3=2~, ~3-2=1~, ~2-(-1)=3~ et ~-1~ :

      $$(5\,;3\,;2\,;-1)=2\vec{a}+\vec{b}+3\vec{c}-\vec{d}$$

4.
   a. D'après la question 2) a), les deux vecteurs colinéaires forment une famille liée : une de leurs combinaisons linéaires est nulle, avec des coefficients qui ne sont pas tous nuls. On lui ajoute ~0~ fois le troisième vecteur : la somme est encore nulle, et les coefficients ne sont toujours pas tous nuls. **La famille des trois vecteurs est liée.**

   b. Deux vecteurs non colinéaires du plan forment une **base** du plan. Le troisième vecteur est donc une combinaison linéaire de ces deux-là et, d'après la question 2) b), **la famille des trois vecteurs est encore liée**.

5.
   a. $\vec{q}=(0\,;0\,;2)$, $\vec{k}=(1\,;0\,;2)$ et $\vec{h}=(0\,;2\,;1)$. Ce sont, avec $\vec{p}$, quatre vecteurs de $\mathbb{R}^3$ : d'après le résultat admis avec $n=3$, **la famille est liée**.

   b. On écrit une équation par sorte d'atome, dans l'ordre carbone, hydrogène, oxygène :

      $$\begin{cases} 3x+z=0 \\ 8x+2t=0 \\ 2y+2z+t=0 \end{cases}$$

      Les deux premières équations équivalent à $z=-3x$ et $t=-4x$. En remplaçant, la troisième équivaut à $2y-6x-4x=0$, donc à $y=5x$. On obtient bien **$y=5x$, $z=-3x$ et $t=-4x$**.

   c. Pour $x=1$, on a $\vec{p}+5\vec{q}-3\vec{k}-4\vec{h}=\vec{0}$, c'est-à-dire :

      $$\vec{p}+5\vec{q}=3\vec{k}+4\vec{h}$$

      Chaque atome est compté autant de fois avant et après. La réaction équilibrée est donc :

      $$\text{C}_3\text{H}_8+5\,\text{O}_2\to3\,\text{CO}_2+4\,\text{H}_2\text{O}$$

      On contrôle : ~3~ atomes de carbone, ~8~ d'hydrogène et ~10~ d'oxygène de chaque côté.

      Le nombre $x$ de molécules de propane est un entier au moins égal à ~1~ : la valeur $x=1$ donne les plus petits entiers. D'après la question 5) b), les autres solutions s'obtiennent toutes en multipliant les quatre coefficients par un même nombre : **à un facteur près, il n'y a qu'une façon d'équilibrer cette réaction**.
