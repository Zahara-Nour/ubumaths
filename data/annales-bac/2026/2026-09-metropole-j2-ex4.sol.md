**Partie A**

1. On calcule les coordonnées de deux vecteurs : $\overrightarrow{SR}\,(0\,;\,-3\,;\,4)$ et $\overrightarrow{ST}\,(2{,}5\,;\,4\,;\,3)$.

   La première coordonnée de $\overrightarrow{SR}$ est nulle, pas celle de $\overrightarrow{ST}$, et $\overrightarrow{SR}$ n'est pas le vecteur nul. Ces deux vecteurs ne sont donc pas colinéaires : les points $R$, $S$ et $T$ ne sont pas alignés.
2.
   1. On calcule deux produits scalaires dans le repère orthonormé :

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{SR}&=&-10\times0+4\times(-3)+3\times4\\
      &=&-12+12\\
      &=&0\end{array}$$

      et

      $$\begin{array}{rcl}\vec{n}\,\cdot\,\overrightarrow{ST}&=&-10\times2{,}5+4\times4+3\times3\\
      &=&-25+16+9\\
      &=&0\end{array}$$

      Le vecteur $\vec{n}$ est orthogonal à deux vecteurs non colinéaires du plan $(RST)$ : c'est un vecteur normal à ce plan.
   2. Le plan $(RST)$ a donc une équation de la forme :

      $$-10x+4y+3z+d=0$$

      Le point $R(1\,;\,0\,;\,6)$ appartient au plan, donc $-10+0+18+d=0$, d'où $d=-8$. Le plan $(RST)$ a pour équation cartésienne :

      $$-10x+4y+3z-8=0.$$
3.
   1. On remplace $x$, $y$ et $z$ par les coordonnées de $A$ :

      $$\begin{array}{l}-10\times(-2{,}5)+4\times8+3\times4{,}5-8\\
      =25+32+13{,}5-8\\
      =62{,}5\end{array}$$

      Ce nombre n'est pas nul : le point $A$ n'appartient pas au plan $(RST)$.
   2. La droite $d_1$ est orthogonale au plan $(RST)$, donc $\vec{n}\,(-10\,;\,4\,;\,3)$ est un de ses vecteurs directeurs. Elle passe par $A(-2{,}5\,;\,8\,;\,4{,}5)$. Une représentation paramétrique de $d_1$ est :

      $$\begin{cases}x=-2{,}5-10t\\
      y=8+4t\\
      z=4{,}5+3t\end{cases},\ t\in\mathbb{R}$$
   3. Le point $H$ est le point d'intersection de la droite $d_1$ et du plan $(RST)$. On vérifie que le point de coordonnées $(2{,}5\,;\,6\,;\,3)$ appartient aux deux.

      **Il est sur $d_1$.** Pour $t=-0{,}5$, on obtient $x=-2{,}5+5=2{,}5$, puis $y=8-2=6$ et $z=4{,}5-1{,}5=3$.

      **Il est dans $(RST)$.** On remplace dans l'équation du plan :

      $$\begin{array}{l}-10\times2{,}5+4\times6+3\times3-8\\
      =-25+24+9-8\\
      =0\end{array}$$

      Le point $H$ a donc bien pour coordonnées $(2{,}5\,;\,6\,;\,3)$.
4.
   1. On calcule le produit scalaire :

      $$\begin{array}{l}\overrightarrow{SR}\,\cdot\,\overrightarrow{ST}\\
      =0\times2{,}5+(-3)\times4+4\times3\\
      =-12+12\\
      =0\end{array}$$

      Les vecteurs $\overrightarrow{SR}$ et $\overrightarrow{ST}$ sont orthogonaux : le triangle $RST$ est rectangle en $S$.
   2. On prend pour base le triangle $RST$. La hauteur est alors $AH$, car $H$ est le projeté orthogonal de $A$ sur le plan $(RST)$.

      **Aire de la base.** On calcule les deux côtés de l'angle droit :

      $$SR=\sqrt{0^2+(-3)^2+4^2}=\sqrt{25}=5$$

      et

      $$ST=\sqrt{2{,}5^2+4^2+3^2}=\sqrt{31{,}25}$$

      L'aire du triangle $RST$ est donc $\dfrac{5\sqrt{31{,}25}}{2}~\text{cm}^2$.

      **Hauteur.** Les coordonnées de $\overrightarrow{AH}$ sont $(5\,;\,-2\,;\,-1{,}5)$, donc :

      $$AH=\sqrt{5^2+(-2)^2+(-1{,}5)^2}=\sqrt{31{,}25}$$

      **Volume.** On applique la formule :

      $$V=\dfrac{1}{3}\times\dfrac{5\sqrt{31{,}25}}{2}\times\sqrt{31{,}25}$$

      Or $\sqrt{31{,}25}\times\sqrt{31{,}25}=31{,}25$, donc :

      $$V=\dfrac{5\times31{,}25}{6}=\dfrac{156{,}25}{6}$$

      En multipliant le numérateur et le dénominateur par $4$, on trouve bien $V=\dfrac{625}{24}~\text{cm}^3$.

**Partie B**

1. Les coordonnées de $\overrightarrow{AM}$ sont :

   $$\begin{array}{l}x+2{,}5=-4{,}5+s+2{,}5=s-2\\
   y-8=4-4s-8=-4s-4\\
   z-4{,}5=5{,}5-2s-4{,}5=-2s+1\end{array}$$

   Le repère est orthonormé, donc :

   $$AM^2=(s-2)^2+(-4s-4)^2+(-2s+1)^2$$

   On développe chaque carré :

   $$\begin{array}{rcl}(s-2)^2&=&s^2-4s+4\\
   (-4s-4)^2&=&16s^2+32s+16\\
   (-2s+1)^2&=&4s^2-4s+1\end{array}$$

   En additionnant, on obtient $AM^2=21s^2+24s+21$.
2. Une distance est positive et la fonction carré est strictement croissante sur $[0\,;\,+\infty[.$ La distance $AM$ est donc minimale lorsque $AM^2$ est minimal.

   La fonction $s\mapsto21s^2+24s+21$ est du second degré et le coefficient de $s^2$ est positif. Elle admet un minimum, atteint en :

   $$s=-\dfrac{24}{2\times21}=-\dfrac{4}{7}$$

   On remplace $s$ par cette valeur dans la représentation paramétrique de $d_2$ :

   $$x=-\dfrac{9}{2}-\dfrac{4}{7}=-\dfrac{71}{14}$$

   puis

   $$y=4+\dfrac{16}{7}=\dfrac{44}{7}$$

   et

   $$z=\dfrac{11}{2}+\dfrac{8}{7}=\dfrac{93}{14}$$

   La distance $AM$ est minimale pour le point $M$ de coordonnées $\left(-\dfrac{71}{14}\,;\,\dfrac{44}{7}\,;\,\dfrac{93}{14}\right)$.
