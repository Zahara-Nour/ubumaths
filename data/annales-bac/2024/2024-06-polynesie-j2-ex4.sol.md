1. On calcule les coordonnées de deux vecteurs :

   $$\overrightarrow{AB}\,(5\,;\,-1\,;\,-13)\quad\text{et}\quad\overrightarrow{AC}\,(2\,;\,-2\,;\,-10)$$

   Si ces vecteurs étaient colinéaires, il existerait un réel $k$ tel que $\overrightarrow{AC}\,=k\overrightarrow{AB}$. La deuxième coordonnée donnerait $k=2$. Mais alors la première coordonnée de $\overrightarrow{AC}$ serait $2\times5=10$, et non $2$.

   Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires : les points $A$, $B$ et $C$ ne sont pas alignés.
2.
   1. Le repère est orthonormé. On calcule deux produits scalaires :

      $$\vec{n}\,\cdot\overrightarrow{AB}\,=2\times5-3\times(-1)-13=0$$

      et :

      $$\vec{n}\,\cdot\overrightarrow{AC}\,=2\times2-3\times(-2)-10=0$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $\mathcal{P}$ : il est normal à $\mathcal{P}$.
   2. Le vecteur $\vec{n}\,(2\,;\,-3\,;\,1)$ est normal à $\mathcal{P}$, donc ce plan a une équation de la forme $2x-3y+z+d=0$.

      Le point $A(-1\,;\,-1\,;\,17)$ appartient à $\mathcal{P}$, donc $2\times(-1)-3\times(-1)+17+d=0$. On obtient $18+d=0$, d'où $d=-18$.

      Une équation cartésienne de $\mathcal{P}$ est bien $2x-3y+z-18=0$.
3.
   1. Les coefficients de $t$ dans la représentation paramétrique donnent un vecteur directeur de $d$ : $\vec{u}\,(3\,;\,1\,;\,4)$.
   2. Un point de $d$ a pour coordonnées $(3t+2\,;\,t+5\,;\,4t+1)$, avec $t$ réel. Il appartient à $\mathcal{P}$ lorsque ses coordonnées vérifient l'équation du plan :

      $$2(3t+2)-3(t+5)+(4t+1)-18=0$$

      On développe et on réduit : $7t-28=0$, donc $t=4$.

      On remplace $t$ par $4$. On obtient $x=3\times4+2=14$, puis $y=4+5=9$ et $z=4\times4+1=17$. Le point d'intersection est $E(14\,;\,9\,;\,17)$.
4. La droite $\Delta$ passe par $D$, est perpendiculaire à $\mathcal{P}$ et coupe $\mathcal{P}$ en $F$. Le point $F$ est donc le projeté orthogonal de $D$ sur $\mathcal{P}$, et la distance de $D$ au plan $\mathcal{P}$ est la longueur $DF$.

   On a $\overrightarrow{DF}\,(4\,;\,-6\,;\,2)$, donc :

   $$\begin{array}{rcl}DF&=&\sqrt{4^2+(-6)^2+2^2}\\
   &=&\sqrt{56}\\
   &=&\sqrt{4\times14}\\
   &=&2\sqrt{14}\end{array}$$

   L'unité du repère est la centaine de mètres : la distance de $D$ au plan $\mathcal{P}$ vaut $2\sqrt{14}$ centaines de mètres.
5. Le projeté orthogonal $F$ est le point du plan $\mathcal{P}$ le plus proche de $D$. Pour atteindre le plan, le drone doit donc parcourir au moins $2\sqrt{14}$ centaines de mètres. En mètres, cette distance est :

   $$200\sqrt{14}\approx748{,}3$$

   En $40$ secondes, à la vitesse de $18{,}6~\text{m.s}^{-1}$, il parcourt $18{,}6\times40=744$ mètres.

   Comme $744<748{,}3$, **le nouveau drone ne peut pas arriver à temps**, même par le trajet le plus court.
