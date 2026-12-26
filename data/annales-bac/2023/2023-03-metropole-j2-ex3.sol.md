1.
   1. On lit les coordonnées dans l'équation $2x+y-z+2=0$ : le vecteur $\vec{n}_1\,(2\,;\,1\,;\,-1)$ est normal au plan $\mathcal{P}_1$.
   2. Le repère est orthonormé, donc :

      $$\begin{array}{rcl}\vec{n}_1\,\cdot\,\vec{n}_2&=&2\times1+1\times(-1)+(-1)\times1\\&=&0\end{array}$$

      Les vecteurs normaux $\vec{n}_1$ et $\vec{n}_2$ sont orthogonaux : les plans $\mathcal{P}_1$ et $\mathcal{P}_2$ sont perpendiculaires.
2.
   1. Le plan $\mathcal{P}_2$ a pour vecteur normal $\vec{n}_2\,(1\,;\,-1\,;\,1)$. Il a donc une équation de la forme :

      $$x-y+z+d=0$$

      Le point $B(1\,;\,1\,;\,2)$ appartient à $\mathcal{P}_2$, donc $1-1+2+d=0$, d'où $d=-2$. Une équation de $\mathcal{P}_2$ est $x-y+z-2=0$.
   2. Soit $t$ un réel et $M_t(0\,;\,-2+t\,;\,t)$ un point de $\Delta$. On remplace dans les deux équations.

      Pour $\mathcal{P}_1$, on obtient $2\times0+(-2+t)-t+2=0$, donc $M_t$ appartient à $\mathcal{P}_1$.

      Pour $\mathcal{P}_2$, on obtient $0-(-2+t)+t-2=0$, donc $M_t$ appartient à $\mathcal{P}_2$.

      La droite $\Delta$ est donc contenue dans les deux plans. Or $\mathcal{P}_1$ et $\mathcal{P}_2$ sont perpendiculaires, donc sécants, et leur intersection est une droite. Cette droite est $\Delta$.
3.
   1. Soit $t$ un réel. Le vecteur $\overrightarrow{AM_t}$ a pour coordonnées $(-1\,;\,t-3\,;\,t-1)$, donc :

      $$\begin{array}{rcl}AM_t^2&=&(-1)^2+(t-3)^2+(t-1)^2\\
      &=&1+t^2-6t+9+t^2-2t+1\\
      &=&2t^2-8t+11\end{array}$$

      Une distance est positive, donc $AM_t=\sqrt{2t^2-8t+11}$.
   2. Le point $H$ est le projeté orthogonal de $A$ sur $\Delta$ : c'est le point de $\Delta$ le plus proche de $A$. La distance $AH$ est donc la plus petite valeur de $AM_t$.

      Le trinôme $2t^2-8t+11$ a un coefficient de $t^2$ positif : il atteint son minimum en $t=\dfrac{8}{2\times2}=2$. Ce minimum vaut $2\times4-8\times2+11=3$.

      La fonction racine carrée est croissante sur $[0\,;\,+\infty[$, donc la plus petite valeur de $AM_t$ est $\sqrt{3}$ : on a bien $AH=\sqrt{3}$.
4.
   1. La droite $\mathcal{D}_1$ est orthogonale à $\mathcal{P}_1$, donc $\vec{n}_1\,(2\,;\,1\,;\,-1)$ est un de ses vecteurs directeurs. Elle passe par $A(1\,;\,1\,;\,1)$. Une représentation paramétrique est :

      $$\begin{cases}x=1+2k\\
      y=1+k\\
      z=1-k\end{cases},\ k\in\mathbb{R}.$$
   2. Le point $H_1$ est l'intersection de $\mathcal{D}_1$ et de $\mathcal{P}_1$. On remplace dans l'équation du plan :

      $$2(1+2k)+(1+k)-(1-k)+2=0$$

      On obtient $4+6k=0$, donc $k=-\dfrac{2}{3}$. On en déduit les coordonnées de $H_1$ :

      $$\begin{array}{rcl}x&=&1-\tfrac{4}{3}=-\tfrac{1}{3}\\
      y&=&1-\tfrac{2}{3}=\tfrac{1}{3}\\
      z&=&1+\tfrac{2}{3}=\tfrac{5}{3}\end{array}$$

      Le point $H_1$ a bien pour coordonnées $\left(-\dfrac{1}{3}\,;\,\dfrac{1}{3}\,;\,\dfrac{5}{3}\right)$.
5. On montre que $AH_1HH_2$ est un parallélogramme, puis qu'il a un angle droit.

   **Parallélogramme.** Le vecteur $\overrightarrow{AH_1}$ a pour coordonnées $\left(-\dfrac{4}{3}\,;\,-\dfrac{2}{3}\,;\,\dfrac{2}{3}\right)$.

   Pour le vecteur $\overrightarrow{H_2H}$, on calcule :

   $$\left(0-\dfrac{4}{3}\,;\,0-\dfrac{2}{3}\,;\,2-\dfrac{4}{3}\right)=\left(-\dfrac{4}{3}\,;\,-\dfrac{2}{3}\,;\,\dfrac{2}{3}\right)$$

   Les vecteurs $\overrightarrow{AH_1}$ et $\overrightarrow{H_2H}$ sont égaux, donc $AH_1HH_2$ est un parallélogramme.

   **Angle droit.** Le vecteur $\overrightarrow{AH_2}$ a pour coordonnées $\left(\dfrac{1}{3}\,;\,-\dfrac{1}{3}\,;\,\dfrac{1}{3}\right)$. On calcule :

   $$\overrightarrow{AH_1}\,\cdot\overrightarrow{AH_2}\,=-\dfrac{4}{9}+\dfrac{2}{9}+\dfrac{2}{9}=0$$

   Les droites $(AH_1)$ et $(AH_2)$ sont perpendiculaires.

   Un parallélogramme qui a un angle droit est un rectangle : $AH_1HH_2$ est un rectangle.
