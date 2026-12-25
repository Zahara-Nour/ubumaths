Un vecteur du plan a deux coordonnées, un vecteur de l'espace en a trois. Avec quatre coordonnées ou plus, on ne peut plus dessiner, mais on peut toujours calculer. Ces calculs servent, par exemple, à équilibrer une réaction chimique.

**Outil 1 : les vecteurs à $n$ coordonnées.** Soit $n$ un entier supérieur ou égal à ~1~. Un **vecteur de $\mathbb{R}^n$** est une liste de $n$ nombres réels $(x_1\,;x_2\,;\ldots\,;x_n)$, ses coordonnées. Le vecteur nul $\vec{0}$ a toutes ses coordonnées nulles. Comme dans le plan et dans l'espace, on additionne deux vecteurs, et on multiplie un vecteur par un réel, coordonnée par coordonnée. Une **combinaison linéaire** de $\vec{f}$ et $\vec{g}$ est un vecteur de la forme $x\vec{f}+y\vec{g}$, où $x$ et $y$ sont des réels ; de même avec trois vecteurs ou plus.

Par exemple, dans $\mathbb{R}^4$, avec $\vec{f}=(1\,;2\,;0\,;1)$ et $\vec{g}=(0\,;1\,;1\,;0)$ :

$$2\vec{f}-\vec{g}=(2\,;3\,;-1\,;2)$$

**Outil 2 : les familles libres, les familles liées.** Avec des coefficients tous nuls, une combinaison linéaire est toujours égale à $\vec{0}$. Une famille de vecteurs est **libre** si c'est la seule façon d'obtenir $\vec{0}$ ; elle est **liée** si l'on peut aussi obtenir $\vec{0}$ avec des coefficients qui ne sont pas tous nuls.

Reprenons $\vec{f}$ et $\vec{g}$, et posons $\vec{m}=(2\,;3\,;-1\,;2)$.

- La famille $(\vec{f},\vec{g},\vec{m})$ est liée : on a vu que $\vec{m}=2\vec{f}-\vec{g}$, donc $2\vec{f}-\vec{g}-\vec{m}=\vec{0}$, avec les coefficients ~2~, ~-1~ et ~-1~.
- La famille $(\vec{f},\vec{g})$ est libre : $x\vec{f}+y\vec{g}=(x\,;2x+y\,;y\,;x)$. Si ce vecteur est nul, alors $x=0$ (première coordonnée) et $y=0$ (troisième coordonnée).

**Outil 3 : les bases.** Une famille de vecteurs de $\mathbb{R}^n$ est une **base** de $\mathbb{R}^n$ si tout vecteur de $\mathbb{R}^n$ s'écrit d'une seule façon comme combinaison linéaire des vecteurs de la famille. Par exemple, $(1\,;0)$ et $(0\,;1)$ forment une base de $\mathbb{R}^2$ : la seule écriture possible de $(x_1\,;x_2)$ est $x_1\times(1\,;0)+x_2\times(0\,;1)$.

1. Dans $\mathbb{R}^4$, soit $\vec{u}=(1\,;0\,;2\,;-1)$, $\vec{v}=(0\,;1\,;1\,;3)$, $\vec{w}=(3\,;-2\,;4\,;-9)$ et $\vec{r}=(1\,;1\,;1\,;1)$. Les vecteurs $\vec{w}$ et $\vec{r}$ sont-ils des combinaisons linéaires de $\vec{u}$ et $\vec{v}$ ? Les familles $(\vec{u},\vec{v})$, $(\vec{u},\vec{v},\vec{w})$ et $(\vec{u},\vec{v},\vec{r})$ sont-elles libres ou liées ?
2. Démontrer que trois vecteurs forment une famille liée si et seulement si l'un d'eux est une combinaison linéaire des deux autres. Pour trois vecteurs de l'espace, comment appelle-t-on cette situation ? Démontrer ensuite que trois vecteurs de $\mathbb{R}^2$ forment toujours une famille liée.
3. Dans $\mathbb{R}^4$, soit $\vec{a}=(1\,;0\,;0\,;0)$, $\vec{b}=(1\,;1\,;0\,;0)$, $\vec{c}=(1\,;1\,;1\,;0)$ et $\vec{d}=(1\,;1\,;1\,;1)$. Démontrer que la famille $(\vec{a},\vec{b},\vec{c},\vec{d})$ est une base de $\mathbb{R}^4$, puis écrire $(5\,;3\,;2\,;-1)$ comme combinaison linéaire de ces quatre vecteurs.
4. En brûlant, le propane $\text{C}_3\text{H}_8$ réagit avec le dioxygène $\text{O}_2$ ; il se forme du dioxyde de carbone $\text{CO}_2$ et de l'eau $\text{H}_2\text{O}$. Équilibrer cette réaction, c'est trouver combien de molécules de chaque sorte il faut pour que chaque atome soit compté autant de fois avant et après.

   On représente chaque molécule par un vecteur de $\mathbb{R}^3$ : son nombre d'atomes de carbone, puis d'hydrogène, puis d'oxygène. Ainsi, le propane est représenté par $\vec{p}=(3\,;8\,;0)$. On admet que, dans $\mathbb{R}^n$, une famille de $n+1$ vecteurs est toujours liée.

   Expliquer pourquoi une combinaison linéaire des quatre vecteurs des molécules est nulle avec des coefficients qui ne sont pas tous nuls. Trouver toutes les combinaisons nulles, puis équilibrer la réaction avec les plus petits entiers possibles. Y a-t-il d'autres façons de l'équilibrer ?
