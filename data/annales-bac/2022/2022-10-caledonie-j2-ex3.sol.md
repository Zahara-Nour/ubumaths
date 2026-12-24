1. Dans le repère $(D\,;\vec{i},\vec{j},\vec{k})$, on lit :

   $$B(6\,;\,4\,;\,0),\quad E(0\,;\,4\,;\,4),$$

   ainsi que $F(6\,;\,4\,;\,4)$ et $G(6\,;\,0\,;\,4)$.
2. **Volume du parallélépipède.** Il vaut $DC\times DA\times DH=6\times4\times4=96$ unités de volume.

   **Volume de la pyramide.** Sa base est le rectangle $EFGH$, d'aire $6\times4=24$. La base est dans le plan d'équation $z=4$ et le sommet $S$ a pour cote $6$ : la hauteur vaut $6-4=2$. La formule rappelée est valable pour toute pyramide, donc :

   $$V=\dfrac{1}{3}\times24\times2=16$$

   **Comparaison.** Le volume total de la maison est $96+16=112$, et :

   $$\dfrac{16}{112}=\dfrac{1}{7}$$

   Le volume de la pyramide représente bien le septième du volume total.
3.
   1. On utilise deux vecteurs du plan $(EFS)$. Le vecteur $\overrightarrow{EF}$ a pour coordonnées $(6\,;\,0\,;\,0)$ et $\overrightarrow{ES}$ a pour coordonnées $(3\,;\,-2\,;\,2)$. Ils ne sont pas colinéaires, car la deuxième coordonnée de $\overrightarrow{EF}$ est nulle, pas celle de $\overrightarrow{ES}$, et $\overrightarrow{EF}$ n'est pas nul.

      On calcule les produits scalaires :

      $$\vec{n}\,\cdot\,\overrightarrow{EF}\,=0\times6+1\times0+1\times0=0$$

      et

      $$\vec{n}\,\cdot\,\overrightarrow{ES}\,=0\times3+1\times(-2)+1\times2=0$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(EFS)$ : il est normal à ce plan.
   2. Le vecteur $\vec{n}\,(0\,;\,1\,;\,1)$ est normal au plan $(EFS)$, qui a donc une équation de la forme :

      $$y+z+d=0$$

      Le point $E(0\,;\,4\,;\,4)$ appartient au plan, donc $4+4+d=0$, d'où $d=-8$. Une équation du plan $(EFS)$ est bien $y+z-8=0$.
4.
   1. La droite $(PQ)$ passe par $Q(2\,;\,3\,;\,5{,}5)$ et elle est dirigée par $\vec{k}\,(0\,;\,0\,;\,1)$. Une représentation paramétrique est donc :

      $$\begin{cases}x=2+0\times t\\
      y=3+0\times t\\
      z=5{,}5+1\times t\end{cases}\quad(t\in\mathbb{R})$$

      ce qui donne bien $x=2$, $y=3$ et $z=5{,}5+t$.
   2. Le point $P$ est l'intersection de la droite $(PQ)$ et du plan $(EFS)$. On remplace dans l'équation du plan :

      $$\begin{array}{rcl}3+(5{,}5+t)-8=0&\iff&t+0{,}5=0\\
      &\iff&t=-0{,}5\end{array}$$

      Alors $z=5{,}5-0{,}5=5$. Donc $P(2\,;\,3\,;\,5)$.
   3. Les points $P$ et $Q$ ont la même abscisse et la même ordonnée, donc :

      $$PQ=\sqrt{0^2+0^2+(5{,}5-5)^2}=0{,}5.$$
5. **Position relative.** La droite $(PQ)$ est dirigée par $\vec{k}\,(0\,;\,0\,;\,1)$ et la droite $\Delta$ par $\vec{v}\,(6\,;\,-4\,;\,4)$. Ces vecteurs ne sont pas colinéaires, car la première coordonnée de $\vec{k}$ est nulle, pas celle de $\vec{v}$. Les droites ne sont donc pas parallèles.

   On cherche un point commun. Tout point de $(PQ)$ vérifie $x=2$ et $y=3$. Sur $\Delta$, $x=2$ donne $-4+6s=2$, donc $s=1$. Pour $s=1$, on obtient :

   $$y=7-4=3\quad\text{et}\quad z=2+4=6$$

   Le point de coordonnées $(2\,;\,3\,;\,6)$ est donc sur $\Delta$. Il est aussi sur $(PQ)$, avec $t=0{,}5$. Les droites $(PQ)$ et $\Delta$ sont **sécantes** en ce point.

   **L'oiseau et l'antenne.** Sur le segment $[PQ]$, la cote $z$ est comprise entre $5$ et $5{,}5$. Le point d'intersection des deux droites a pour cote $6$ : il n'est pas sur le segment. **L'oiseau ne va donc pas percuter l'antenne** : il passe au-dessus.
