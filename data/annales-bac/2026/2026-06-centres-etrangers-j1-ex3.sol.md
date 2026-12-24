1. Dans ce repère, $E(0\,;\,0\,;\,1)$, $F(1\,;\,0\,;\,1)$ et $H(0\,;\,1\,;\,1)$. Les coordonnées d'un milieu sont les moyennes des coordonnées des extrémités, donc :

   $$I\left(\dfrac{1}{2}\,;\,0\,;\,1\right),\quad J\left(0\,;\,\dfrac{1}{2}\,;\,1\right)$$

   et

   $$K\left(0\,;\,0\,;\,\dfrac{1}{2}\right).$$
2.
   1. Le point $A$ est l'origine du repère, donc $\overrightarrow{AI}\,\left(\dfrac{1}{2}\,;\,0\,;\,1\right)$ et $\overrightarrow{AJ}\,\left(0\,;\,\dfrac{1}{2}\,;\,1\right)$. Le repère est orthonormé :

      $$\overrightarrow{AI}\,\cdot\,\overrightarrow{AJ}\,=\dfrac{1}{2}\times0+0\times\dfrac{1}{2}+1\times1=1.$$
   2. On calcule les longueurs $AI$ et $AJ$ :

      $$AI=\sqrt{\left(\dfrac{1}{2}\right)^2+0^2+1^2}=\sqrt{\dfrac{5}{4}}=\dfrac{\sqrt{5}}{2}$$

      De même, $AJ=\dfrac{\sqrt{5}}{2}$.

      Or $\overrightarrow{AI}\,\cdot\,\overrightarrow{AJ}\,=AI\times AJ\times\cos\widehat{IAJ}$, donc :

      $$\cos\widehat{IAJ}=\dfrac{1}{\tfrac{\sqrt{5}}{2}\times\tfrac{\sqrt{5}}{2}}=\dfrac{4}{5}$$

      À la calculatrice, l'angle $\widehat{IAJ}$ mesure environ $36{,}9^\circ$.
3.
   1. Comme $C(1\,;\,1\,;\,0)$ et $K\left(0\,;\,0\,;\,\dfrac{1}{2}\right)$, le vecteur $\overrightarrow{KC}$ a pour coordonnées $\left(1\,;\,1\,;\,-\dfrac{1}{2}\right)$.

      Les vecteurs $\overrightarrow{AI}$ et $\overrightarrow{AJ}$ ne sont pas colinéaires : la deuxième coordonnée de $\overrightarrow{AI}$ est nulle, pas celle de $\overrightarrow{AJ}$, et $\overrightarrow{AI}$ n'est pas nul. Ils dirigent donc le plan $(AIJ)$. On calcule :

      $$\overrightarrow{KC}\,\cdot\,\overrightarrow{AI}\,=\dfrac{1}{2}+0-\dfrac{1}{2}=0$$

      et

      $$\overrightarrow{KC}\,\cdot\,\overrightarrow{AJ}\,=0+\dfrac{1}{2}-\dfrac{1}{2}=0$$

      Le vecteur $\overrightarrow{KC}$ est orthogonal à deux vecteurs non colinéaires du plan $(AIJ)$ : c'est un vecteur normal à ce plan.
   2. Le plan $(AIJ)$ a donc une équation de la forme $x+y-\dfrac{1}{2}z+d=0$. Il passe par $A(0\,;\,0\,;\,0)$, donc $d=0$. Une équation cartésienne du plan $(AIJ)$ est bien :

      $$x+y-\dfrac{1}{2}z=0.$$
4.
   1. La droite $(CL)$ est orthogonale au plan $(AIJ)$. Elle passe par $C(1\,;\,1\,;\,0)$ et a pour vecteur directeur $\overrightarrow{KC}$. Une représentation paramétrique est :

      $$\begin{cases}x=1+t\\
      y=1+t\\
      z=-\tfrac{1}{2}t\end{cases}\quad\text{où }t\in\mathbb{R}$$

      Le point $L$ est l'intersection de cette droite et du plan $(AIJ)$. On remplace dans l'équation du plan :

      $$\begin{array}{l}(1+t)+(1+t)-\dfrac{1}{2}\times\left(-\dfrac{1}{2}t\right)=0\\
      \;\\
      \iff\;2+\dfrac{9}{4}t=0\\
      \;\\
      \iff\;t=-\dfrac{8}{9}\end{array}$$

      On obtient $x=y=1-\dfrac{8}{9}=\dfrac{1}{9}$ et $z=\dfrac{4}{9}$, donc :

      $$L\left(\dfrac{1}{9}\,;\,\dfrac{1}{9}\,;\,\dfrac{4}{9}\right).$$
   2. La distance du point $C$ au plan $(AIJ)$ est la longueur $CL$, car $L$ est le projeté orthogonal de $C$ sur ce plan. D'après la question précédente, $\overrightarrow{CL}\,=-\dfrac{8}{9}\,\overrightarrow{KC}$. Or :

      $$KC=\sqrt{1^2+1^2+\left(-\dfrac{1}{2}\right)^2}=\sqrt{\dfrac{9}{4}}=\dfrac{3}{2}$$

      Donc :

      $$CL=\dfrac{8}{9}\times\dfrac{3}{2}=\dfrac{4}{3}.$$
5.
   1. Le vecteur $\overrightarrow{IM}$ a pour coordonnées $\left(1-\dfrac{1}{2}\,;\,m-0\,;\,1-1\right)$, c'est-à-dire $\left(\dfrac{1}{2}\,;\,m\,;\,0\right)$. Il n'est pas nul : c'est un vecteur directeur de la droite $(IM)$.

      Cette droite passe par $I\left(\dfrac{1}{2}\,;\,0\,;\,1\right)$. Une représentation paramétrique de $(IM)$ est donc bien :

      $$\begin{cases}x=\tfrac{1}{2}s+\tfrac{1}{2}\\
      y=ms\\
      z=1\end{cases}\quad\text{avec }s\in\mathbb{R}$$
   2. Deux droites sont coplanaires lorsqu'elles sont parallèles ou sécantes. On teste une valeur simple de $m$ : pour $m=0$, le point $M$ est confondu avec $F$.

      **Pas parallèles.** $\overrightarrow{IM}$ a pour coordonnées $\left(\dfrac{1}{2}\,;\,0\,;\,0\right)$ et $\overrightarrow{KC}$ a pour coordonnées $\left(1\,;\,1\,;\,-\dfrac{1}{2}\right)$. Ces vecteurs ne sont pas colinéaires, car la deuxième coordonnée de $\overrightarrow{IM}$ est nulle, pas celle de $\overrightarrow{KC}$.

      **Pas sécantes.** La droite $(KC)$ passe par $K$ et a pour représentation paramétrique :

      $$\begin{cases}x=k\\
      y=k\\
      z=\tfrac{1}{2}-\tfrac{1}{2}k\end{cases}\quad\text{où }k\in\mathbb{R}$$

      Tout point de $(IM)$ vérifie $y=0$ et $z=1.$ Sur $(KC)$, $z=1$ donne $k=-1$, donc $y=-1$, qui n'est pas nul. Les deux droites n'ont aucun point commun.

      Pour $m=0$, les droites $(IM)$ et $(KC)$ ne sont donc pas coplanaires. **La réponse est non.**

      *Remarque :* le même calcul avec $m$ quelconque montre que les droites sont coplanaires seulement pour $m=\dfrac{1}{3}$ ; elles se coupent alors au point de coordonnées $(-1\,;\,-1\,;\,1)$.
