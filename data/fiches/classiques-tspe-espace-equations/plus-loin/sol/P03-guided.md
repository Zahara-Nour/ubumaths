Soustraire les équations de deux sphères fait disparaître les carrés : il reste l'équation d'un plan. On remplace ainsi un problème de sphères par un problème de plans et de droites.

1.
   a. En $\dfrac{1}{15}$ s, le signal parcourt :

      $$300\,000\times\dfrac{1}{15}=20\,000$$

      **La distance $S_1M$ est $20\,000$ km, c'est-à-dire $20$ dans l'unité choisie.**

   b. On utilise l'équation d'une sphère, avec $20^2=400$ et $25^2=625$ :

      $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= 400 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= 400 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= 625 \end{align*}$$

2.
   a. **Première équation moins deuxième.** Les termes en $y$ s'éliminent. On développe les autres :

      $$\begin{align*} (x-1)^2-(x-17)^2 &= 32x-288 \\ (z-20)^2-(z-12)^2 &= -16z+256 \end{align*}$$

      La différence des seconds membres est nulle, donc $32x-16z-32=0$. On divise par $16$ : **$2x-z-2=0$**.

      **Troisième équation moins première.** Seuls les termes en $y$ restent :

      $$\begin{align*} (y-17)^2-(y-2)^2 &= 625-400 \\ -30y+285 &= 225 \\ y &= 2 \end{align*}$$

      Les coordonnées de $M$ vérifient les deux équations : **$M$ est dans ces deux plans**.

   b. Les vecteurs $\begin{pmatrix}2\\0\\-1\end{pmatrix}$ et $\begin{pmatrix}0\\1\\0\end{pmatrix}$ sont normaux à ces plans. Ils ne sont pas colinéaires : **les plans se coupent selon une droite**.

      On pose $x=1+t$, où $t$ est un réel. La première équation donne $z=2x-2=2t$. Une représentation paramétrique est donc, **avec $t$ réel** :

      $$\begin{align*} x &= 1+t \\ y &= 2 \\ z &= 2t \end{align*}$$

3.
   a. On remplace dans l'équation de la première sphère :

      $$\begin{align*} t^2+0^2+(2t-20)^2 &= 400 \\ 5t^2-80t+400 &= 400 \\ 5t(t-16) &= 0 \end{align*}$$

      Donc $t=0$ ou $t=16$, ce qui donne les points $(1\,;2\,;0)$ et $(17\,;2\,;32)$. Un point qui vérifie la première équation et celles des deux plans vérifie aussi les deux autres équations de sphère : **ce sont les deux points communs aux trois sphères**.

      Le second point est à $32\,000$ km d'altitude environ, bien au-dessus du sol. **Le récepteur est en $M(1\,;2\,;0)$.**

   b. Le milieu de $[S_1S_2]$ est $H(9\,;2\,;16)$. Il est dans le plan, car $2\times9-16-2=0$. De plus $\overrightarrow{S_1H}\begin{pmatrix}8\\0\\-4\end{pmatrix}$ est le produit par $4$ du vecteur normal de coordonnées $2$, $0$ et $-1$. La droite $(S_1H)$ est donc orthogonale au plan : **$H$ est le projeté orthogonal de $S_1$ sur ce plan**.

      Soit $M$ un point du plan. Le triangle $S_1HM$ est rectangle en $H$, ou $M=H$. D'après le théorème de Pythagore :

      $$\begin{align*} S_1M^2 &= S_1H^2+HM^2 \\ &= 64+16+HM^2 \\ &= 80+HM^2 \end{align*}$$

      Donc $M$ est sur la première sphère si et seulement si $HM^2=400-80=320$. Il est alors aussi sur la deuxième, car il vérifie l'équation du plan, qui est la différence des deux équations.

      **Avec deux satellites, les positions possibles forment tout un cercle** : le cercle du plan $2x-z-2=0$, de centre $H$ et de rayon $\sqrt{320}=8\sqrt{5}$. Il faut un troisième satellite.

4.
   a. En un millionième de seconde, la lumière parcourt $300\,000\times10^{-6}=0.3$ km. **On se trompe de $300$ m.**

   b. Les distances réelles sont $23-b$, $23-b$, $28-b$ et $28-b$ :

      $$\begin{align*} (x-1)^2+(y-2)^2+(z-20)^2 &= (23-b)^2 \\ (x-17)^2+(y-2)^2+(z-12)^2 &= (23-b)^2 \\ (x-1)^2+(y-17)^2+(z-20)^2 &= (28-b)^2 \\ (x+14)^2+(y-2)^2+(z-20)^2 &= (28-b)^2 \end{align*}$$

5.
   a. Les deux premières équations ont le même second membre. Leur différence est la même qu'à la question 2) a) : **$2x-z-2=0$**.

      Pour les autres soustractions, on calcule :

      $$\begin{align*} & (28-b)^2-(23-b)^2 \\ &= 784-56b-529+46b \\ &= 255-10b \end{align*}$$

      **Troisième équation moins première** : $-30y+285=255-10b$, donc $30y=30+10b$, et **$3y=3+b$**.

      **Quatrième équation moins première** : $(x+14)^2-(x-1)^2=30x+195$. Donc $30x+195=255-10b$, puis $30x=60-10b$, et **$3x=6-b$**.

   b. Avec $b=3s$, on obtient $3y=3+3s$ et $3x=6-3s$. Puis $z=2x-2$ :

      $$\begin{align*} x &= 2-s \\ y &= 1+s \\ z &= 2-2s \end{align*}$$

      **Quand $s$ parcourt l'ensemble des réels, on obtient une droite** : celle qui passe par le point $(2\,;1\,;2)$ et qui est dirigée par le vecteur $\begin{pmatrix}-1\\1\\-2\end{pmatrix}$.

6.
   a. On remplace dans la première équation. Le premier membre devient :

      $$\begin{align*} & (1-s)^2+(s-1)^2+(-18-2s)^2 \\ &= 2(s-1)^2+4(s+9)^2 \\ &= 6s^2+68s+326 \end{align*}$$

      Le second membre est $(23-3s)^2=9s^2-138s+529$. En soustrayant le premier membre au second, on obtient **$3s^2-206s+203=0$**.

      Le nombre $1$ est une solution, car $3-206+203=0$. Le produit des deux solutions est $\dfrac{203}{3}$. **Les solutions sont $1$ et $\dfrac{203}{3}$.**

   b. Pour $s=\dfrac{203}{3}$, on aurait $b=203$. La distance réelle $23-b$ serait négative : **cette solution est impossible**.

      Pour $s=1$, on a $b=3$ et les distances réelles sont $20$, $20$, $25$ et $25$. **Le récepteur est en $M(1\,;2\,;0)$.** On vérifie avec le quatrième satellite : $15^2+0^2+20^2=625=25^2$.

      Le décalage $b=3$ représente $3\,000$ km, que la lumière parcourt en $\dfrac{3\,000}{300\,000}=0.01$ s. Les distances affichées sont trop grandes, donc les durées mesurées aussi : **l'horloge du récepteur avance de $0.01$ s**. Le récepteur connaît maintenant sa position et l'heure exacte.
