**Affirmation 1 : vraie.**

On vérifie d'abord que les points $A$, $C$ et $D$ définissent un plan. On a $\overrightarrow{AC}\,(2\,;\,4\,;\,1)$ et $\overrightarrow{AD}\,(-2\,;\,0\,;\,4)$. Ces vecteurs ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{AD}$ est nulle, pas celle de $\overrightarrow{AC}$, et $\overrightarrow{AD}$ n'est pas nul. Les trois points ne sont donc pas alignés.

L'équation $8x-5y+4z-16=0$ est celle d'un plan. On remplace par les coordonnées de chaque point :

- pour $A$ : $8\times2-0+0-16=0$ ;
- pour $C$ : $8\times4-5\times4+4\times1-16=0$ ;
- pour $D$ : $0-0+4\times4-16=0$.

Les points $A$, $C$ et $D$ appartiennent tous les trois à ce plan : c'est le plan $\mathcal{P}$ qu'ils définissent.

**Affirmation 2 : fausse.**

D'après l'affirmation 1, le plan $(ACD)$ a pour équation $8x-5y+4z-16=0$. On remplace par les coordonnées de $B(0\,;\,4\,;\,3)$ :

$$8\times0-5\times4+4\times3-16=-24$$

Ce nombre n'est pas nul, donc $B$ n'appartient pas au plan $(ACD)$. Les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires.

**Affirmation 3 : vraie.**

La droite $(AC)$ passe par $A(2\,;\,0\,;\,0)$ et a pour vecteur directeur $\overrightarrow{AC}\,(2\,;\,4\,;\,1)$. La droite $(BH)$ passe par $B(0\,;\,4\,;\,3)$ et a pour vecteur directeur $\overrightarrow{BH}\,(-1\,;\,-3\,;\,-1)$. Des représentations paramétriques de ces droites sont, pour $(AC)$ :

$$\begin{cases}x=2+2t\\
y=4t\\
z=t\end{cases}\quad\text{où }t\in\mathbb{R}$$

et pour $(BH)$ :

$$\begin{cases}x=-s\\
y=4-3s\\
z=3-s\end{cases}\quad\text{où }s\in\mathbb{R}$$

Un point commun aux deux droites correspond à un couple $(t\,;\,s)$ tel que :

$$\begin{cases}2+2t=-s\\
4t=4-3s\\
t=3-s\end{cases}$$

On remplace $t$ par $3-s$ dans la première équation : $2+6-2s=-s$, donc $s=8$, puis $t=3-8=-5$.

On vérifie la deuxième équation : $4t=-20$ et $4-3s=4-24=-20$. Elle est vérifiée.

Les deux droites ont donc un unique point commun, de coordonnées $(-8\,;\,-20\,;\,-5)$ : elles sont sécantes.

**Affirmation 4 : vraie.**

On vérifie les deux conditions qui définissent le projeté orthogonal.

- **$H$ appartient au plan $(ABC)$.** On remplace par ses coordonnées : $-1-1+2\times2-2=0$.
- **La droite $(DH)$ est orthogonale au plan $(ABC)$.** D'après son équation, ce plan a pour vecteur normal $\vec{n}\,(1\,;\,-1\,;\,2)$. Or $\overrightarrow{DH}\,(-1\,;\,1\,;\,-2)$, donc $\overrightarrow{DH}\,=-\vec{n}$ : ces vecteurs sont colinéaires.

Le point $H$ est donc bien le projeté orthogonal de $D$ sur le plan $(ABC)$.
