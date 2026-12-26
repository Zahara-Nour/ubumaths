1.
   1. Le repère est orthonormé, donc :

      $$\begin{array}{rcl}KC^2&=&(4-0)^2+(-8-4)^2+(0-3)^2\\
      &=&16+144+9\\
      &=&169\end{array}$$

      Ainsi $KC=\sqrt{169}=13$ : le point $C$ appartient à la sphère $S.$
   2. On calcule les coordonnées des vecteurs issus de $C$ : $\overrightarrow{CA}\,(-4\,;\,12\,;\,16)$ et $\overrightarrow{CB}\,(-4\,;\,12\,;\,-10)$. Leur produit scalaire est :

      $$\begin{array}{l}(-4)\times(-4)+12\times12+16\times(-10)\\
      =16+144-160\\
      =0\end{array}$$

      Les vecteurs $\overrightarrow{CA}$ et $\overrightarrow{CB}$ sont orthogonaux : le triangle $ABC$ est rectangle en $C.$
2.
   1. Les vecteurs $\overrightarrow{CA}$ et $\overrightarrow{CB}$ ne sont pas colinéaires, car ils sont orthogonaux et non nuls : ils dirigent le plan $(ABC)$. On calcule :

      $$\vec{n}\,\cdot\overrightarrow{CA}\,=3\times(-4)+1\times12+0\times16=0$$

      et

      $$\begin{array}{l}\vec{n}\,\cdot\overrightarrow{CB}\\
      =3\times(-4)+1\times12+0\times(-10)\\
      =0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(ABC)$. C'est donc un vecteur normal à ce plan.
   2. Le plan $(ABC)$ a pour vecteur normal $\vec{n}\,(3\,;\,1\,;\,0)$, donc une équation de la forme $3x+y+d=0$. Le point $A(0\,;\,4\,;\,16)$ appartient au plan : $3\times0+4+d=0$, d'où $d=-4$. Une équation cartésienne du plan $(ABC)$ est :

      $$3x+y-4=0.$$
3.
   1. Le point $D$ est sur l'axe des abscisses : il a pour coordonnées $(x\,;\,0\,;\,0)$, avec $x>0$. Il appartient à la sphère $S$, donc $KD^2=13^2=169$. Or :

      $$\begin{array}{rcl}KD^2&=&(x-0)^2+(0-4)^2+(0-3)^2\\
      &=&x^2+25\end{array}$$

      Donc $x^2=169-25=144$. Comme $x>0$, on obtient $x=12$ : le point $D$ a pour coordonnées $(12\,;\,0\,;\,0).$
   2. La droite $\Delta$ est perpendiculaire au plan $(ABC)$ : le vecteur normal $\vec{n}\,(3\,;\,1\,;\,0)$ la dirige. Elle passe par $D(12\,;\,0\,;\,0)$. Une représentation paramétrique de $\Delta$ est donc :

      $$\begin{cases}x=12+3t\\
      y=t\\
      z=0\end{cases},\ t\in\mathbb{R}.$$
   3. On note $H$ le projeté orthogonal de $D$ sur le plan $(ABC)$. C'est le point d'intersection de $\Delta$ et de ce plan, et la distance cherchée est $DH$. On remplace dans l'équation du plan :

      $$\begin{array}{cl}&3(12+3t)+t-4=0\\
      \iff&10t+32=0\\
      \iff&t=-3{,}2\end{array}$$

      Donc $\overrightarrow{DH}\,=-3{,}2\,\vec{n}$. Comme $\lVert\vec{n}\rVert=\sqrt{3^2+1^2+0^2}=\sqrt{10}$ :

      $$DH=3{,}2\sqrt{10}\approx10{,}1.$$

      La distance du point $D$ au plan $(ABC)$ est $3{,}2\sqrt{10}.$
4. On choisit pour base le triangle $ABC$. La hauteur associée est alors $DH=3{,}2\sqrt{10}.$

   Le triangle $ABC$ est rectangle en $C$. On calcule les côtés de l'angle droit :

   $$CA=\sqrt{(-4)^2+12^2+16^2}=\sqrt{416}$$

   et

   $$CB=\sqrt{(-4)^2+12^2+(-10)^2}=\sqrt{260}$$

   L'aire de la base est donc :

   $$\mathcal{B}=\dfrac{CA\times CB}{2}=\dfrac{\sqrt{416\times260}}{2}$$

   Or $416\times260=108\,160=104^2\times10$, donc $\mathcal{B}=\dfrac{104\sqrt{10}}{2}=52\sqrt{10}.$

   On en déduit le volume du tétraèdre $ABCD$ :

   $$\begin{array}{rcl}V&=&\dfrac{1}{3}\times52\sqrt{10}\times3{,}2\sqrt{10}\\
   \;\\
   &=&\dfrac{52\times3{,}2\times10}{3}\\
   \;\\
   &=&\dfrac{1664}{3}\end{array}$$

   Le volume est donc d'environ $555$ unités de volume.
