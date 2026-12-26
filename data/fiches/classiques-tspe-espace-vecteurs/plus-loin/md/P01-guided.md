Un vecteur du plan a deux coordonnées, un vecteur de l'espace en a trois. Avec quatre coordonnées ou plus, on ne peut plus dessiner, mais on peut toujours calculer. Ces calculs servent, par exemple, à équilibrer une réaction chimique.

**Outil 1 : les vecteurs à $n$ coordonnées.** Soit $n$ un entier supérieur ou égal à ~1~. Un **vecteur de $\mathbb{R}^n$** est une liste de $n$ nombres réels $(x_1\,;x_2\,;\ldots\,;x_n)$, ses coordonnées. Le vecteur nul $\vec{0}$ a toutes ses coordonnées nulles. Comme dans le plan et dans l'espace, on additionne deux vecteurs, et on multiplie un vecteur par un réel, coordonnée par coordonnée. Une **combinaison linéaire** de $\vec{f}$ et $\vec{g}$ est un vecteur de la forme $x\vec{f}+y\vec{g}$, où $x$ et $y$ sont des réels ; de même avec trois vecteurs ou plus.

Par exemple, dans $\mathbb{R}^4$, avec $\vec{f}=(1\,;2\,;0\,;1)$ et $\vec{g}=(0\,;1\,;1\,;0)$ :

$$2\vec{f}-\vec{g}=(2\,;3\,;-1\,;2)$$

**Outil 2 : les familles libres, les familles liées.** Avec des coefficients tous nuls, une combinaison linéaire est toujours égale à $\vec{0}$. Une famille de vecteurs est **libre** si c'est la seule façon d'obtenir $\vec{0}$ ; elle est **liée** si l'on peut aussi obtenir $\vec{0}$ avec des coefficients qui ne sont pas tous nuls.

Reprenons $\vec{f}$ et $\vec{g}$, et posons $\vec{m}=(2\,;3\,;-1\,;2)$.

- La famille $(\vec{f},\vec{g},\vec{m})$ est liée : on a vu que $\vec{m}=2\vec{f}-\vec{g}$, donc $2\vec{f}-\vec{g}-\vec{m}=\vec{0}$, avec les coefficients ~2~, ~-1~ et ~-1~.
- La famille $(\vec{f},\vec{g})$ est libre : $x\vec{f}+y\vec{g}=(x\,;2x+y\,;y\,;x)$. Si ce vecteur est nul, alors $x=0$ (première coordonnée) et $y=0$ (troisième coordonnée).

1. Dans $\mathbb{R}^4$, soit $\vec{u}=(1\,;0\,;2\,;-1)$, $\vec{v}=(0\,;1\,;1\,;3)$, $\vec{w}=(3\,;-2\,;4\,;-9)$ et $\vec{r}=(1\,;1\,;1\,;1)$.
   a. Calculer $2\vec{u}-\vec{v}$.
   b. Trouver deux réels $x$ et $y$ tels que $\vec{w}=x\vec{u}+y\vec{v}$.
   c. Démontrer que $\vec{r}$ n'est pas une combinaison linéaire de $\vec{u}$ et $\vec{v}$.
   d. La famille $(\vec{u},\vec{v})$ est-elle libre ? Et la famille $(\vec{u},\vec{v},\vec{w})$ ?
2. Le lien avec la géométrie. On rappelle que trois vecteurs de l'espace sont coplanaires si et seulement si l'un d'eux est une combinaison linéaire des deux autres, et que trois vecteurs non coplanaires forment une base de l'espace.
   a. Démontrer que deux vecteurs forment une famille liée si et seulement s'ils sont colinéaires.
   b. Démontrer que trois vecteurs forment une famille liée si et seulement si l'un d'eux est une combinaison linéaire des deux autres.
   c. Compléter : dans l'espace, trois vecteurs forment une famille libre si et seulement s'ils ne sont pas …
3. Une famille de vecteurs de $\mathbb{R}^n$ est une **base** de $\mathbb{R}^n$ si tout vecteur de $\mathbb{R}^n$ s'écrit d'une seule façon comme combinaison linéaire des vecteurs de la famille. Dans $\mathbb{R}^4$, soit $\vec{a}=(1\,;0\,;0\,;0)$, $\vec{b}=(1\,;1\,;0\,;0)$, $\vec{c}=(1\,;1\,;1\,;0)$ et $\vec{d}=(1\,;1\,;1\,;1)$.
   a. Calculer les coordonnées de $x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d}$, puis démontrer que la famille $(\vec{a},\vec{b},\vec{c},\vec{d})$ est libre.
   b. Soit $(x_1\,;x_2\,;x_3\,;x_4)$ un vecteur quelconque de $\mathbb{R}^4$. Exprimer $x$, $y$, $z$ et $t$ en fonction de ses coordonnées pour qu'il soit égal à $x\vec{a}+y\vec{b}+z\vec{c}+t\vec{d}$. Conclure.
   c. Écrire $(5\,;3\,;2\,;-1)$ comme combinaison linéaire de $\vec{a}$, $\vec{b}$, $\vec{c}$ et $\vec{d}$.
4. Trois vecteurs du plan. On considère trois vecteurs de $\mathbb{R}^2$.
   a. On suppose que deux d'entre eux sont colinéaires. Démontrer que la famille des trois vecteurs est liée.
   b. On suppose que deux d'entre eux ne sont pas colinéaires. Que forment ces deux vecteurs ? En déduire que la famille des trois vecteurs est encore liée.
5. Une réaction chimique. On admet que le résultat de la question 4) se généralise : $n+1$ vecteurs de $\mathbb{R}^n$ forment toujours une famille liée.

   En brûlant, le propane $\text{C}_3\text{H}_8$ réagit avec le dioxygène $\text{O}_2$ ; il se forme du dioxyde de carbone $\text{CO}_2$ et de l'eau $\text{H}_2\text{O}$. On représente chaque molécule par un vecteur de $\mathbb{R}^3$ : son nombre d'atomes de carbone, puis d'hydrogène, puis d'oxygène. Ainsi, le propane est représenté par $\vec{p}=(3\,;8\,;0)$. On note $\vec{q}$, $\vec{k}$ et $\vec{h}$ les vecteurs du dioxygène, du dioxyde de carbone et de l'eau.
   a. Écrire les coordonnées de $\vec{q}$, $\vec{k}$ et $\vec{h}$. Sans calcul, que peut-on dire de la famille $(\vec{p},\vec{q},\vec{k},\vec{h})$ ?
   b. Démontrer que $x\vec{p}+y\vec{q}+z\vec{k}+t\vec{h}=\vec{0}$ si et seulement si $y=5x$, $z=-3x$ et $t=-4x$.
   c. Équilibrer une réaction, c'est trouver combien de molécules de chaque sorte il faut pour que chaque atome soit compté autant de fois avant et après. Équilibrer la combustion du propane avec les plus petits entiers possibles. Y a-t-il d'autres façons de l'équilibrer ?
