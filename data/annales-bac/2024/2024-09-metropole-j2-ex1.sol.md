1.
   1. Le point $I$ est le milieu de $[AB]$, avec $A(0\,;\,0\,;\,0)$ et $B(1\,;\,0\,;\,0)$, donc $I(0{,}5\,;\,0\,;\,0).$

      Le point $J$ est le milieu de $[CG]$, avec $C(1\,;\,1\,;\,0)$ et $G(1\,;\,1\,;\,1)$, donc $J(1\,;\,1\,;\,0{,}5)$.

      Le point $N$ est le milieu de $[IJ]$. Ses coordonnées sont les moyennes de celles de $I$ et de $J$ :

      $$N(0{,}75\,;\,0{,}5\,;\,0{,}25).$$
   2. On soustrait les coordonnées de l'origine du vecteur à celles de son extrémité, avec $F(1\,;\,0\,;\,1)$ :

      $$\overrightarrow{IJ}\,\begin{pmatrix}1-0{,}5\\1-0\\0{,}5-0\end{pmatrix}\ \text{donc}\ \overrightarrow{IJ}\,\begin{pmatrix}0{,}5\\1\\0{,}5\end{pmatrix}$$

      De même :

      $$\overrightarrow{NF}\,\begin{pmatrix}1-0{,}75\\0-0{,}5\\1-0{,}25\end{pmatrix}\ \text{donc}\ \overrightarrow{NF}\,\begin{pmatrix}0{,}25\\-0{,}5\\0{,}75\end{pmatrix}.$$
   3. Le repère est orthonormé, donc :

      $$\begin{array}{rcl}\overrightarrow{IJ}\,\cdot\overrightarrow{NF}&=&0{,}5\times0{,}25+1\times(-0{,}5)\\
      &&+\,0{,}5\times0{,}75\\
      &=&0{,}125-0{,}5+0{,}375\\
      &=&0\end{array}$$

      Le produit scalaire est nul : les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{NF}$ sont orthogonaux.
   4. Le point $N$ appartient à $(IJ)$ et la droite $(NF)$ est perpendiculaire à $(IJ)$ : $[NF]$ est donc la hauteur du triangle $FIJ$ issue du sommet $F$. La base correspondante est :

      $$IJ=\sqrt{0{,}5^2+1^2+0{,}5^2}=\sqrt{1{,}5}=\dfrac{\sqrt{6}}{2}$$

      En effet, $\left(\dfrac{\sqrt{6}}{2}\right)^2=\dfrac{6}{4}=1{,}5$. L'aire du triangle $FIJ$ est donc :

      $$\dfrac{IJ\times NF}{2}=\dfrac{1}{2}\times\dfrac{\sqrt{6}}{2}\times\dfrac{\sqrt{14}}{4}=\dfrac{\sqrt{84}}{16}$$

      Comme $\sqrt{84}=\sqrt{4\times21}=2\sqrt{21}$, l'aire est bien égale à $\dfrac{\sqrt{21}}{8}$.
2.
   1. On montre que $\vec{u}$ est orthogonal à deux vecteurs non colinéaires du plan $(FIJ)$ : $\overrightarrow{IJ}$ et $\overrightarrow{NF}$. Ils ne sont pas colinéaires, car ils sont orthogonaux et non nuls.

      $$\begin{array}{rcl}\vec{u}\;\cdot\;\overrightarrow{IJ}&=&4\times0{,}5-1\times1-2\times0{,}5\\
      &=&2-1-1=0\end{array}$$

      et

      $$\begin{array}{rcl}\vec{u}\;\cdot\;\overrightarrow{NF}&=&4\times0{,}25-1\times(-0{,}5)\\
      &&-\,2\times0{,}75\\
      &=&1+0{,}5-1{,}5=0\end{array}$$

      Le vecteur $\vec{u}$ est donc normal au plan $(FIJ)$.
   2. Le vecteur $\vec{u}\,(4\,;\,-1\,;\,-2)$ est normal au plan $(FIJ)$, qui a donc une équation de la forme :

      $$4x-y-2z+c=0$$

      Le point $I(0{,}5\,;\,0\,;\,0)$ appartient au plan, donc $4\times0{,}5+c=0$, d'où $c=-2$. Une équation cartésienne du plan $(FIJ)$ est bien $4x-y-2z-2=0$.
   3. La droite $d$ est orthogonale au plan $(FIJ)$, donc $\vec{u}$ est un vecteur directeur de $d$. De plus, $d$ passe par $H(0\,;\,1\,;\,1)$. Une représentation paramétrique de $d$ est donc :

      $$\begin{cases}x=4t\\
      y=1-t\\
      z=1-2t\end{cases}\quad\text{où }t\in\mathbb{R}.$$
   4. La distance de $H$ au plan $(FIJ)$ est la distance $HT$, où $T$ est le projeté orthogonal de $H$ sur ce plan. Le point $T$ est l'intersection de $d$ et du plan $(FIJ)$. On cherche son paramètre $t$ :

      $$4\times4t-(1-t)-2(1-2t)-2=0$$

      On développe : $21t-5=0$, donc $t=\dfrac{5}{21}$.

      Ainsi, $\overrightarrow{HT}\,=\dfrac{5}{21}\,\vec{u}$.

      Or $\lVert\vec{u}\rVert=\sqrt{4^2+(-1)^2+(-2)^2}=\sqrt{21}$. Donc :

      $$HT=\dfrac{5}{21}\times\sqrt{21}=\dfrac{5\sqrt{21}}{21}.$$
   5. On prend pour base le triangle $FIJ$, d'aire $\dfrac{\sqrt{21}}{8}$. La hauteur relative à cette base est la distance de $H$ au plan $(FIJ)$. Donc :

      $$V=\dfrac{1}{3}\times\dfrac{\sqrt{21}}{8}\times\dfrac{5\sqrt{21}}{21}$$

      Comme $\sqrt{21}\times\sqrt{21}=21$, on obtient :

      $$V=\dfrac{5}{3\times8}=\dfrac{5}{24}$$

      Le volume du tétraèdre $HFIJ$ est égal à $\dfrac{5}{24}$ unité de volume.
