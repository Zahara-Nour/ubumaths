1. **Affirmation 1 : vraie.**

   La droite donnée a pour vecteur directeur $\vec{u}\,(-2\,;\,-1\,;\,3)$.

   On calcule $\overrightarrow{AB}(4\,;\,2\,;\,-6)$. On constate que $\overrightarrow{AB}=-2\,\vec{u}$ : $\vec{u}$ est donc aussi un vecteur directeur de $(AB)$.

   De plus, pour $t=0$, on obtient le point de coordonnées $(3\,;\,2\,;\,-1)$, c'est-à-dire $B$.

   La droite donnée passe par $B$ et a la même direction que $(AB)$ : c'est la droite $(AB)$.

   **Affirmation 2 : fausse.**

   Un vecteur normal au plan $(OAB)$ est orthogonal à tous les vecteurs de ce plan, en particulier à $\overrightarrow{OB}(3\,;\,2\,;\,-1)$. Or :

   $$\vec{n}\cdot\overrightarrow{OB}=5\times3+(-2)\times2+1\times(-1)=10$$

   Ce produit scalaire n'est pas nul, donc $\vec{n}$ n'est pas normal au plan $(OAB)$.
2. **Affirmation 3 : fausse.**

   La droite $d$ a pour vecteur directeur $\vec{v}\,(1\,;\,-1\,;\,2)$ et la droite $d'$ a pour vecteur directeur $\vec{w}\,(4\,;\,4\,;\,-6)$. Si $\vec{w}$ était égal à $\lambda\vec{v}$, on aurait $\lambda=4$ d'après la première coordonnée et $\lambda=-4$ d'après la deuxième : c'est impossible. Les vecteurs ne sont pas colinéaires, donc les droites ne sont pas parallèles.

   On cherche si elles ont un point commun :

   $$\begin{cases}15+k=1+4s\\
   8-k=2+4s\\
   -6+2k=1-6s\end{cases}$$

   En additionnant les deux premières équations, on obtient $23=3+8s$, donc $s=\dfrac{5}{2}$. La première équation donne alors $k=1+10-15=-4$.

   On vérifie la troisième équation : $-6+2\times(-4)=-14$ et $1-6\times\dfrac{5}{2}=-14$. Elle est bien vérifiée.

   Les droites $d$ et $d'$ sont donc sécantes au point de coordonnées $(11\,;\,12\,;\,-14)$. Deux droites sécantes sont coplanaires.
3. **Affirmation 4 : vraie.**

   On note $H$ le projeté orthogonal de $C$ sur $\mathcal{P}$. La distance du point $C$ au plan $\mathcal{P}$ est $CH$.

   Le plan $\mathcal{P}$ a pour vecteur normal $\vec{m}\,(1\,;\,-1\,;\,1)$. La droite $(CH)$ est orthogonale à $\mathcal{P}$ et passe par $C(2\,;\,-1\,;\,2)$. Elle a donc pour représentation paramétrique :

   $$\begin{cases}x=2+t\\
   y=-1-t\\
   z=2+t\end{cases}\quad\text{où }t\in\mathbb{R}$$

   Le point $H$ est l'intersection de cette droite et de $\mathcal{P}$ :

   $$(2+t)-(-1-t)+(2+t)+1=0$$

   Cette équation s'écrit $3t+6=0$, donc $t=-2$.

   Donc $\overrightarrow{CH}=-2\,\vec{m}$. Comme $\lVert \vec{m}\rVert=\sqrt{1^2+(-1)^2+1^2}=\sqrt{3}$ :

   $$CH=2\lVert \vec{m}\rVert=2\sqrt{3}.$$
