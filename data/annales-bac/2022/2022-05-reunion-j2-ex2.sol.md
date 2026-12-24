1.
   1. La face $ADHE$ du cube est un carré, dont $[AH]$ et $[ED]$ sont les diagonales. Or les diagonales d'un carré sont perpendiculaires. Donc les droites $(AH)$ et $(ED)$ sont perpendiculaires.
   2. La face $EFGH$ est un carré, donc $(GH)$ est perpendiculaire à $(EH)$. La face $DCGH$ est un carré, donc $(GH)$ est perpendiculaire à $(DH)$.

      Les droites $(EH)$ et $(DH)$ sont deux droites sécantes du plan $(EDH)$. La droite $(GH)$ est orthogonale à ces deux droites, donc elle est orthogonale au plan $(EDH)$.
   3. La droite $(GH)$ est orthogonale au plan $(EDH)$, donc à toutes les droites de ce plan. En particulier, $(GH)$ est orthogonale à $(ED)$.

      D'après la question a), $(ED)$ est aussi orthogonale à $(AH)$.

      Les droites $(AH)$ et $(GH)$ sont deux droites du plan $(AGH)$, sécantes en $H$. Donc la droite $(ED)$ est orthogonale au plan $(AGH)$.
2. Dans le repère choisi, $E(0\,;\,0\,;\,1)$ et $D(0\,;\,1\,;\,0)$, donc $\overrightarrow{ED}\,(0\,;\,1\,;\,-1)$.

   D'après la question 1.c., le vecteur $\overrightarrow{ED}$ est normal au plan $(AGH)$. Ce plan a donc une équation de la forme :

   $$y-z+d=0$$

   Le point $A(0\,;\,0\,;\,0)$ appartient au plan, donc $d=0$. Une équation cartésienne du plan $(AGH)$ est bien $y-z=0$.
3.
   1. La droite $(EL)$ passe par $E(0\,;\,0\,;\,1)$ et a pour vecteur directeur $\overrightarrow{EL}$, de coordonnées $\left(\dfrac{2}{3}\,;\,1\,;\,-1\right)$. Une représentation paramétrique est :

      $$\begin{cases}x=\tfrac{2}{3}t\\
      y=t\\
      z=1-t\end{cases}\quad(t\in\mathbb{R})$$
   2. On remplace $y$ et $z$ dans l'équation du plan $(AGH)$ :

      $$\begin{array}{rcl}t-(1-t)=0&\iff&2t=1\\
      &\iff&t=\tfrac{1}{2}\end{array}$$

      Il y a une seule solution : la droite $(EL)$ coupe le plan $(AGH)$ en un unique point. Pour $t=\dfrac{1}{2}$, on obtient le point de coordonnées :

      $$\left(\dfrac{1}{3}\,;\,\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$$
   3. On vérifie deux conditions.

      **Le point $K$ appartient au plan $(AGH)$.** En effet, $\dfrac{1}{2}-\dfrac{1}{2}=0$.

      **Le vecteur $\overrightarrow{LK}$ est normal au plan $(AGH)$.** Ses coordonnées sont $\left(0\,;\,-\dfrac{1}{2}\,;\,\dfrac{1}{2}\right)$, donc :

      $$\overrightarrow{LK}\,=-\dfrac{1}{2}\overrightarrow{ED}$$

      Le vecteur $\overrightarrow{LK}$ est colinéaire au vecteur normal $\overrightarrow{ED}$ : il est normal au plan.

      Donc $K$ est le projeté orthogonal de $L$ sur le plan $(AGH)$.
   4. La distance du point $L$ au plan $(AGH)$ est la distance $LK$, car $K$ est le projeté orthogonal de $L$ sur ce plan. Le repère est orthonormé, donc :

      $$\begin{array}{rcl}LK&=&\sqrt{0^2+\left(-\tfrac{1}{2}\right)^2+\left(\tfrac{1}{2}\right)^2}\\
      &=&\sqrt{\tfrac{1}{2}}\\
      &=&\dfrac{\sqrt{2}}{2}.\end{array}$$
   5. On choisit pour base le triangle $AGH$. La hauteur correspondante est alors $LK=\dfrac{\sqrt{2}}{2}$.

      **Aire de la base.** La droite $(GH)$ est orthogonale au plan $(EDH)$, qui contient la droite $(AH)$. Le triangle $AGH$ est donc rectangle en $H$. On a $GH=1$, et $AH=\sqrt{2}$ car $[AH]$ est une diagonale d'un carré de côté $1$. Donc :

      $$\text{aire}(AGH)=\dfrac{GH\times AH}{2}=\dfrac{\sqrt{2}}{2}$$

      **Volume.** On applique la formule :

      $$V=\dfrac{1}{3}\times\dfrac{\sqrt{2}}{2}\times\dfrac{\sqrt{2}}{2}$$

      Or $\dfrac{\sqrt{2}}{2}\times\dfrac{\sqrt{2}}{2}=\dfrac{1}{2}$, donc $V=\dfrac{1}{6}$ unité de volume.
