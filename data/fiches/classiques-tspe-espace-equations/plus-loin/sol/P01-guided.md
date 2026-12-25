Le produit vectoriel est construit pour être orthogonal aux deux vecteurs de départ ; sa norme mesure une aire, et un produit scalaire de plus donne un volume.

1.
   a. On calcule les deux produits scalaires :

      $$\begin{align*} & (\vec{u}\wedge\vec{v})\cdot\vec{u} \\ &= (bc'-cb')a+(ca'-ac')b+(ab'-ba')c \\ &= abc'-ab'c+a'bc-abc'+ab'c-a'bc \\ &= 0 \end{align*}$$

      $$\begin{align*} & (\vec{u}\wedge\vec{v})\cdot\vec{v} \\ &= (bc'-cb')a'+(ca'-ac')b' \\ & +(ab'-ba')c' \\ &= a'bc'-a'b'c+a'b'c-ab'c' \\ & +ab'c'-a'bc' \\ &= 0 \end{align*}$$

      **Le vecteur $\vec{u}\wedge\vec{v}$ est orthogonal à $\vec{u}$ et à $\vec{v}$.**

   b. On échange les rôles de $\vec{u}$ et de $\vec{v}$ dans la définition :

      $$\vec{v}\wedge\vec{u}\begin{pmatrix}b'c-c'b\\c'a-a'c\\a'b-b'a\end{pmatrix}$$

      Chaque coordonnée est l'opposée de celle de $\vec{u}\wedge\vec{v}$ : par exemple $b'c-c'b=-(bc'-cb')$. **Donc $\vec{v}\wedge\vec{u}=-\left(\vec{u}\wedge\vec{v}\right)$.**

2.
   a. On développe d'abord le carré de la norme de $\vec{u}\wedge\vec{v}$ :

      $$\begin{align*} \|\vec{u}\wedge\vec{v}\|^2 &= b^2c'^2+c^2b'^2+c^2a'^2 \\ & +a^2c'^2+a^2b'^2+b^2a'^2 \\ & -2(bb'cc'+aa'cc'+aa'bb') \end{align*}$$

      Puis le carré du produit scalaire $\vec{u}\cdot\vec{v}=aa'+bb'+cc'$ :

      $$\begin{align*} (\vec{u}\cdot\vec{v})^2 &= a^2a'^2+b^2b'^2+c^2c'^2 \\ & +2(aa'bb'+aa'cc'+bb'cc') \end{align*}$$

      Dans la somme, les doubles produits s'éliminent. Il reste neuf termes : tous les produits d'un des nombres $a^2$, $b^2$, $c^2$ par un des nombres $a'^2$, $b'^2$, $c'^2$. C'est le développement de :

      $$(a^2+b^2+c^2)(a'^2+b'^2+c'^2)=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

      **L'égalité est démontrée.**

   b. On a $\vec{u}\cdot\vec{v}=\|\vec{u}\|\,\|\vec{v}\|\cos(\theta)$. D'après la question a) :

      $$\begin{align*} \|\vec{u}\wedge\vec{v}\|^2 &= \|\vec{u}\|^2\,\|\vec{v}\|^2\left(1-\cos^2(\theta)\right) \\ &= \|\vec{u}\|^2\,\|\vec{v}\|^2\sin^2(\theta) \end{align*}$$

      Les normes sont positives, et $\sin(\theta)\geqslant0$ car $\theta$ est compris entre $0^\circ$ et $180^\circ$. Donc **$\|\vec{u}\wedge\vec{v}\|=\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$**.

      On prend pour base du parallélogramme le côté de longueur $\|\vec{u}\|$. L'autre côté a pour longueur $\|\vec{v}\|$ et fait l'angle $\theta$ avec cette base : la hauteur est $\|\vec{v}\|\sin(\theta)$. L'aire, base fois hauteur, est donc $\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$. **C'est $\|\vec{u}\wedge\vec{v}\|$.**

   c. Si l'un des vecteurs est nul, ils sont colinéaires, et la définition donne $\vec{u}\wedge\vec{v}=\vec{0}$. Sinon, $\|\vec{u}\|$ et $\|\vec{v}\|$ ne sont pas nuls. Donc $\vec{u}\wedge\vec{v}=\vec{0}$ équivaut à $\sin(\theta)=0$, c'est-à-dire à $\theta=0^\circ$ ou $\theta=180^\circ$ : les vecteurs sont colinéaires. **Dans tous les cas, $\vec{u}\wedge\vec{v}=\vec{0}$ si et seulement si $\vec{u}$ et $\vec{v}$ sont colinéaires.**

      Si $\vec{u}$ et $\vec{v}$ dirigent un plan, ils ne sont pas colinéaires. Le vecteur $\vec{u}\wedge\vec{v}$ est alors non nul et orthogonal à ces deux vecteurs : **c'est un vecteur normal au plan**.

3.
   a. On a $\overrightarrow{AB}\begin{pmatrix}-1\\2\\0\end{pmatrix}$ et $\overrightarrow{AC}\begin{pmatrix}-1\\0\\3\end{pmatrix}$. Les trois coordonnées de $\overrightarrow{AB}\wedge\overrightarrow{AC}$ sont :

      $$\begin{align*} 2\times3-0\times0 &= 6 \\ 0\times(-1)-(-1)\times3 &= 3 \\ (-1)\times0-2\times(-1) &= 2 \end{align*}$$

      Donc **$\overrightarrow{AB}\wedge\overrightarrow{AC}\begin{pmatrix}6\\3\\2\end{pmatrix}$, de norme $\sqrt{36+9+4}=7$**.

      Ce vecteur n'est pas nul : il est normal au plan $(ABC)$, qui a une équation de la forme $6x+3y+2z+d=0$. Comme $A$ est dans ce plan, $6+d=0$, donc $d=-6$. **Le plan $(ABC)$ a pour équation $6x+3y+2z-6=0$.**

      Le triangle $ABC$ est la moitié du parallélogramme construit sur $\overrightarrow{AB}$ et $\overrightarrow{AC}$, d'aire $7$. **L'aire du triangle $ABC$ est $\dfrac{7}{2}$.**

   b. La droite passant par $O$ et orthogonale au plan $(ABC)$ est dirigée par son vecteur normal. Ses points ont pour coordonnées $(6t\,;3t\,;2t)$, avec $t$ réel. Un tel point est dans le plan quand :

      $$\begin{align*} 6\times6t+3\times3t+2\times2t-6 &= 0 \\ 49t &= 6 \end{align*}$$

      Donc $t=\dfrac{6}{49}$ et **$H\left(\dfrac{36}{49}\,;\dfrac{18}{49}\,;\dfrac{12}{49}\right)$**. Comme $\overrightarrow{OH}$ est le produit de $t$ par un vecteur de norme $7$ : **$OH=\dfrac{6}{49}\times7=\dfrac{6}{7}$**.

   c. Avec la base $ABC$ et la hauteur $OH$ :

      $$\dfrac{1}{3}\times\dfrac{7}{2}\times\dfrac{6}{7}=1$$

      Avec la base $OAB$, rectangle en $O$, d'aire $\dfrac{1\times2}{2}=1$, et la hauteur $OC=3$ : $\dfrac{1}{3}\times1\times3=1$. **Les deux calculs donnent un volume égal à $1$.**

4.
   a. Les vecteurs $\vec{u}$ et $\vec{v}$ ne sont pas colinéaires, donc $\vec{n}$ est un vecteur normal au plan $(SIJ)$. Le vecteur $\overrightarrow{SL}$ est dans ce plan, donc $\vec{n}\cdot\overrightarrow{SL}=0$. Ainsi :

      $$\begin{align*} \vec{n}\cdot\vec{w} &= \vec{n}\cdot\left(\overrightarrow{SL}+\overrightarrow{LK}\right) \\ &= \vec{n}\cdot\overrightarrow{LK} \end{align*}$$

      Le vecteur $\overrightarrow{LK}$ est orthogonal au plan, donc colinéaire à $\vec{n}$. Leur produit scalaire vaut donc $\|\vec{n}\|\times KL$ ou $-\|\vec{n}\|\times KL$. On en déduit $|\vec{n}\cdot\vec{w}|=\|\vec{n}\|\times KL$, puis **$KL=\dfrac{|\vec{n}\cdot\vec{w}|}{\|\vec{n}\|}$**.

   b. La base du parallélépipède est le parallélogramme construit sur $\vec{u}$ et $\vec{v}$, d'aire $\|\vec{n}\|$. La hauteur est $KL$. Le volume est :

      $$\|\vec{n}\|\times\dfrac{|\vec{n}\cdot\vec{w}|}{\|\vec{n}\|}=|(\vec{u}\wedge\vec{v})\cdot\vec{w}|$$

      Le tétraèdre $SIJK$ a pour base le triangle $SIJ$, d'aire $\dfrac{\|\vec{n}\|}{2}$, et la même hauteur $KL$. Son volume est :

      $$\dfrac{1}{3}\times\dfrac{\|\vec{n}\|}{2}\times KL=\dfrac{1}{6}\,|(\vec{u}\wedge\vec{v})\cdot\vec{w}|$$

      **C'est bien le sixième du volume du parallélépipède.**

   c. Les trois vecteurs sont coplanaires quand $K$ est dans le plan $(SIJ)$, c'est-à-dire quand $KL=0$. **La condition est $(\vec{u}\wedge\vec{v})\cdot\vec{w}=0$.** (Si $\vec{u}$ et $\vec{v}$ sont colinéaires, les trois vecteurs sont coplanaires, et ce nombre est nul lui aussi : la condition reste valable.)

   d. On a $\overrightarrow{AD}\begin{pmatrix}0\\2\\3\end{pmatrix}$, donc $\left(\overrightarrow{AB}\wedge\overrightarrow{AC}\right)\cdot\overrightarrow{AD}=6\times0+3\times2+2\times3=12$. **Le volume de $ABCD$ est $\dfrac{12}{6}=2$.**

      On a $\overrightarrow{AE}\begin{pmatrix}1\\-2\\0\end{pmatrix}$, donc $\left(\overrightarrow{AB}\wedge\overrightarrow{AC}\right)\cdot\overrightarrow{AE}=6-6+0=0$. Les vecteurs $\overrightarrow{AB}$, $\overrightarrow{AC}$ et $\overrightarrow{AE}$ sont coplanaires : **$E$ est dans le plan $(ABC)$**.

5.
   a. Avec $\vec{n}\begin{pmatrix}-6\\6\\-3\end{pmatrix}$ et $\overrightarrow{OG}\begin{pmatrix}1\\3\\1\end{pmatrix}$ :

      $$\overrightarrow{OG}\cdot\vec{n}=-6+18-3=9$$

      Si $d_1$ et $d_2$ étaient dans un même plan, les vecteurs $\vec{u}$, $\vec{v}$ et $\overrightarrow{OG}$ seraient coplanaires, et ce produit scalaire serait nul d'après la question 4) c). Il ne l'est pas : **$d_1$ et $d_2$ ne sont pas coplanaires**.

   b. On écrit $\overrightarrow{MN}=\overrightarrow{MO}+\overrightarrow{OG}+\overrightarrow{GN}$. Le vecteur $\overrightarrow{MO}$ est colinéaire à $\vec{u}$ et $\overrightarrow{GN}$ à $\vec{v}$ : ils sont orthogonaux à $\vec{n}$. Donc :

      $$\overrightarrow{MN}\cdot\vec{n}=0+\overrightarrow{OG}\cdot\vec{n}+0=9$$

      De plus $\|\vec{n}\|=\sqrt{36+36+9}=9$. Le vecteur $\overrightarrow{MN}$ n'est pas nul. Soit $\alpha$ l'angle entre $\overrightarrow{MN}$ et $\vec{n}$ :

      $$\begin{align*} 9 &= MN\times9\times\cos(\alpha) \\ &\leqslant 9\,MN \end{align*}$$

      car $\cos(\alpha)\leqslant1$. **Donc $MN\geqslant1$.**

   c. On note $M(t\,;2t\,;2t)$ et $N(1+2s\,;3+s\,;1-2s)$. On veut que $\overrightarrow{MN}$ ait pour coordonnées $-\dfrac{2}{3}$, $\dfrac{2}{3}$ et $-\dfrac{1}{3}$ :

      $$\begin{align*} 1+2s-t &= -\dfrac{2}{3} \\ 3+s-2t &= \dfrac{2}{3} \\ 1-2s-2t &= -\dfrac{1}{3} \end{align*}$$

      On ajoute la première et la troisième équation : $2-3t=-1$, donc $t=1$. La première donne alors $2s=-\dfrac{2}{3}$, donc $s=-\dfrac{1}{3}$. La deuxième est vérifiée : $3-\dfrac{1}{3}-2=\dfrac{2}{3}$. **On obtient $M(1\,;2\,;2)$ et $N\left(\dfrac{1}{3}\,;\dfrac{8}{3}\,;\dfrac{5}{3}\right)$.**

      Pour ces points, $MN=\dfrac{1}{9}\|\vec{n}\|=1$. D'après la question b), on ne peut pas faire mieux : **la plus courte distance est $1$**. La droite $(MN)$, dirigée par $\vec{n}$, est perpendiculaire à $d_1$ et à $d_2$.
