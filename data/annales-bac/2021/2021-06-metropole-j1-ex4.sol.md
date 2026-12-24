1. La droite $d$ passe par $O(0\,;\,0\,;\,0)$ et a pour vecteur directeur $\vec{u}\,(1\,;\,1\,;\,0)$. Une représentation paramétrique de $d$ est donc :

   $$\begin{cases}x=t\\
   y=t\\
   z=0\end{cases}\quad\text{où }t\in\mathbb{R}$$
2.
   1. Le repère est orthonormé. Avec $A(1\,;\,3\,;\,2)$ et $M(t\,;\,t\,;\,0)$ :

      $$AM^2=(t-1)^2+(t-3)^2+(0-2)^2$$

      On développe chaque carré :

      $$\begin{array}{rcl}AM^2&=&t^2-2t+1+t^2-6t+9+4\\
      &=&2t^2-8t+14.\end{array}$$
   2. On cherche pour quelle valeur de $t$ le carré $AM^2$ est minimal. On pose $f(t)=2t^2-8t+14$ pour tout réel $t$. Cette fonction est dérivable sur $\mathbb{R}$ et :

      $$f'(t)=4t-8=4(t-2)$$

      Donc $f'(t)$ est négatif si $t\leqslant2$ et positif si $t\geqslant2$. La fonction $f$ est décroissante sur $]{-}\infty\,;\,2]$, puis croissante sur $[2\,;\,+\infty[$. Elle atteint son minimum en $t=2$, et seulement en $2$.

      Ainsi $AM^2$ est minimal pour $t=2$, donc la distance $AM$ aussi. Le point de $d$ obtenu pour $t=2$ a pour coordonnées $(2\,;\,2\,;\,0)$ : c'est bien $M_0$.
3. On calcule les coordonnées de $\overrightarrow{AM_0}$ :

   $$\overrightarrow{AM_0}\,(2-1\,;\,2-3\,;\,0-2)$$

   donc $\overrightarrow{AM_0}\,(1\,;\,-1\,;\,-2)$. Un vecteur directeur de $d$ est $\vec{u}\,(1\,;\,1\,;\,0)$. Le repère est orthonormé, donc :

   $$\overrightarrow{AM_0}\,\cdot\,\vec{u}=1\times1+(-1)\times1+(-2)\times0=0$$

   Les vecteurs directeurs des deux droites sont orthogonaux : les droites $(AM_0)$ et $d$ sont orthogonales.
4. On montre que $M_0$ est le projeté orthogonal de $O$ sur le plan $(AA'M_0)$. Pour cela, on vérifie que $\overrightarrow{OM_0}\,(2\,;\,2\,;\,0)$ est orthogonal à deux vecteurs non colinéaires de ce plan, $\overrightarrow{AA'}\,(0\,;\,0\,;\,-2)$ et $\overrightarrow{A'M_0}\,(1\,;\,-1\,;\,0)$.

   Ces deux vecteurs ne sont pas colinéaires : la première coordonnée de $\overrightarrow{AA'}$ est nulle, pas celle de $\overrightarrow{A'M_0}$, et $\overrightarrow{AA'}$ n'est pas nul. On calcule les deux produits scalaires :

   $$\overrightarrow{OM_0}\,\cdot\,\overrightarrow{AA'}\,=2\times0+2\times0+0\times(-2)=0$$

   et :

   $$\overrightarrow{OM_0}\,\cdot\,\overrightarrow{A'M_0}\,=2\times1+2\times(-1)+0=0$$

   La droite $(OM_0)$ est donc orthogonale au plan $(AA'M_0)$. Comme $M_0$ appartient à ce plan, $M_0$ est le projeté orthogonal de $O$ sur le plan $(AA'M_0)$.

   Or le projeté orthogonal d'un point sur un plan est le point du plan le plus proche de ce point. Donc $M_0$ est le point du plan $(AA'M_0)$ le plus proche de $O$.
5. On prend pour base le triangle $AA'M_0$. D'après la question 4, la hauteur correspondante est $h=OM_0$.

   **Aire de la base.** On calcule le produit scalaire des vecteurs $\overrightarrow{AA'}\,(0\,;\,0\,;\,-2)$ et $\overrightarrow{A'M_0}\,(1\,;\,-1\,;\,0)$ :

   $$\overrightarrow{AA'}\,\cdot\,\overrightarrow{A'M_0}\,=0+0+(-2)\times0=0$$

   Le triangle $AA'M_0$ est donc rectangle en $A'.$ De plus, $AA'=2$ et $A'M_0=\sqrt{1^2+(-1)^2+0^2}=\sqrt{2}$, donc :

   $$\mathcal{B}=\dfrac{AA'\times A'M_0}{2}=\dfrac{2\sqrt{2}}{2}=\sqrt{2}$$

   **Hauteur.** $h=OM_0=\sqrt{2^2+2^2+0^2}=\sqrt{8}=2\sqrt{2}$.

   **Volume.** On obtient :

   $$V=\dfrac{1}{3}\times\sqrt{2}\times2\sqrt{2}=\dfrac{4}{3}$$

   Le volume de la pyramide $OM_0A'A$ est $\dfrac{4}{3}$ unité de volume.
