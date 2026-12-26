Le produit vectoriel est construit pour être orthogonal aux deux vecteurs de départ ; sa norme mesure une aire, et un produit scalaire de plus donne un volume.

1. **L'orthogonalité.** Avec les coordonnées de la définition :

   $$\begin{align*} & (\vec{u}\wedge\vec{v})\cdot\vec{u} \\ &= (bc'-cb')a+(ca'-ac')b+(ab'-ba')c \\ &= abc'-ab'c+a'bc-abc'+ab'c-a'bc \\ &= 0 \end{align*}$$

   $$\begin{align*} & (\vec{u}\wedge\vec{v})\cdot\vec{v} \\ &= (bc'-cb')a'+(ca'-ac')b'+(ab'-ba')c' \\ &= a'bc'-a'b'c+a'b'c-ab'c'+ab'c'-a'bc' \\ &= 0 \end{align*}$$

   **Le vecteur $\vec{u}\wedge\vec{v}$ est orthogonal à $\vec{u}$ et à $\vec{v}$.**

   **L'égalité.** On développe les deux carrés du premier membre :

   $$\begin{align*} \|\vec{u}\wedge\vec{v}\|^2 &= b^2c'^2+c^2b'^2+c^2a'^2 \\ & +a^2c'^2+a^2b'^2+b^2a'^2 \\ & -2(bb'cc'+aa'cc'+aa'bb') \end{align*}$$

   $$\begin{align*} (\vec{u}\cdot\vec{v})^2 &= a^2a'^2+b^2b'^2+c^2c'^2 \\ & +2(aa'bb'+aa'cc'+bb'cc') \end{align*}$$

   Dans la somme, les doubles produits s'éliminent. Il reste neuf termes, qui sont ceux du développement de :

   $$(a^2+b^2+c^2)(a'^2+b'^2+c'^2)=\|\vec{u}\|^2\,\|\vec{v}\|^2$$

   **La norme.** Si l'un des vecteurs est nul, ils sont colinéaires et $\vec{u}\wedge\vec{v}=\vec{0}$. Sinon, soit $\theta$ l'angle entre $\vec{u}$ et $\vec{v}$, compris entre $0^\circ$ et $180^\circ$. Comme $\vec{u}\cdot\vec{v}=\|\vec{u}\|\,\|\vec{v}\|\cos(\theta)$ :

   $$\begin{align*} \|\vec{u}\wedge\vec{v}\|^2 &= \|\vec{u}\|^2\,\|\vec{v}\|^2\left(1-\cos^2(\theta)\right) \\ &= \|\vec{u}\|^2\,\|\vec{v}\|^2\sin^2(\theta) \end{align*}$$

   Les normes sont positives et $\sin(\theta)\geqslant0$, donc $\|\vec{u}\wedge\vec{v}\|=\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)$. Ce nombre est nul quand $\sin(\theta)=0$, c'est-à-dire quand $\theta=0^\circ$ ou $\theta=180^\circ$. **Donc $\vec{u}\wedge\vec{v}=\vec{0}$ si et seulement si $\vec{u}$ et $\vec{v}$ sont colinéaires.**

   **L'aire.** On suppose $\vec{u}$ et $\vec{v}$ non colinéaires. Le parallélogramme a une base de longueur $\|\vec{u}\|$. L'autre côté, de longueur $\|\vec{v}\|$, fait l'angle $\theta$ avec elle : la hauteur est $\|\vec{v}\|\sin(\theta)$. **L'aire est donc $\|\vec{u}\|\,\|\vec{v}\|\sin(\theta)=\|\vec{u}\wedge\vec{v}\|$.**

2. **L'équation du plan.** On a $\overrightarrow{AB}\begin{pmatrix}-1\\2\\0\end{pmatrix}$ et $\overrightarrow{AC}\begin{pmatrix}-1\\0\\3\end{pmatrix}$. Les trois coordonnées de $\overrightarrow{AB}\wedge\overrightarrow{AC}$ sont :

   $$\begin{align*} 2\times3-0\times0 &= 6 \\ 0\times(-1)-(-1)\times3 &= 3 \\ (-1)\times0-2\times(-1) &= 2 \end{align*}$$

   Ce vecteur $\begin{pmatrix}6\\3\\2\end{pmatrix}$ n'est pas nul et il est orthogonal à $\overrightarrow{AB}$ et à $\overrightarrow{AC}$, qui ne sont pas colinéaires : il est normal au plan $(ABC)$. Une équation du plan est de la forme $6x+3y+2z+d=0$. Le point $A$ donne $6+d=0$. **Le plan $(ABC)$ a pour équation $6x+3y+2z-6=0$.**

   **L'aire du triangle.** La norme du vecteur est $\sqrt{36+9+4}=7$ : c'est l'aire du parallélogramme construit sur $\overrightarrow{AB}$ et $\overrightarrow{AC}$. Le triangle en est la moitié. **Son aire est $\dfrac{7}{2}$.**

   **La distance.** La droite passant par $O$ et orthogonale au plan $(ABC)$ est l'ensemble des points $(6t\,;3t\,;2t)$, avec $t$ réel. Elle coupe le plan quand $36t+9t+4t-6=0$, donc pour $t=\dfrac{6}{49}$. Le projeté orthogonal $H$ de $O$ sur le plan vérifie donc $OH=\dfrac{6}{49}\times7$. **La distance de $O$ au plan est $\dfrac{6}{7}$.**

   **Le volume.** Avec la base $ABC$ et la hauteur $OH$ :

   $$\dfrac{1}{3}\times\dfrac{7}{2}\times\dfrac{6}{7}=1$$

   Avec la base $OAB$, rectangle en $O$, d'aire $\dfrac{1\times2}{2}=1$, et la hauteur $OC=3$ : $\dfrac{1}{3}\times1\times3=1$. **Les deux calculs donnent un volume égal à $1$.**

3. **La hauteur.** On note $\vec{n}=\overrightarrow{SI}\wedge\overrightarrow{SJ}$. Les points $S$, $I$ et $J$ ne sont pas alignés, donc $\vec{n}$ est un vecteur normal au plan $(SIJ)$. Le vecteur $\overrightarrow{SL}$ est dans ce plan, donc :

   $$\begin{align*} \vec{n}\cdot\overrightarrow{SK} &= \vec{n}\cdot\left(\overrightarrow{SL}+\overrightarrow{LK}\right) \\ &= \vec{n}\cdot\overrightarrow{LK} \end{align*}$$

   Or $\overrightarrow{LK}$ est orthogonal au plan, donc colinéaire à $\vec{n}$ : ce produit scalaire vaut $\|\vec{n}\|\times KL$ ou $-\|\vec{n}\|\times KL$. Donc $\left|\vec{n}\cdot\overrightarrow{SK}\right|=\|\vec{n}\|\times KL$.

   **Le volume.** D'après la question 1), l'aire du triangle $SIJ$ est $\dfrac{\|\vec{n}\|}{2}$. La hauteur est $KL$, donc le volume est :

   $$\dfrac{1}{3}\times\dfrac{\|\vec{n}\|}{2}\times KL=\dfrac{1}{6}\left|\left(\overrightarrow{SI}\wedge\overrightarrow{SJ}\right)\cdot\overrightarrow{SK}\right|$$

   **L'exemple.** On a $\overrightarrow{AD}\begin{pmatrix}0\\2\\3\end{pmatrix}$ et $\left(\overrightarrow{AB}\wedge\overrightarrow{AC}\right)\cdot\overrightarrow{AD}=6\times0+3\times2+2\times3=12$. **Le volume de $ABCD$ est $\dfrac{12}{6}=2$.**

   **Le point E.** On a $\overrightarrow{AE}\begin{pmatrix}1\\-2\\0\end{pmatrix}$ et $\left(\overrightarrow{AB}\wedge\overrightarrow{AC}\right)\cdot\overrightarrow{AE}=6-6+0=0$. Le vecteur $\overrightarrow{AE}$ est orthogonal à un vecteur normal au plan $(ABC)$, qui passe par $A$ : **$E$ est dans le plan $(ABC)$**.

4. **Un produit scalaire constant.** On note $\vec{n}=\vec{u}\wedge\vec{v}$. D'après l'exemple, $\vec{n}\begin{pmatrix}-6\\6\\-3\end{pmatrix}$, donc $\|\vec{n}\|=\sqrt{36+36+9}=9$. On écrit $\overrightarrow{MN}=\overrightarrow{MO}+\overrightarrow{OG}+\overrightarrow{GN}$. Le vecteur $\overrightarrow{MO}$ est colinéaire à $\vec{u}$ et $\overrightarrow{GN}$ à $\vec{v}$ : ils sont orthogonaux à $\vec{n}$. Donc :

   $$\begin{align*} \overrightarrow{MN}\cdot\vec{n} &= \overrightarrow{OG}\cdot\vec{n} \\ &= -6+18-3 \\ &= 9 \end{align*}$$

   **Ce nombre ne dépend pas de $M$ et $N$.**

   **Une distance minimale.** Le vecteur $\overrightarrow{MN}$ n'est pas nul. Soit $\alpha$ l'angle entre $\overrightarrow{MN}$ et $\vec{n}$ :

   $$\begin{align*} 9 &= MN\times9\times\cos(\alpha) \\ &\leqslant 9\,MN \end{align*}$$

   car $\cos(\alpha)\leqslant1$. Donc $MN\geqslant1$. L'égalité a lieu quand $\cos(\alpha)=1$, c'est-à-dire quand $\overrightarrow{MN}$ est colinéaire à $\vec{n}$ et de même sens. Comme $MN=1$ et $\|\vec{n}\|=9$, cela revient à $\overrightarrow{MN}=\dfrac{1}{9}\vec{n}$.

   **Les points.** On note $M(t\,;2t\,;2t)$ et $N(1+2s\,;3+s\,;1-2s)$. On doit avoir :

   $$\begin{align*} 1+2s-t &= -\dfrac{2}{3} \\ 3+s-2t &= \dfrac{2}{3} \\ 1-2s-2t &= -\dfrac{1}{3} \end{align*}$$

   On ajoute la première et la troisième équation : $2-3t=-1$, donc $t=1$. La première donne alors $2s=-\dfrac{2}{3}$, donc $s=-\dfrac{1}{3}$. La deuxième est vérifiée : $3-\dfrac{1}{3}-2=\dfrac{2}{3}$.

   **La plus courte distance est $1$. Elle est atteinte pour $M(1\,;2\,;2)$ et $N\left(\dfrac{1}{3}\,;\dfrac{8}{3}\,;\dfrac{5}{3}\right)$ seulement.**
