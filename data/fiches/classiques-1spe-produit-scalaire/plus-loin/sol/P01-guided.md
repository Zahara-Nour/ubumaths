Le produit scalaire relie des coordonnées, faciles à calculer, à un angle, difficile à voir dans l'espace. On place donc la molécule dans un cube et on calcule.

1.
   a. $\|\vec{u}\|=\sqrt{1^2+2^2+2^2}=\sqrt{9}=3$ et $\|\vec{v}\|=\sqrt{2^2+1^2+(-2)^2}=\sqrt{9}=3$.

   b. On ajoute les trois produits :

      $$\vec{u}\cdot\vec{v}=1\times2+2\times1+2\times(-2)=0$$

      Le produit scalaire est nul : les deux vecteurs sont **orthogonaux**.

2.
   a. Les trois normes valent ~1~. Donc $\vec{e}\cdot\vec{e}=\|\vec{e}\|^2=1$ et $\vec{e}\cdot\vec{f}=1\times1\times\cos\alpha=\cos\alpha$. De même, $\vec{e}\cdot\vec{g}=\cos\alpha$.

   b. En développant, puis en utilisant la question précédente :

      $$\begin{align*} \vec{e}\cdot(\vec{e}+\vec{f}+\vec{g}) &= \vec{e}\cdot\vec{e}+\vec{e}\cdot\vec{f}+\vec{e}\cdot\vec{g} \\ &= 1+2\cos\alpha \end{align*}$$

      Or $\vec{e}+\vec{f}+\vec{g}=\vec{0}$, donc ce produit scalaire est nul : $1+2\cos\alpha=0$. Ainsi $\cos\alpha=-\dfrac{1}{2}$ et **$\alpha=120^\circ$**.

3.
   a. $\overrightarrow{AB}$ a pour coordonnées $(1-1\,;-1-1\,;-1-1)$, c'est-à-dire $(0\,;-2\,;-2)$. Donc :

      $$AB=\sqrt{0^2+(-2)^2+(-2)^2}=\sqrt{8}=2\sqrt{2}$$

      Les six arêtes du tétraèdre sont des diagonales de faces du cube. Les faces sont des carrés de même côté : leurs diagonales sont égales, et les six arêtes mesurent $2\sqrt{2}$. Les quatre faces du tétraèdre sont donc des triangles équilatéraux de même taille : **le tétraèdre $ABCD$ est régulier**.

   b. $\overrightarrow{OA}$ a les mêmes coordonnées que $A$, donc $OA=\sqrt{1^2+1^2+1^2}=\sqrt{3}$. Les coordonnées de $B$, $C$ et $D$ valent aussi ~1~ ou ~-1~, et leurs carrés valent ~1~ : **$OA=OB=OC=OD=\sqrt{3}$**.

   c. $\overrightarrow{OA}\cdot\overrightarrow{OB}=1\times1+1\times(-1)+1\times(-1)=-1$. Or ce produit scalaire est aussi égal à $OA\times OB\times\cos\widehat{AOB}$, donc :

      $$\cos\widehat{AOB}=\dfrac{-1}{\sqrt{3}\times\sqrt{3}}=-\dfrac{1}{3}$$

      À la calculatrice, **$\widehat{AOB}\approx109.5^\circ$**.

   d. On calcule les cinq autres produits scalaires :

      $$\begin{align*} \overrightarrow{OA}\cdot\overrightarrow{OC} &= -1+1-1=-1 \\ \overrightarrow{OA}\cdot\overrightarrow{OD} &= -1-1+1=-1 \\ \overrightarrow{OB}\cdot\overrightarrow{OC} &= -1-1+1=-1 \\ \overrightarrow{OB}\cdot\overrightarrow{OD} &= -1+1-1=-1 \\ \overrightarrow{OC}\cdot\overrightarrow{OD} &= 1-1-1=-1 \end{align*}$$

      Les normes sont toutes égales à $\sqrt{3}$ : chaque cosinus vaut $-\dfrac{1}{3}$, et **les six angles sont égaux**.

4.
   a. On ajoute les coordonnées : ~1+1-1-1=0~ pour la première, ~1-1+1-1=0~ pour la deuxième et ~1-1-1+1=0~ pour la troisième. La somme est bien le vecteur nul.

   b. D'une part, la parenthèse est le vecteur nul, donc le produit scalaire vaut ~0~. D'autre part, on développe : $\overrightarrow{OA}\cdot\overrightarrow{OA}=r^2$ et chacun des trois autres termes vaut $r\times r\times\cos\theta$. Donc :

      $$r^2+3r^2\cos\theta=0$$

      Comme $r^2\neq0$, on peut diviser : **$1+3\cos\theta=0$**, donc $\cos\theta=-\dfrac{1}{3}$. On retrouve l'angle de la question 3) c), et le calcul ne dépend pas de la taille de la molécule.

      C'est le raisonnement de la question 2) b), avec quatre vecteurs au lieu de trois : $-\dfrac{1}{3}$ remplace $-\dfrac{1}{2}$.

5.
   a. Le triangle $AOB$ est dans un plan : on peut y utiliser la formule d'Al-Kashi, avec $OA=OB=109$ et $\cos\widehat{AOB}=-\dfrac{1}{3}$.

      $$\begin{align*} AB^2 &= 109^2+109^2-2\times109^2\times\left(-\dfrac{1}{3}\right) \\ &= 109^2\times\dfrac{8}{3} \end{align*}$$

      Donc $AB=109\sqrt{\dfrac{8}{3}}\approx178$ : deux atomes d'hydrogène sont à environ **~178~ pm** l'un de l'autre.

   b. $\overrightarrow{AB}$ a pour coordonnées $(0\,;-2\,;-2)$ et $\overrightarrow{CD}$ a pour coordonnées $(0\,;-2\,;2)$. Donc :

      $$\overrightarrow{AB}\cdot\overrightarrow{CD}=0\times0+(-2)\times(-2)+(-2)\times2=0$$

      Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{CD}$ sont **orthogonaux**, alors que les arêtes $[AB]$ et $[CD]$ ne se coupent pas : cela surprend, mais c'est courant dans l'espace.
