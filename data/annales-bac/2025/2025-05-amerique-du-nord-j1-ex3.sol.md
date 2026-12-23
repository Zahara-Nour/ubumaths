**Affirmation 1 : vraie.**

Deux droites sont non coplanaires lorsqu'elles ne sont ni parallèles, ni sécantes.

- **Pas parallèles.** La droite $(d)$ a pour vecteur directeur $\vec{u}\,(-2\,;\,0\,;\,-6)$ et l'axe des ordonnées $\vec{j}\,(0\,;\,1\,;\,0)$. Ces vecteurs ne sont pas colinéaires : la première coordonnée de $\vec{j}$ est nulle, pas celle de $\vec{u}$, et $\vec{j}$ n'est pas nul.
- **Pas sécantes.** Un point de l'axe des ordonnées vérifie $x=0$ et $z=0$. Sur $(d)$, $x=0$ donne $3-2t=0$, donc $t=1{,}5$. Mais alors $z=2-6\times1{,}5=-7$, qui n'est pas nul. Les deux droites n'ont donc aucun point commun.

Les droites sont bien non coplanaires.

**Affirmation 2 : vraie.**

Le plan est orthogonal à $(d)$, donc $\vec{u}\,(-2\,;\,0\,;\,-6)$ est un vecteur normal. Le vecteur $\vec{n}=-\dfrac{1}{2}\vec{u}$, de coordonnées $(1\,;\,0\,;\,3)$, l'est aussi. Le plan a donc une équation de la forme :

$$x+3z+d=0$$

Le point $A(3\,;\,-3\,;\,-2)$ appartient au plan, donc $3+3\times(-2)+d=0$, d'où $d=3$. Une équation du plan est bien $x+3z+3=0$.

**Affirmation 3 : fausse.**

On cherche d'abord $C$ : $3-2t=2$ donne $t=\dfrac{1}{2}$, donc $C(2\,;\,-1\,;\,-1)$.

On en déduit $\overrightarrow{AB}(2\,;\,-1\,;\,1)$ et $\overrightarrow{AC}(-1\,;\,2\,;\,1)$, puis :

- $\overrightarrow{AB}\cdot\overrightarrow{AC}=2\times(-1)+(-1)\times2+1\times1=-3$ ;
- $AB=\sqrt{4+1+1}=\sqrt{6}$ ;
- $AC=\sqrt{1+4+1}=\sqrt{6}$.

Comme $\overrightarrow{AB}\cdot\overrightarrow{AC}=AB\times AC\times\cos\widehat{BAC}$ :

$$\cos\widehat{BAC}=\dfrac{-3}{\sqrt{6}\times\sqrt{6}}=-\dfrac{1}{2}$$

L'angle géométrique $\widehat{BAC}$ mesure donc $\dfrac{2\pi}{3}$, et non $\dfrac{\pi}{6}$.

**Affirmation 4 : vraie.**

Le plan $\mathcal{P}$ a pour vecteur normal $\vec{n}\,(1\,;\,0\,;\,3)$. La droite $(BH)$ est orthogonale à $\mathcal{P}$ et passe par $B(5\,;\,-4\,;\,-1)$. Elle a donc pour représentation paramétrique :

$$\begin{cases}x=5+k\\
y=-4\\
z=-1+3k\end{cases}\quad\text{où }k\in\mathbb{R}$$

Le point $H$ est l'intersection de cette droite et de $\mathcal{P}$ :

$$\begin{array}{rcl}(5+k)+3(-1+3k)-7=0&\iff&10k-5=0\\
&\iff&k=0{,}5\end{array}$$

Donc $\overrightarrow{BH}=\dfrac{1}{2}\vec{n}$. Comme $\left\|\vec{n}\right\|=\sqrt{1^2+0^2+3^2}=\sqrt{10}$ :

$$BH=\dfrac{1}{2}\left\|\vec{n}\right\|=\dfrac{\sqrt{10}}{2}.$$
