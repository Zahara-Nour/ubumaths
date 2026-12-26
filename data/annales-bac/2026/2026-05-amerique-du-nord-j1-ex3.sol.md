**Partie A**

1. Le point $O$ est le centre du carré $ABCD$ : c'est le milieu de $[AC]$ et de $[BD]$. Le point $A$ est donc le symétrique de $C$ par rapport à $O$, et $D$ celui de $B$. On change le signe de chaque coordonnée : $A(-1\,;\,-1\,;\,0)$ et $D(1\,;\,-1\,;\,0)$.
2. On calcule les coordonnées des deux vecteurs : $\overrightarrow{SC}\,(1\,;\,1\,;\,-2)$ et $\overrightarrow{SB}\,(-1\,;\,1\,;\,-2).$ Le repère est orthonormé, donc :

   $$\begin{array}{rcl}\overrightarrow{SC}\,\cdot\,\overrightarrow{SB}&=&1\times(-1)+1^2+(-2)^2\\
   &=&4.\end{array}$$
3. On calcule les longueurs :

   $$SC=\sqrt{1^2+1^2+(-2)^2}=\sqrt{6}$$

   et, de même, $SB=\sqrt{6}$.

   Comme $\overrightarrow{SC}\,\cdot\,\overrightarrow{SB}\,=SC\times SB\times\cos\widehat{BSC}$ :

   $$\cos\widehat{BSC}=\dfrac{4}{\sqrt{6}\times\sqrt{6}}=\dfrac{2}{3}$$

   À la calculatrice, l'angle $\widehat{BSC}$ mesure environ $48{,}2~\text{°}$.

**Partie B**

1.
   1. Les vecteurs $\overrightarrow{SC}\,(1\,;\,1\,;\,-2)$ et $\overrightarrow{SB}\,(-1\,;\,1\,;\,-2)$ ne sont pas colinéaires : leurs premières coordonnées sont opposées, alors que leurs deuxièmes coordonnées sont égales et non nulles. Ils dirigent donc le plan $(SBC)$. On calcule :

      $$\begin{array}{l}\vec{n}\;\cdot\,\overrightarrow{SC}\,=0\times1+2\times1+1\times(-2)=0\\
      \vec{n}\;\cdot\,\overrightarrow{SB}\,=0\times(-1)+2\times1+1\times(-2)=0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(SBC)$, donc il est normal à ce plan.
   2. Le vecteur $\vec{n}\,(0\,;\,2\,;\,1)$ est normal au plan $(SBC)$, qui a donc une équation de la forme :

      $$2y+z+d=0$$

      Le point $S(0\,;\,0\,;\,2)$ appartient au plan, donc $2\times0+2+d=0$, d'où $d=-2$. Une équation du plan $(SBC)$ est bien $2y+z-2=0$.
2.
   1. Le point $H$ est le projeté orthogonal de $O$ sur le plan $(SBC)$, donc la droite $(OH)$ est orthogonale à ce plan. Elle est dirigée par le vecteur normal $\vec{n}\,(0\,;\,2\,;\,1)$ et passe par $O(0\,;\,0\,;\,0)$. Une représentation paramétrique de $(OH)$ est donc :

      $$\begin{cases}x=0\\
      y=2t\\
      z=t\end{cases},\ t\in\mathbb{R}.$$
   2. Le point $H$ est l'intersection de la droite $(OH)$ et du plan $(SBC)$. On remplace $y$ et $z$ dans l'équation du plan :

      $$\begin{array}{rcl}2\times2t+t-2=0&\iff&5t=2\\
      &\iff&t=\dfrac{2}{5}\end{array}$$

      Donc $H\left(0\,;\,\dfrac{4}{5}\,;\,\dfrac{2}{5}\right).$
   3. La distance du point $O$ au plan $(SBC)$ est la longueur $OH$, car $H$ est le projeté orthogonal de $O$ sur ce plan :

      $$\begin{array}{rcl}OH&=&\sqrt{0^2+\left(\dfrac{4}{5}\right)^2+\left(\dfrac{2}{5}\right)^2}\\
      \;\\
      &=&\sqrt{\dfrac{20}{25}}=\dfrac{\sqrt{20}}{5}\end{array}$$

      Or $\sqrt{20}=\sqrt{4\times5}=2\sqrt{5}$, donc la distance est égale à $\dfrac{2\sqrt{5}}{5}~\text{cm}.$

**Partie C**

1.
   1. La base $ABCD$ est un carré de côté $2~\text{cm}$, d'aire $4~\text{cm}^2$. La hauteur est $OS=2~\text{cm}$ : l'axe $(OK)$ du repère, qui porte $[OS]$, est orthogonal au plan de la base. Donc :

      $$V_{SABCD}=\dfrac{1}{3}\times4\times2=\dfrac{8}{3}~\text{cm}^3.$$
   2. On prend $OCB$ pour base de la pyramide $OCBS$. Sa hauteur est encore $OS$. Les diagonales du carré $ABCD$ le partagent en quatre triangles de même aire, et $OCB$ est l'un d'eux. L'aire de la base est donc divisée par 4, et le volume aussi :

      $$V_{OCBS}=\dfrac{1}{4}\times\dfrac{8}{3}=\dfrac{2}{3}~\text{cm}^3.$$
2. On a vu que $SB=SC=\sqrt{6}$ : le triangle $SBC$ est isocèle en $S$. Sa médiane $[SJ]$, où $J$ est le milieu de $[BC]$, est donc aussi une hauteur.

   Avec $J(0\,;\,1\,;\,0)$ et $S(0\,;\,0\,;\,2)$ :

   $$SJ=\sqrt{0^2+1^2+(-2)^2}=\sqrt{5}$$

   L'aire du triangle $SBC$ est donc $\dfrac{BC\times SJ}{2}=\dfrac{2\sqrt{5}}{2}=\sqrt{5}~\text{cm}^2.$
3. On prend maintenant $SBC$ pour base de la pyramide $OCBS$. La hauteur correspondante est la distance $d$ du point $O$ au plan $(SBC)$. Le volume s'écrit donc aussi :

   $$V_{OCBS}=\dfrac{1}{3}\times\sqrt{5}\times d$$

   Or ce volume est égal à $\dfrac{2}{3}$, donc $\sqrt{5}\times d=2$ et :

   $$d=\dfrac{2}{\sqrt{5}}=\dfrac{2\sqrt{5}}{5}.$$

   On retrouve bien une distance de $\dfrac{2\sqrt{5}}{5}~\text{cm}.$
