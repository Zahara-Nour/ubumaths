1. On calcule les coordonnées de trois vecteurs : $\overrightarrow{AB}\,(3\,;\,3\,;\,3)$, $\overrightarrow{AC}\,(3\,;\,0\,;\,-3)$ et $\overrightarrow{AD}\,(-3\,;\,6\,;\,-3).$

   Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{AC}$ est nulle, pas celle de $\overrightarrow{AB}$, et $\overrightarrow{AC}$ n'est pas nul.

   Si les quatre points étaient coplanaires, il existerait donc deux réels $a$ et $b$ tels que $\overrightarrow{AD}\,=\,a\,\overrightarrow{AB}\;+\;b\,\overrightarrow{AC}$, c'est-à-dire :

   $$\begin{cases}3a+3b=-3\\
   3a=6\\
   3a-3b=-3\end{cases}$$

   La deuxième ligne donne $a=2$. La première donne alors $b=-3$ et la troisième $b=3$ : c'est impossible.

   Les points $A$, $B$, $C$ et $D$ ne sont pas coplanaires.
2.
   1. On calcule le produit scalaire de $\overrightarrow{AB}$ et $\overrightarrow{AC}$ :

      $$3\times3+3\times0+3\times(-3)=0$$

      Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ sont orthogonaux : le triangle $ABC$ est rectangle en $A.$
   2. On calcule le produit scalaire de $\overrightarrow{AD}$ et $\overrightarrow{AB}$ :

      $$-3\times3+6\times3+(-3)\times3=0$$

      puis celui de $\overrightarrow{AD}$ et $\overrightarrow{AC}$ :

      $$-3\times3+6\times0+(-3)\times(-3)=0$$

      Le vecteur $\overrightarrow{AD}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. La droite $(AD)$ est donc perpendiculaire au plan $(ABC).$
   3. On prend pour base le triangle $ABC$. D'après la question précédente, la hauteur correspondante est $AD$. On calcule les longueurs :

      $$\begin{array}{l}AB=\sqrt{9+9+9}=3\sqrt{3}\\
      AC=\sqrt{9+0+9}=3\sqrt{2}\\
      AD=\sqrt{9+36+9}=3\sqrt{6}\end{array}$$

      Le triangle $ABC$ est rectangle en $A$, donc son aire est :

      $$\mathcal{A}=\dfrac{AB\times AC}{2}=\dfrac{3\sqrt{3}\times3\sqrt{2}}{2}=\dfrac{9\sqrt{6}}{2}$$

      Le volume du tétraèdre est donc :

      $$V=\dfrac{1}{3}\times\dfrac{9\sqrt{6}}{2}\times3\sqrt{6}=\dfrac{9\times6}{2}=27.$$

      Le tétraèdre $ABCD$ a pour volume $27$ unités de volume.
3.
   1. On a $\overrightarrow{BH}\,(-1\,;\,-1\,;\,-4)$, $\overrightarrow{BC}\,(0\,;\,-3\,;\,-6)$ et $\overrightarrow{BD}\,(-6\,;\,3\,;\,-6)$. On cherche $\alpha$ et $\beta$ tels que :

      $$\begin{cases}-6\beta=-1\\
      -3\alpha+3\beta=-1\\
      -6\alpha-6\beta=-4\end{cases}$$

      La première ligne donne $\beta=\tfrac{1}{6}$. La deuxième devient $-3\alpha+\tfrac{1}{2}=-1$, donc $\alpha=\tfrac{1}{2}$. La troisième est alors vérifiée : $-6\times\tfrac{1}{2}-6\times\tfrac{1}{6}=-4.$

      Les réels $\alpha=\dfrac{1}{2}$ et $\beta=\dfrac{1}{6}$ conviennent :

      $$\overrightarrow{BH}\,=\,\dfrac{1}{2}\overrightarrow{BC}\;+\;\dfrac{1}{6}\overrightarrow{BD}.$$
   2. On vérifie deux conditions.

      **Le point $H$ appartient au plan $(BCD)$.** C'est ce que montre la question précédente : $\overrightarrow{BH}$ est une combinaison linéaire de $\overrightarrow{BC}$ et $\overrightarrow{BD}.$

      **La droite $(AH)$ est orthogonale au plan $(BCD)$.** On a $\overrightarrow{AH}\,(2\,;\,2\,;\,-1)$. Son produit scalaire avec $\overrightarrow{BC}$ est :

      $$2\times0+2\times(-3)+(-1)\times(-6)=0$$

      et son produit scalaire avec $\overrightarrow{BD}$ est :

      $$2\times(-6)+2\times3+(-1)\times(-6)=0$$

      Les vecteurs $\overrightarrow{BC}$ et $\overrightarrow{BD}$ ne sont pas colinéaires, car $B$, $C$ et $D$ ne sont pas alignés (sinon $A$, $B$, $C$ et $D$ seraient coplanaires). Donc $\overrightarrow{AH}$ est normal au plan $(BCD).$

      Le point $H$ est bien le projeté orthogonal de $A$ sur le plan $(BCD).$
   3. La distance du point $A$ au plan $(BCD)$ est la longueur $AH$ :

      $$AH=\sqrt{2^2+2^2+(-1)^2}=\sqrt{9}=3.$$
4. On calcule le volume du tétraèdre d'une autre façon, avec le triangle $BCD$ pour base. La hauteur correspondante est $AH=3$, donc :

   $$V=\dfrac{1}{3}\times\;\text{aire}(BCD)\times3=\;\text{aire}(BCD)$$

   Or $V=27$ d'après la question 2. c). L'aire du triangle $BCD$ est donc de $27$ unités d'aire.
