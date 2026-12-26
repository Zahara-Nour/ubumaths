*Aucune justification n'était demandée. Voici comment trouver chaque réponse.*

1. **Réponse a) : isocèle rectangle en $A$.**

   On calcule les coordonnées $\overrightarrow{AB}\,(4\,;\,4\,;\,-2)$ et $\overrightarrow{AC}\,(4\,;\,-2\,;\,4)$. Le repère est orthonormé, donc :

   $$AB=\sqrt{4^2+4^2+(-2)^2}=\sqrt{36}=6$$

   De même, $AC=\sqrt{4^2+(-2)^2+4^2}=6$. Le triangle est isocèle en $A$. De plus :

   $$\begin{array}{rcl}\overrightarrow{AB}\,\cdot\overrightarrow{AC}&=&4\times4+4\times(-2)+(-2)\times4\\
   &=&16-8-8=0\end{array}$$

   Les vecteurs sont orthogonaux : le triangle est aussi rectangle en $A$.
2. **Réponse c) : $4x+y+z-21=0$.**

   On remplace $x$, $y$ et $z$ par les coordonnées des trois points dans $4x+y+z-21$ :

   – pour $B$ : $4\times3+6+3-21=0$ ;

   – pour $C$ : $4\times3+0+9-21=0$ ;

   – pour $D$ : $4\times8-3-8-21=0$.

   Les coordonnées de $B$, $C$ et $D$ vérifient l'équation. Ces trois points ne sont pas alignés, car $B$ et $C$ ont pour abscisse $3$, mais pas $D$. C'est donc bien une équation du plan $(BCD)$.

   *Pour les autres réponses :* $D$ ne vérifie pas l'équation a), et $C$ ne vérifie ni l'équation b), ni l'équation d).
3. **Réponse b) : $H(3\,;\,7\,;\,2)$.**

   Le vecteur $\vec{n}\,(1\,;\,-2\,;\,-2)$ est normal au plan $(ABC)$. La droite $(DH)$ est orthogonale à ce plan, donc elle passe par $D$ et est dirigée par $\vec{n}$ :

   $$\begin{cases}x=8+t\\
   y=-3-2t\\
   z=-8-2t\end{cases},\ t\in\mathbb{R}$$

   Le point $H$ est aussi dans le plan $(ABC)$. On remplace dans l'équation du plan :

   $$(8+t)-2(-3-2t)-2(-8-2t)+15=0$$

   On obtient $9t+45=0$, donc $t=-5$. Le point $H$ a pour coordonnées $(8-5\,;\,-3+10\,;\,-8+10)$, c'est-à-dire $(3\,;\,7\,;\,2)$.
4. **Réponse d) : non coplanaires.**

   **Pas parallèles.** On a $\overrightarrow{BC}\,(0\,;\,-6\,;\,6)$, et $\Delta$ est dirigée par $\vec{u}\,(1\,;\,-1\,;\,3)$. Ces vecteurs ne sont pas colinéaires : la première coordonnée de $\overrightarrow{BC}$ est nulle, pas celle de $\vec{u}$, et $\overrightarrow{BC}$ n'est pas nul. Les droites ne sont donc ni confondues, ni strictement parallèles.

   **Pas sécantes.** Une représentation paramétrique de $(BC)$ est :

   $$\begin{cases}x=3\\
   y=6-6k\\
   z=3+6k\end{cases},\ k\in\mathbb{R}$$

   Un point commun vérifie $5+t=3$, donc $t=-2$. Le point de $\Delta$ de paramètre $-2$ est $(3\,;\,5\,;\,-7)$. S'il était sur $(BC)$, on aurait $6-6k=5$, donc $k=\dfrac{1}{6}$, puis $z=3+1=4$. Or $z=-7$ : les droites n'ont aucun point commun.

   Les droites $(BC)$ et $\Delta$ ne sont ni parallèles, ni sécantes : elles ne sont pas coplanaires.
5. **Réponse b) : l'intersection est la droite $(AB)$.**

   Les vecteurs $(2\,;\,-1\,;\,2)$ et $(1\,;\,-2\,;\,-2)$ sont normaux à $\mathcal{P}$ et à $(ABC)$. Pour passer de la première coordonnée $1$ à $2$, on multiplie par $2$ ; mais $2\times(-2)=-4$, et non $-1$. Ces vecteurs ne sont donc pas colinéaires. Les plans sont sécants suivant une droite.

   On cherche quels points du plan $(ABC)$ sont aussi dans $\mathcal{P}$ :

   – pour $A$ : $2\times(-1)-2+2\times5-6=0$ ;

   – pour $B$ : $2\times3-6+2\times3-6=0$ ;

   – pour $C$ : $2\times3-0+2\times9-6=18$, qui n'est pas nul.

   Les points $A$ et $B$ sont dans les deux plans, pas le point $C$ : l'intersection est la droite $(AB)$.
