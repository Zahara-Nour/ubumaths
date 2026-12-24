1. $E(0\,;\,0\,;\,1)$, $C(1\,;\,1\,;\,0)$ et $G(1\,;\,1\,;\,1)$.
2. La droite $(EC)$ passe par $E(0\,;\,0\,;\,1)$ et a pour vecteur directeur $\overrightarrow{EC}\,(1\,;\,1\,;\,-1)$. Elle a donc pour représentation paramétrique :

   $$\begin{cases}x=t\\
   y=t\\
   z=1-t\end{cases},\ t\in\mathbb{R}.$$
3. On a $B(1\,;\,0\,;\,0)$ et $D(0\,;\,1\,;\,0)$, donc $\overrightarrow{BD}\,(-1\,;\,1\,;\,0)$ et $\overrightarrow{BG}\,(0\,;\,1\,;\,1)$. Le repère est orthonormé, donc :

   $$\overrightarrow{EC}\,\cdot\overrightarrow{BD}\,=1\times(-1)+1\times1+(-1)\times0=0$$

   et de même :

   $$\overrightarrow{EC}\,\cdot\overrightarrow{BG}\,=1\times0+1\times1+(-1)\times1=0$$

   Les vecteurs $\overrightarrow{BD}$ et $\overrightarrow{BG}$ ne sont pas colinéaires : la première coordonnée de $\overrightarrow{BG}$ est nulle, pas celle de $\overrightarrow{BD}$, et $\overrightarrow{BG}$ n'est pas nul. Le vecteur $\overrightarrow{EC}$ est donc orthogonal à deux vecteurs non colinéaires du plan $(GBD)$ : la droite $(EC)$ est orthogonale au plan $(GBD)$.
4.
   1. D'après la question 3, $\overrightarrow{EC}\,(1\,;\,1\,;\,-1)$ est un vecteur normal au plan $(GBD)$. Ce plan a donc une équation de la forme :

      $$x+y-z+d=0$$

      Le point $B(1\,;\,0\,;\,0)$ appartient au plan, donc $1+d=0$, d'où $d=-1$. Une équation du plan $(GBD)$ est bien $x+y-z-1=0$.
   2. Le point $I$ appartient à $(EC)$ : il existe un réel $t$ tel que $I(t\,;\,t\,;\,1-t)$. Il appartient aussi au plan $(GBD)$, donc :

      $$\begin{array}{rcl}t+t-(1-t)-1=0&\iff&3t-2=0\\
      &\iff&t=\tfrac{2}{3}\end{array}$$

      On en déduit $x_I=y_I=\dfrac{2}{3}$ et $z_I=1-\dfrac{2}{3}=\dfrac{1}{3}$. Le point $I$ a bien pour coordonnées $\left(\dfrac{2}{3}\,;\,\dfrac{2}{3}\,;\,\dfrac{1}{3}\right)$.
   3. La droite $(EC)$ passe par $E$, est orthogonale au plan $(GBD)$ et coupe ce plan en $I$. Le point $I$ est donc le projeté orthogonal de $E$ sur le plan $(GBD)$, et la distance cherchée est $EI$.

      Le vecteur $\overrightarrow{EI}$ a pour coordonnées $\left(\dfrac{2}{3}\,;\,\dfrac{2}{3}\,;\,-\dfrac{2}{3}\right)$, donc :

      $$EI=\sqrt{\dfrac{4}{9}+\dfrac{4}{9}+\dfrac{4}{9}}=\sqrt{\dfrac{12}{9}}=\dfrac{2\sqrt{3}}{3}.$$
5.
   1. On calcule les trois longueurs, avec $\overrightarrow{DG}\,(1\,;\,0\,;\,1)$ :

      $$\begin{array}{rcl}BD&=&\sqrt{(-1)^2+1^2+0^2}=\sqrt{2}\\
      BG&=&\sqrt{0^2+1^2+1^2}=\sqrt{2}\\
      DG&=&\sqrt{1^2+0^2+1^2}=\sqrt{2}\end{array}$$

      Les trois côtés ont la même longueur : le triangle $BDG$ est équilatéral.
   2. Le triangle $BDG$ est équilatéral, donc la médiane $[GJ]$ est aussi une hauteur. On calcule $GJ$.

      Le milieu de $[BD]$ est $J\left(\dfrac{1}{2}\,;\,\dfrac{1}{2}\,;\,0\right)$, donc $\overrightarrow{GJ}\,\left(-\dfrac{1}{2}\,;\,-\dfrac{1}{2}\,;\,-1\right)$ et :

      $$GJ=\sqrt{\dfrac{1}{4}+\dfrac{1}{4}+1}=\sqrt{\dfrac{3}{2}}$$

      L'aire du triangle $BDG$ est donc :

      $$\dfrac{BD\times GJ}{2}=\dfrac{\sqrt{2}\times\sqrt{\tfrac{3}{2}}}{2}=\dfrac{\sqrt{3}}{2}.$$
6. On prend pour base du tétraèdre $EGBD$ le triangle $BDG$, d'aire $\mathcal{B}=\dfrac{\sqrt{3}}{2}$. La hauteur correspondante est la distance de $E$ au plan $(GBD)$ : $h=\dfrac{2\sqrt{3}}{3}$. Donc :

   $$V=\dfrac{1}{3}\times\dfrac{\sqrt{3}}{2}\times\dfrac{2\sqrt{3}}{3}$$

   Comme $\sqrt{3}\times2\sqrt{3}=6$, on obtient :

   $$V=\dfrac{6}{18}=\dfrac{1}{3}.$$
