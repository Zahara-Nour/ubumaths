1.
   1. On calcule les coordonnées des vecteurs $\overrightarrow{AR}\,(0\,;\,3\,;\,2)$ et $\overrightarrow{AT}\,(-3\,;\,0\,;\,2).$ Le repère est orthonormé, donc :

      $$AR=\sqrt{0^2+3^2+2^2}=\sqrt{13}$$

      et

      $$AT=\sqrt{(-3)^2+0^2+2^2}=\sqrt{13}$$

      Comme $AR=AT$, le triangle $ART$ est isocèle en $A$.
   2. Avec les coordonnées :

      $$\overrightarrow{AR}\,\cdot\,\overrightarrow{AT}\,=0\times(-3)+3\times0+2\times2=4.$$
   3. On a aussi $\overrightarrow{AR}\,\cdot\,\overrightarrow{AT}\,=AR\times AT\times\cos\widehat{RAT}$, donc :

      $$\cos\widehat{RAT}=\dfrac{4}{\sqrt{13}\times\sqrt{13}}=\dfrac{4}{13}$$

      À la calculatrice, $\widehat{RAT}\approx72{,}1°$.
2.
   1. On calcule le produit scalaire de $\vec{n}$ avec deux vecteurs du plan $(ART)$ :

      $$\vec{n}\;\cdot\,\overrightarrow{AR}\,=0-2\times3+3\times2=0$$

      et

      $$\vec{n}\;\cdot\,\overrightarrow{AT}\,=2\times(-3)+0+3\times2=0$$

      Les vecteurs $\overrightarrow{AR}$ et $\overrightarrow{AT}$ ne sont pas colinéaires : la première coordonnée de $\overrightarrow{AR}$ est nulle, pas celle de $\overrightarrow{AT}$, et $\overrightarrow{AR}$ n'est pas nul. Le vecteur $\vec{n}$ est donc orthogonal à deux vecteurs non colinéaires du plan $(ART)$ : c'est un vecteur normal à ce plan.
   2. Le plan $(ART)$ a pour vecteur normal $\vec{n}\,(2\,;\,-2\,;\,3)$, donc il a une équation de la forme :

      $$2x-2y+3z+d=0$$

      Le point $A(6\,;\,0\,;\,2)$ appartient au plan, donc $12-0+6+d=0$, d'où $d=-18$. Une équation cartésienne du plan $(ART)$ est :

      $$2x-2y+3z-18=0.$$
3.
   1. La droite $\Delta$ est orthogonale au plan $(ART)$, donc le vecteur $\vec{n}\,(2\,;\,-2\,;\,3)$, normal à ce plan, est un vecteur directeur de $\Delta$. De plus, $\Delta$ passe par $S\left(3\,;\,\dfrac{5}{2}\,;\,0\right)$. Une représentation paramétrique de $\Delta$ est donc :

      $$\begin{cases}x=3+2k\\
      y=\tfrac{5}{2}-2k\\
      z=0+3k\end{cases}\quad\text{avec }k\in\mathbb{R}.$$

      C'est bien le système de l'énoncé.
   2. On remplace $x$, $y$ et $z$ dans l'équation du plan $(ART)$ :

      $$2(3+2k)-2\left(\tfrac{5}{2}-2k\right)+9k-18=0$$

      En développant, on obtient $6+4k-5+4k+9k-18=0$, c'est-à-dire $17k-17=0$, donc $k=1$. On en déduit les coordonnées de $L$ :

      $$\begin{cases}x=3+2\times1=5\\
      y=\tfrac{5}{2}-2=\tfrac{1}{2}\\
      z=3\end{cases}$$

      Le point $L$ a donc pour coordonnées $\left(5\,;\,\dfrac{1}{2}\,;\,3\right)$.
4.
   1. On a $\overrightarrow{OD}\,=8\,\vec{j}$, donc $D(0\,;\,8\,;\,0)$. De même, $E(0\,;\,0\,;\,4)$ et $H(0\,;\,8\,;\,4)$. Le milieu $K$ de $[EH]$ a donc pour coordonnées $(0\,;\,4\,;\,4)$.

      On en déduit $\overrightarrow{DK}\,(0\,;\,-4\,;\,4)$. Soit $t$ un réel de $[0\,;\,1]$ et $N(0\,;\,8-4t\,;\,4t)$. Alors $\overrightarrow{DN}$ a pour coordonnées $(0\,;\,-4t\,;\,4t)$, c'est-à-dire :

      $$\overrightarrow{DN}\,=t\,\overrightarrow{DK}$$

      Comme $0\leqslant t\leqslant1$, le point $N$ appartient au segment $[DK]$.
   2. On cherche $t$ dans $[0\,;\,1]$ tel que les vecteurs $\overrightarrow{SL}$ et $\overrightarrow{SN}$ soient orthogonaux.

      Le point $L$ est obtenu pour $k=1$, donc $\overrightarrow{SL}\,=\vec{n}\,;$ ses coordonnées sont $(2\,;\,-2\,;\,3)$. D'autre part :

      $$\overrightarrow{SN}\,\left(0-3\,;\,8-4t-\tfrac{5}{2}\,;\,4t-0\right)$$

      c'est-à-dire $\overrightarrow{SN}\,\left(-3\,;\,\dfrac{11}{2}-4t\,;\,4t\right)$. On calcule le produit scalaire :

      $$\begin{array}{rcl}\overrightarrow{SL}\,\cdot\,\overrightarrow{SN}\,&=&2\times(-3)-2\left(\tfrac{11}{2}-4t\right)\\
      &&+\;3\times4t\\
      &=&-6-11+8t+12t\\
      &=&20t-17\end{array}$$

      Les deux rayons sont perpendiculaires si, et seulement si, $20t-17=0$, c'est-à-dire $t=\dfrac{17}{20}$. Cette valeur appartient bien à $[0\,;\,1]$.

      On remplace $t$ par $\dfrac{17}{20}=0{,}85$ dans les coordonnées de $N$ : $8-4\times0{,}85=4{,}6$ et $4\times0{,}85=3{,}4$.

      Le point cherché est donc $N(0\,;\,4{,}6\,;\,3{,}4)$.
