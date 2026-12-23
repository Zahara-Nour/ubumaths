On lit sur sa représentation paramétrique que la droite $D$ a pour vecteur directeur $\vec{u}\,(-1\,;\,3\,;\,4)$.

1. **Affirmation vraie.**

   La droite $D'$ a pour vecteur directeur $\vec{u'}\,(2\,;\,-6\,;\,-8)$. Or $\vec{u'}=-2\vec{u}$ : les deux vecteurs directeurs sont colinéaires. Les droites $D$ et $D'$ sont donc parallèles.
2. **Affirmation fausse.**

   Si $D$ était orthogonale au plan $(ABC)$, son vecteur directeur $\vec{u}$ serait orthogonal à tous les vecteurs de ce plan, en particulier à $\overrightarrow{AB}(3\,;\,0\,;\,-5)$. Or, dans le repère orthonormé :

   $$\vec{u}\cdot\overrightarrow{AB}=-1\times3+3\times0+4\times(-5)=-23$$

   Ce produit scalaire n'est pas nul. La droite $D$ n'est donc pas orthogonale au plan $(ABC)$.
3. **Affirmation fausse.**

   Les droites $D$ et $\Delta$ ont un point commun s'il existe des réels $t$ et $t'$ tels que :

   $$\begin{cases}3-t=-4+2t'\\
   -2+3t=1-3t'\\
   1+4t=2+t'\end{cases}$$

   La première équation donne $t=7-2t'$. On remplace dans la deuxième :

   $$-2+3(7-2t')=1-3t'$$

   c'est-à-dire $19-6t'=1-3t'$, donc $3t'=18$ et $t'=6$.

   Alors $t=7-2\times6=-5$. On vérifie la troisième équation : $1+4\times(-5)=-19$, mais $2+6=8$. Elle n'est pas vérifiée : le système n'a pas de solution.

   Les droites $D$ et $\Delta$ n'ont aucun point commun : elles ne sont pas sécantes.
4. **Affirmation vraie.**

   Il faut vérifier que $F$ appartient à $P$ et que $\overrightarrow{EF}$ est normal à $P$.

   - Avec les coordonnées de $F$ : $2\times(-3)-3\times(-3)+3-6=0$. Donc $F$ appartient à $P$.
   - Le repère est orthonormé, donc le plan $P$ a pour vecteur normal $\vec{n}\,(2\,;\,-3\,;\,1)$. Or $\overrightarrow{EF}$ a pour coordonnées $(-3+5\,;\,-3-0\,;\,3-2)$, c'est-à-dire $(2\,;\,-3\,;\,1)$ : $\overrightarrow{EF}=\vec{n}$.

   La droite $(EF)$ est donc orthogonale à $P$ et coupe $P$ en $F$ : $F$ est le projeté orthogonal de $E$ sur $P$.
5. **Affirmation fausse.**

   Le plan $P'$ a pour vecteur normal $\vec{n'}\,(-3\,;\,1\,;\,-a^2)$. La droite $D$ est parallèle à $P'$ si, et seulement si, $\vec{u}\cdot\vec{n'}=0$. On calcule :

   $$\begin{array}{rcl}\vec{u}\cdot\vec{n'}&=&-1\times(-3)+3\times1+4\times\left(-a^2\right)\\
   &=&6-4a^2\end{array}$$

   Ce produit scalaire est nul si, et seulement si, $a^2=\dfrac{3}{2}$. Cette équation a deux solutions :

   $$a=\sqrt{\dfrac{3}{2}}\quad\text{ou}\quad a=-\sqrt{\dfrac{3}{2}}$$

   Il existe donc deux valeurs de $a$ qui conviennent, et non une seule.
