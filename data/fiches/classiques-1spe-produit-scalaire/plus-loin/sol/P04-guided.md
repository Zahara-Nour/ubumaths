On compare une longueur à un produit scalaire, plus facile à ajouter : les vecteurs unitaires, bien choisis, ont une somme nulle, et le point $M$ disparaît du calcul.

1.
   a. Le vecteur de coordonnées $(3\,;4)$ a pour norme $\sqrt{3^2+4^2}=5$. On divise ses coordonnées par ~5~ : **$\vec{e}\left(\dfrac{3}{5}\,;\dfrac{4}{5}\right)$**.

      D'une part, $\vec{d}\cdot\vec{e}=2\times\dfrac{3}{5}+1\times\dfrac{4}{5}=2$. D'autre part, $\|\vec{d}\|=\sqrt{2^2+1^2}=\sqrt{5}\approx2.24$. On a bien $2\leq\sqrt{5}$.

   b. Si $\vec{d}$ est le vecteur nul, les deux membres valent ~0~ : l'inégalité est vraie. Sinon, soit $\theta$ l'angle entre $\vec{d}$ et $\vec{e}$. Comme $\|\vec{e}\|=1$ :

      $$\vec{d}\cdot\vec{e}=\|\vec{d}\|\times1\times\cos\theta$$

      Or $\cos\theta\leq1$ et $\|\vec{d}\|>0$, donc **$\vec{d}\cdot\vec{e}\leq\|\vec{d}\|$**.

   c. $\vec{u}\cdot\vec{v}=1\times1\times\cos120^\circ=-\dfrac{1}{2}$, et de même $\vec{v}\cdot\vec{w}=\vec{u}\cdot\vec{w}=-\dfrac{1}{2}$. On développe le carré de la norme :

      $$\begin{align*} &\|\vec{u}+\vec{v}+\vec{w}\|^2 \\ &=\|\vec{u}\|^2+\|\vec{v}\|^2+\|\vec{w}\|^2 \\ &\ +2\,\vec{u}\cdot\vec{v}+2\,\vec{v}\cdot\vec{w}+2\,\vec{u}\cdot\vec{w} \\ &=3+6\times\left(-\dfrac{1}{2}\right)=0 \end{align*}$$

      Seul le vecteur nul a une norme nulle, donc **$\vec{u}+\vec{v}+\vec{w}=\vec{0}$**.

2.
   a. Les vecteurs $\overrightarrow{FA}$ et $\vec{u}$ ont la même direction et le même sens. Leur produit scalaire est donc le produit de leurs normes : $\overrightarrow{FA}\cdot\vec{u}=FA\times1=FA$.

   b. D'après l'inégalité de la question 1) b), appliquée à $\overrightarrow{MA}$ et au vecteur unitaire $\vec{u}$ :

      $$\begin{align*} MA &\geq \overrightarrow{MA}\cdot\vec{u} \\ &= \left(\overrightarrow{MF}+\overrightarrow{FA}\right)\cdot\vec{u} \\ &= \overrightarrow{MF}\cdot\vec{u}+\overrightarrow{FA}\cdot\vec{u} \\ &= \overrightarrow{MF}\cdot\vec{u}+FA \end{align*}$$

   c. De même, $MB\geq\overrightarrow{MF}\cdot\vec{v}+FB$ et $MC\geq\overrightarrow{MF}\cdot\vec{w}+FC$. On ajoute les trois inégalités. Le second membre est :

      $$\overrightarrow{MF}\cdot(\vec{u}+\vec{v}+\vec{w})+FA+FB+FC$$

      Les vecteurs $\vec{u}$, $\vec{v}$ et $\vec{w}$ font deux à deux un angle de $120^\circ$ : leur somme est le vecteur nul et le premier terme vaut ~0~. Donc, pour tout point $M$ :

      $$MA+MB+MC\geq FA+FB+FC$$

      La somme des distances n'est jamais plus petite qu'en $F$ : **le carrefour placé en $F$ donne le réseau le plus court**.

3.
   a. $\overrightarrow{FB}(-3\,;-\sqrt{3})$ et $\overrightarrow{FC}(3\,;-\sqrt{3})$. Donc $\overrightarrow{FB}\cdot\overrightarrow{FC}=-9+3=-6$, et $FB=FC=\sqrt{9+3}=\sqrt{12}=2\sqrt{3}$. Ainsi :

      $$\cos\widehat{BFC}=\dfrac{-6}{2\sqrt{3}\times2\sqrt{3}}=\dfrac{-6}{12}=-\dfrac{1}{2}$$

      Un angle géométrique est compris entre $0^\circ$ et $180^\circ$, donc **$\widehat{BFC}=120^\circ$**.

   b. $\overrightarrow{FA}(0\,;4-\sqrt{3})$ et $FA=4-\sqrt{3}$, car $4>\sqrt{3}$. De plus $\overrightarrow{FA}\cdot\overrightarrow{FB}=-\sqrt{3}(4-\sqrt{3})$. Donc :

      $$\cos\widehat{AFB}=\dfrac{-\sqrt{3}(4-\sqrt{3})}{(4-\sqrt{3})\times2\sqrt{3}}=-\dfrac{1}{2}$$

      On a donc **$\widehat{AFB}=120^\circ$**. L'axe des ordonnées est un axe de symétrie du triangle et il passe par $F$, donc $\widehat{CFA}=120^\circ$ aussi : $F$ est le point de la question 2).

   c. $$\begin{align*} FA+FB+FC &= 4-\sqrt{3}+2\sqrt{3}+2\sqrt{3} \\ &= 4+3\sqrt{3} \end{align*}$$

      Le réseau mesure $4+3\sqrt{3}$ km, soit environ **~9.20~ km**.

   d. **Carrefour en $A$.** $AB=AC=\sqrt{3^2+4^2}=5$ : le réseau mesure ~10~ km.

      **Carrefour en $G$.** $GA=4-\dfrac{4}{3}=\dfrac{8}{3}$ et $GB=GC=\sqrt{9+\dfrac{16}{9}}=\dfrac{\sqrt{97}}{3}$ :

      $$GA+GB+GC=\dfrac{8+2\sqrt{97}}{3}\approx9.23$$

      Le point $F$ fait mieux que les deux autres : il évite environ ~800~ m de route par rapport au carrefour en $A$, et environ ~40~ m par rapport au centre de gravité.

4.
   a. Les vecteurs $\vec{p}$ et $\vec{q}$ sont unitaires et l'angle entre eux est $\widehat{BAC}$, donc $\vec{p}\cdot\vec{q}=\cos\widehat{BAC}$ :

      $$\begin{align*} \|\vec{p}+\vec{q}\|^2 &= \|\vec{p}\|^2+2\,\vec{p}\cdot\vec{q}+\|\vec{q}\|^2 \\ &= 2+2\cos\widehat{BAC} \end{align*}$$

      L'angle est compris entre $120^\circ$ et $180^\circ$ : sur le cercle trigonométrique, on lit que son cosinus est inférieur ou égal à $-\dfrac{1}{2}$. Donc $\|\vec{p}+\vec{q}\|^2\leq2-1=1$, et **$\|\vec{p}+\vec{q}\|\leq1$**.

   b. On raisonne comme à la question 2) b) :

      $$\begin{align*} MB &\geq \overrightarrow{MB}\cdot\vec{p} \\ &= \overrightarrow{MA}\cdot\vec{p}+\overrightarrow{AB}\cdot\vec{p} \\ &= \overrightarrow{MA}\cdot\vec{p}+AB \end{align*}$$

      De même, $MC\geq\overrightarrow{MA}\cdot\vec{q}+AC$.

   c. Si l'un des vecteurs $\overrightarrow{MA}$ et $\vec{p}+\vec{q}$ est nul, les deux membres de la première inégalité valent ~0~. Sinon, soit $\beta$ l'angle entre ces deux vecteurs. Comme $\cos\beta\geq-1$ et que les normes sont positives :

      $$\begin{align*} \overrightarrow{MA}\cdot(\vec{p}+\vec{q}) &= MA\times\|\vec{p}+\vec{q}\|\times\cos\beta \\ &\geq -MA\times\|\vec{p}+\vec{q}\| \end{align*}$$

      Or $\|\vec{p}+\vec{q}\|\leq1$, donc $MA\times\|\vec{p}+\vec{q}\|\leq MA$. En passant aux opposés, l'ordre change : $-MA\times\|\vec{p}+\vec{q}\|\geq-MA$. Donc **$\overrightarrow{MA}\cdot(\vec{p}+\vec{q})\geq-MA$**.

   d. On ajoute les deux inégalités de la question 4) b), puis on utilise la question 4) c) :

      $$\begin{align*} MB+MC &\geq \overrightarrow{MA}\cdot(\vec{p}+\vec{q})+AB+AC \\ &\geq -MA+AB+AC \end{align*}$$

      On ajoute $MA$ aux deux membres : $MA+MB+MC\geq AB+AC$, pour tout point $M$. Or $AB+AC$ est la longueur du réseau quand le carrefour est en $A$. **Il faut placer le carrefour dans la ville $A$**, celle du grand angle.

   e. $\overrightarrow{DB}(-3\,;-1)$ et $\overrightarrow{DC}(3\,;-1)$, donc $\overrightarrow{DB}\cdot\overrightarrow{DC}=-9+1=-8$ et $DB=DC=\sqrt{10}$. Ainsi :

      $$\cos\widehat{BDC}=\dfrac{-8}{\sqrt{10}\times\sqrt{10}}=-0.8$$

      À la calculatrice, $\widehat{BDC}\approx143^\circ$, ce qui dépasse $120^\circ$. D'après la question 4) d), le meilleur carrefour est la ville $D$, et le réseau mesure $DB+DC=2\sqrt{10}$ km, soit environ **~6.32~ km**.
