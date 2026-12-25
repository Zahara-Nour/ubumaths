On traduit chaque orthogonalité par un produit scalaire nul. Pour prouver qu'une droite est orthogonale à un plan, on la compare à deux droites sécantes de ce plan.

1. **Si les deux hauteurs se coupent en ~H~.** Le vecteur $\overrightarrow{AH}$ est orthogonal à tout vecteur du plan $(BCD)$, et $\overrightarrow{BH}$ à tout vecteur du plan $(ACD)$. Donc $\overrightarrow{AH}\cdot\overrightarrow{CD}=0$ et $\overrightarrow{BH}\cdot\overrightarrow{CD}=0$. Par différence :

   $$\overrightarrow{AB}\cdot\overrightarrow{CD}=\overrightarrow{AH}\cdot\overrightarrow{CD}-\overrightarrow{BH}\cdot\overrightarrow{CD}=0$$

   Les droites $(AB)$ et $(CD)$ sont orthogonales.

   **Si $(AB)$ et $(CD)$ sont orthogonales.** Le plan ~P~ passant par ~A~ et de vecteur normal $\overrightarrow{CD}$ est l'ensemble des points ~M~ tels que $\overrightarrow{AM}\cdot\overrightarrow{CD}=0$. Il contient donc ~B~. Les hauteurs issues de ~A~ et de ~B~ sont orthogonales à $(CD)$ et passent par un point de ~P~ : elles sont contenues dans ~P~.

   Si elles étaient parallèles, un vecteur directeur commun serait normal aux plans $(BCD)$ et $(ACD)$. Ces plans seraient parallèles, avec la droite $(CD)$ en commun, donc confondus : impossible, car ~A~, ~B~, ~C~ et ~D~ ne sont pas coplanaires. Les deux hauteurs sont dans un même plan et ne sont pas parallèles, donc elles se coupent.

   **Les hauteurs issues de ~A~ et de ~B~ se coupent si et seulement si $(AB)$ et $(CD)$ sont orthogonales.**

2. On pose $\vec{b}=\overrightarrow{AB}$, $\vec{c}=\overrightarrow{AC}$ et $\vec{d}=\overrightarrow{AD}$. La somme est égale à :

   $$\begin{align*} &\vec{b}\cdot(\vec{d}-\vec{c})+\vec{c}\cdot(\vec{b}-\vec{d})+\vec{d}\cdot(\vec{c}-\vec{b}) \\ &=\vec{b}\cdot\vec{d}-\vec{b}\cdot\vec{c}+\vec{c}\cdot\vec{b} \\ &\ \ \ -\vec{c}\cdot\vec{d}+\vec{d}\cdot\vec{c}-\vec{d}\cdot\vec{b} \\ &=0 \end{align*}$$

   **Si deux de ces produits scalaires sont nuls, le troisième l'est aussi** : les arêtes opposées sont alors toutes orthogonales.

   D'après la question 1), les hauteurs issues de ~A~ et de ~B~ se coupent en un point ~H~. On a $\overrightarrow{AH}\cdot\overrightarrow{BD}=0$ et $\overrightarrow{BH}\cdot\overrightarrow{AD}=0$, donc :

   $$\begin{align*} \overrightarrow{CH}\cdot\overrightarrow{BD} &= \overrightarrow{CA}\cdot\overrightarrow{BD}+\overrightarrow{AH}\cdot\overrightarrow{BD}=0 \\ \overrightarrow{CH}\cdot\overrightarrow{AD} &= \overrightarrow{CB}\cdot\overrightarrow{AD}+\overrightarrow{BH}\cdot\overrightarrow{AD}=0 \end{align*}$$

   Les vecteurs $\overrightarrow{BD}$ et $\overrightarrow{AD}$ ne sont pas colinéaires : $\overrightarrow{CH}$ est orthogonal au plan $(ABD)$, et ~H~ est sur la hauteur issue de ~C~. De même, $\overrightarrow{AH}\cdot\overrightarrow{BC}=0$ et $\overrightarrow{BH}\cdot\overrightarrow{AC}=0$, donc :

   $$\begin{align*} \overrightarrow{DH}\cdot\overrightarrow{BC} &= \overrightarrow{DA}\cdot\overrightarrow{BC}+\overrightarrow{AH}\cdot\overrightarrow{BC}=0 \\ \overrightarrow{DH}\cdot\overrightarrow{AC} &= \overrightarrow{DB}\cdot\overrightarrow{AC}+\overrightarrow{BH}\cdot\overrightarrow{AC}=0 \end{align*}$$

   Les vecteurs $\overrightarrow{BC}$ et $\overrightarrow{AC}$ ne sont pas colinéaires : ~H~ est sur la hauteur issue de ~D~. **Les quatre hauteurs passent par ~H~.**

3. On calcule :

   $$\overrightarrow{AB}\begin{pmatrix}5\\0\\0\end{pmatrix},\ \overrightarrow{CD}\begin{pmatrix}0\\-1\\2\end{pmatrix}$$

   $$\overrightarrow{AC}\begin{pmatrix}2\\3\\0\end{pmatrix},\ \overrightarrow{BD}\begin{pmatrix}-3\\2\\2\end{pmatrix}$$

   Donc $\overrightarrow{AB}\cdot\overrightarrow{CD}=0$ et $\overrightarrow{AC}\cdot\overrightarrow{BD}=-6+6=0$. **D'après la question 2), les quatre hauteurs ont un point commun ~H~.**

   Les points ~A~, ~B~ et ~C~ ont une troisième coordonnée nulle, donc le vecteur $\vec{k}\begin{pmatrix}0\\0\\1\end{pmatrix}$ est normal au plan $(ABC)$. Il dirige la hauteur issue de ~D~ : $H(0\,;2\,;z)$. De plus, $\overrightarrow{CH}\begin{pmatrix}0\\-1\\z\end{pmatrix}$ est orthogonal à $\overrightarrow{AD}\begin{pmatrix}2\\2\\2\end{pmatrix}$, donc ~-2+2z=0~ et ~z=1~. **Le point commun est $H(0\,;2\,;1)$.**

4. On prend trois arêtes consécutives d'un cube d'arête ~1~, deux à deux orthogonales : $E(0\,;0\,;0)$, $F(1\,;0\,;0)$, $G(1\,;1\,;0)$ et $K(1\,;1\,;1)$. Ces points ne sont pas coplanaires. On a $\overrightarrow{EG}\begin{pmatrix}1\\1\\0\end{pmatrix}$ et $\overrightarrow{FK}\begin{pmatrix}0\\1\\1\end{pmatrix}$, donc $\overrightarrow{EG}\cdot\overrightarrow{FK}=1$ : les arêtes opposées $[EG]$ et $[FK]$ ne sont pas orthogonales. D'après la question 1), les hauteurs issues de ~E~ et de ~G~ ne se coupent pas. **Les quatre hauteurs du tétraèdre ~EFGK~ n'ont pas de point commun.**
