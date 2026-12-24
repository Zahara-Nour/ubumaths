1. La droite $(d_1)$ passe par $A(1\,;\,2\,;\,-1)$ et a pour vecteur directeur $\vec{u}_1\,(1\,;\,2\,;\,0).$ Une représentation paramétrique est :

   $$\begin{cases}x=1+s\\
   y=2+2s\\
   z=-1\end{cases},\ s\in\mathbb{R}.$$
2. Deux droites sont non coplanaires lorsqu'elles ne sont ni parallèles, ni sécantes.
   - **Pas parallèles.** D'après sa représentation paramétrique, $(d_2)$ a pour vecteur directeur $\vec{u}_2\,(0\,;\,1\,;\,1).$ Les vecteurs $\vec{u}_1$ et $\vec{u}_2$ ne sont pas colinéaires : la première coordonnée de $\vec{u}_2$ est nulle, pas celle de $\vec{u}_1$, et $\vec{u}_2$ n'est pas nul.
   - **Pas sécantes.** Un point commun aux deux droites vérifie $z=-1$, car il est sur $(d_1).$ Sur $(d_2)$, $2+t=-1$ donne $t=-3$, donc $y=1-3=-2$ et $x=0.$ Mais sur $(d_1)$, $x=0$ donne $s=-1$, donc $y=2-2=0$, et $0\neq-2.$ Les deux droites n'ont donc aucun point commun.

   Les droites $(d_1)$ et $(d_2)$ sont bien non coplanaires.
3. On considère le vecteur $\vec{n}\,(-2\,;\,1\,;\,5).$ Le repère est orthonormé, donc :

   $$\vec{n}\,\cdot\vec{u}_1=-2\times1+1\times2+5\times0=0$$

   et

   $$\vec{n}\,\cdot\vec{w}=-2\times2+1\times(-1)+5\times1=0$$

   Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $\mathcal{P}$ : c'est un vecteur normal à $\mathcal{P}.$ Le plan a donc une équation de la forme :

   $$-2x+y+5z+d=0$$

   Le point $A(1\,;\,2\,;\,-1)$ appartient à $\mathcal{P}$, donc $-2+2-5+d=0$, d'où $d=5.$ Une équation cartésienne de $\mathcal{P}$ est bien $-2x+y+5z+5=0.$
4.
   1. La droite $(d_2)$ a pour vecteur directeur $\vec{u}_2\,(0\,;\,1\,;\,1)$, et :

      $$\vec{n}\,\cdot\vec{u}_2=-2\times0+1\times1+5\times1=6$$

      Ce produit scalaire n'est pas nul : $\vec{u}_2$ n'est pas orthogonal au vecteur normal $\vec{n}$, donc $(d_2)$ n'est pas parallèle à $\mathcal{P}.$ La droite $(d_2)$ et le plan $\mathcal{P}$ sont sécants.
   2. On vérifie que le point de coordonnées $\left(0\,;\,-\dfrac{5}{3}\,;\,-\dfrac{2}{3}\right)$ appartient à $(d_2)$ et à $\mathcal{P}.$

      **Il appartient à $(d_2).$** On prend $t=-\dfrac{8}{3}$ dans la représentation paramétrique. On obtient $x=0$, puis :

      $$y=1-\dfrac{8}{3}=-\dfrac{5}{3}$$

      et

      $$z=2-\dfrac{8}{3}=-\dfrac{2}{3}$$

      **Il appartient à $\mathcal{P}.$** On remplace $x$, $y$ et $z$ par ces coordonnées dans l'équation du plan :

      $$\begin{array}{rcl}-2x+y+5z+5&=&0-\frac{5}{3}-\frac{10}{3}+5\\
      &=&-5+5\\
      &=&0\end{array}$$

      Or $(d_2)$ et $\mathcal{P}$ n'ont qu'un seul point commun, $F.$ Donc $F$ a bien pour coordonnées $\left(0\,;\,-\dfrac{5}{3}\,;\,-\dfrac{2}{3}\right).$
5.
   1. Le point $E$ appartient à $(d_1)$ et le point $F$ appartient à $(d_2).$ Ces deux points, distincts, sont sur la droite $(\delta)$, donc $(EF)$ est la droite $(\delta)$, de vecteur directeur $\vec{w}\,(2\,;\,-1\,;\,1).$ Or :

      $$\vec{w}\,\cdot\vec{u}_1=2\times1+(-1)\times2+1\times0=0$$

      et

      $$\vec{w}\,\cdot\vec{u}_2=2\times0+(-1)\times1+1\times1=0$$

      La droite $(EF)$ est donc orthogonale à $(d_1)$ et à $(d_2).$ Par définition, $EF$ est la distance entre les droites $(d_1)$ et $(d_2).$
   2. Le vecteur $\overrightarrow{EF}$ a pour coordonnées $\left(\dfrac{2}{3}\,;\,-\dfrac{1}{3}\,;\,\dfrac{1}{3}\right).$ Donc :

      $$EF=\sqrt{\dfrac{4}{9}+\dfrac{1}{9}+\dfrac{1}{9}}=\sqrt{\dfrac{6}{9}}=\dfrac{\sqrt{6}}{3}$$

      La distance entre les droites $(d_1)$ et $(d_2)$ est $\dfrac{\sqrt{6}}{3}.$
