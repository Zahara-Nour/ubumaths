1. La droite $(CK)$ passe par $C(0\,;\,0\,;\,1)$ et a pour vecteur directeur $\overrightarrow{CK}\,\left(\dfrac{\sqrt{3}}{2}\,;\,\dfrac{3}{2}\,;\,-1\right)$. Elle a donc pour représentation paramétrique :

   $$\begin{cases}x=0+\tfrac{\sqrt{3}}{2}t\\
   y=0+\tfrac{3}{2}t\\
   z=1-t\end{cases},\ t\in\mathbb{R}$$

   C'est bien celle de l'énoncé.
2. Le repère est orthonormé et $M(t)$ a pour coordonnées $\left(\dfrac{\sqrt{3}}{2}t\,;\,\dfrac{3}{2}t\,;\,1-t\right)$. On calcule d'abord $OM(t)^2$ :

   $$\begin{array}{rcl}OM(t)^2&=&\dfrac{3}{4}t^2+\dfrac{9}{4}t^2+(1-t)^2\\
   &=&3t^2+1-2t+t^2\\
   &=&4t^2-2t+1\end{array}$$

   Une distance est positive, donc $OM(t)=\sqrt{4t^2-2t+1}$.
3.
   1. La fonction $f$ est de la forme $\sqrt{u}$, avec $u(t)=4t^2-2t+1$. Le discriminant de ce trinôme est $\Delta=(-2)^2-4\times4\times1=-12$. Il est négatif, donc $u(t)>0$ pour tout réel $t$.

      On utilise la formule $\left(\sqrt{u}\right)'=\dfrac{u'}{2\sqrt{u}}$. Pour tout réel $t$ :

      $$f'(t)=\dfrac{8t-2}{2\sqrt{4t^2-2t+1}}=\dfrac{4t-1}{\sqrt{4t^2-2t+1}}$$

      Le dénominateur est strictement positif, donc $f'(t)$ a le signe de $4t-1$ : négatif si $t<\dfrac{1}{4}$, positif si $t>\dfrac{1}{4}$.

      La fonction $f$ est donc strictement décroissante sur $\left]-\infty\,;\,\dfrac{1}{4}\right]$ et strictement croissante sur $\left[\dfrac{1}{4}\,;\,+\infty\right[$.
   2. D'après ces variations, $f$ atteint son minimum pour $t=\dfrac{1}{4}$, et seulement pour cette valeur.
4. Le projeté orthogonal de $O$ sur la droite $(CK)$ est le point de cette droite le plus proche de $O$. D'après la question 3, la distance $OM(t)$ est minimale pour $t=\dfrac{1}{4}$ : ce projeté est donc le point $M\left(\dfrac{1}{4}\right)$.

   On calcule ses coordonnées :

   - $x=\dfrac{\sqrt{3}}{2}\times\dfrac{1}{4}=\dfrac{\sqrt{3}}{8}$ ;
   - $y=\dfrac{3}{2}\times\dfrac{1}{4}=\dfrac{3}{8}$ ;
   - $z=1-\dfrac{1}{4}=\dfrac{3}{4}$.

   Ce sont les coordonnées de $H$ : le point $H$ est le projeté orthogonal de $O$ sur $(CK)$.
5. On montre que $H$ appartient à deux hauteurs du triangle $ABC$ : celle issue de $C$ et celle issue de $A$.

   **Le point $K$ est sur la droite $(AB)$.** On a $\overrightarrow{AB}\,\left(-2\sqrt{3}\,;\,2\,;\,0\right)$ et $\overrightarrow{AK}\,\left(-\dfrac{3\sqrt{3}}{2}\,;\,\dfrac{3}{2}\,;\,0\right).$ Donc $\overrightarrow{AK}\,=\dfrac{3}{4}\overrightarrow{AB}$ : les points $A$, $K$ et $B$ sont alignés. La droite $(CK)$, et donc le point $H$, sont dans le plan $(ABC)$.

   **La droite $(CK)$ est la hauteur issue de $C$.** On calcule :

   $$\overrightarrow{CK}\cdot\overrightarrow{AB}\,=\dfrac{\sqrt{3}}{2}\times\left(-2\sqrt{3}\right)+\dfrac{3}{2}\times2+0=0$$

   La droite $(CK)$ est donc perpendiculaire à $(AB)$. Elle passe par $C$ : c'est la hauteur issue de $C$, et $H$ est sur cette hauteur.

   **La droite $(AH)$ est la hauteur issue de $A$.** On a $\overrightarrow{AH}\,\left(-\dfrac{15\sqrt{3}}{8}\,;\,\dfrac{3}{8}\,;\,\dfrac{3}{4}\right)$ et $\overrightarrow{BC}\,(0\,;\,-2\,;\,1)$. Donc :

   $$\overrightarrow{AH}\cdot\overrightarrow{BC}\,=0+\dfrac{3}{8}\times(-2)+\dfrac{3}{4}\times1=0$$

   La droite $(AH)$ est dans le plan $(ABC)$, elle passe par $A$ et elle est perpendiculaire à $(BC)$ : c'est la hauteur issue de $A$.

   Le point $H$ est l'intersection de deux hauteurs du triangle $ABC$ : c'est son orthocentre.
6.
   1. On a $\overrightarrow{OH}\,\left(\dfrac{\sqrt{3}}{8}\,;\,\dfrac{3}{8}\,;\,\dfrac{3}{4}\right)$, $\overrightarrow{AB}\,\left(-2\sqrt{3}\,;\,2\,;\,0\right)$ et $\overrightarrow{AC}\,\left(-2\sqrt{3}\,;\,0\,;\,1\right)$. On calcule :

      $$\overrightarrow{OH}\cdot\overrightarrow{AB}\,=-\dfrac{6}{8}+\dfrac{6}{8}+0=0$$

      et

      $$\overrightarrow{OH}\cdot\overrightarrow{AC}\,=-\dfrac{6}{8}+0+\dfrac{3}{4}=0$$

      Les vecteurs $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires : la troisième coordonnée de $\overrightarrow{AB}$ est nulle, pas celle de $\overrightarrow{AC}$, et $\overrightarrow{AB}$ n'est pas nul.

      Le vecteur $\overrightarrow{OH}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. La droite $(OH)$ est donc orthogonale à ce plan.
   2. Le vecteur $\overrightarrow{OH}$ est normal au plan $(ABC)$, donc le vecteur $\vec{n}\,=8\,\overrightarrow{OH}$, de coordonnées $\left(\sqrt{3}\,;\,3\,;\,6\right)$, l'est aussi. Le plan a une équation de la forme :

      $$\sqrt{3}\,x+3y+6z+d=0$$

      Le point $C(0\,;\,0\,;\,1)$ appartient au plan, donc $6+d=0$, d'où $d=-6$. Une équation du plan $(ABC)$ est :

      $$\sqrt{3}\,x+3y+6z-6=0.$$
7. D'après la question 5, $(CK)$ est la hauteur issue de $C$ et $K$ est son pied sur $(AB)$. L'aire du triangle $ABC$ est donc $\dfrac{AB\times CK}{2}$. Or :

   - $AB=\sqrt{\left(-2\sqrt{3}\right)^2+2^2+0^2}=\sqrt{16}=4$ ;
   - $CK=\sqrt{\dfrac{3}{4}+\dfrac{9}{4}+1}=\sqrt{4}=2$.

   L'aire du triangle $ABC$ est $\dfrac{4\times2}{2}=4$ unités d'aire.
