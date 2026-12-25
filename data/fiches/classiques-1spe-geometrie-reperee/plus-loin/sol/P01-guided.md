On traduit chaque condition de distance par une équation, en élevant au carré : la troisième coordonnée ajoute seulement un terme.

1.
   a. Les points $A$ et $K$ ne diffèrent que par la première coordonnée : $AK=|x_B-x_A|$, donc $AK^2=(x_B-x_A)^2$. De même, $K$ et $H$ ne diffèrent que par la deuxième : $KH^2=(y_B-y_A)^2$.

      Les arêtes $[AK]$ et $[KH]$ du pavé sont perpendiculaires, donc le triangle $AKH$ est rectangle en $K$. D'après le théorème de Pythagore :

      $$AH^2=(x_B-x_A)^2+(y_B-y_A)^2$$

   b. L'arête $[HB]$ est perpendiculaire à la face du bas, donc à toutes les droites de cette face, en particulier à $(AH)$. Le triangle $AHB$ est **rectangle en $H$**, d'hypoténuse $[AB]$. De plus $HB^2=(z_B-z_A)^2$. On applique une deuxième fois le théorème de Pythagore :

      $$\begin{align*} AB^2 &= AH^2+HB^2 \\ &= (x_B-x_A)^2+(y_B-y_A)^2+(z_B-z_A)^2 \end{align*}$$

      Une distance est positive : en prenant la racine carrée, on obtient la formule. Si deux coordonnées sont égales, le pavé est aplati, mais la formule reste vraie : le terme correspondant vaut ~0~.

   c. $$\begin{align*} &\sqrt{(3-1)^2+(3-0)^2+(8-2)^2} \\ &= \sqrt{4+9+36} \\ &= \sqrt{49}=7 \end{align*}$$

      La distance des deux points est **~7~**.

2.
   a. $$\begin{align*} MA^2 &= (x-1)^2+(y-2)^2+z^2 \\ &= x^2+y^2+z^2-2x-4y+5 \end{align*}$$

      $$\begin{align*} MB^2 &= (x-3)^2+y^2+(z-4)^2 \\ &= x^2+y^2+z^2-6x-8z+25 \end{align*}$$

   b. Deux longueurs sont égales si et seulement si leurs carrés sont égaux. Les termes ~x^2~, ~y^2~ et ~z^2~ se simplifient :

      $$\begin{align*} &MA=MB \\ &\iff MA^2=MB^2 \\ &\iff -2x-4y+5=-6x-8z+25 \\ &\iff 4x-4y+8z-20=0 \\ &\iff x-y+2z-5=0 \end{align*}$$

      Cette équation s'écrit aussi ~x-y+2z=5~ : d'après l'outil 3, l'ensemble cherché est **un plan**.

   c. $I\left(\dfrac{1+3}{2}\,;\dfrac{2+0}{2}\,;\dfrac{0+4}{2}\right)$, c'est-à-dire **$I(2\,;1\,;2)$**. On calcule ~2-1+2*2-5=0~ : $I$ **appartient** au plan, ce qui est normal puisque $IA=IB$.

      Pour $O$, on trouve ~0-0+2*0-5=-5~, qui n'est pas nul : $O$ **n'appartient pas** au plan. En effet $OA=\sqrt{5}$ et $OB=\sqrt{25}=5$.

   d. $\overrightarrow{AB}$ a pour coordonnées $(3-1\,;0-2\,;4-0)$, c'est-à-dire **$(2\,;-2\,;4)$**. C'est le double de $(1\,;-1\,;2)$, formé par les coefficients de l'équation : les deux vecteurs sont colinéaires.

      Dans le plan, la droite d'équation ~ax+by+c=0~ a pour vecteur normal $(a\,;b)$, et la médiatrice de $[AB]$ a pour vecteur normal $\overrightarrow{AB}$. Il en est de même dans l'espace : le plan médiateur de $[AB]$ est le plan **perpendiculaire à $(AB)$ passant par le milieu de $[AB]$**.

3.
   a. Le rayon est la distance de $\Omega$ à $O$ :

      $$\Omega O=\sqrt{1^2+2^2+2^2}=\sqrt{9}=3$$

      Un point $M(x\,;y\,;z)$ est sur $\mathcal{S}$ si et seulement si $\Omega M^2=9$. Une équation de $\mathcal{S}$ est donc :

      $$(x-1)^2+(y-2)^2+(z-2)^2=9$$

   b. On développe les trois carrés ; les constantes ont pour somme ~1+4+4=9~ :

      $$\begin{align*} &x^2+y^2+z^2-2x-4y-4z+9=9 \\ &\iff x^2+y^2+z^2-2x-4y-4z=0 \end{align*}$$

      On vérifie que les coordonnées de $O$ conviennent.

   c. Les trois formes canoniques sont :

      $$\begin{align*} x^2-2x &= (x-1)^2-1 \\ y^2-4y &= (y-2)^2-4 \\ z^2-4z &= (z-2)^2-4 \end{align*}$$

      L'équation développée équivaut donc à ~(x-1)^2+(y-2)^2+(z-2)^2=1+4+4~. Le second membre vaut ~9=3^2~ : on retrouve la sphère **de centre $(1\,;2\,;2)$ et de rayon ~3~**.

4.
   a. On remplace ~z~ par ~k~ dans l'équation de $\mathcal{S}$ :

      $$\begin{align*} &(x-1)^2+(y-2)^2+(k-2)^2=9 \\ &\iff (x-1)^2+(y-2)^2=9-(k-2)^2 \end{align*}$$

   b. On remplace ~k~ par sa valeur.

      - Pour ~k=0~, l'équation devient ~(x-1)^2+(y-2)^2=5~ : la coupe est **le cercle** de centre $(1\,;2\,;0)$ et de rayon $\sqrt{5}$, dans le plan ~z=0~.
      - Pour ~k=5~, elle devient ~(x-1)^2+(y-2)^2=0~. Une somme de deux carrés est nulle si et seulement si les deux carrés sont nuls : ~x=1~ et ~y=2~. La coupe est **un seul point**, $(1\,;2\,;5)$.
      - Pour ~k=6~, elle devient ~(x-1)^2+(y-2)^2=-7~. Une somme de carrés n'est jamais négative : la coupe est **vide**.

   c. Tout dépend du signe de ~9-(k-2)^2~. On a :

      $$\begin{align*} &9-(k-2)^2>0 \\ &\iff (k-2)^2<9 \\ &\iff -3<k-2<3 \\ &\iff -1<k<5 \end{align*}$$

      - Si ~-1<k<5~, la coupe est **un cercle** de centre $(1\,;2\,;k)$ et de rayon $\sqrt{9-(k-2)^2}$. Le plus grand est obtenu pour ~k=2~ : le plan passe alors par $\Omega$ et le rayon vaut ~3~.
      - Si ~k=-1~ ou ~k=5~, la coupe est **un seul point**, $(1\,;2\,;-1)$ ou $(1\,;2\,;5)$.
      - Si ~k< -1~ ou ~k>5~, la coupe est **vide**.

5.
   a. Les nombres $MO$ et $2MC$ sont positifs : ils sont égaux si et seulement si leurs carrés le sont, c'est-à-dire $MO^2=4MC^2$. Or $MO^2=x^2+y^2+z^2$ et $MC^2=x^2+y^2+(z-3)^2$. Donc :

      $$\begin{align*} &MO=2MC \\ &\iff x^2+y^2+z^2=4\left(x^2+y^2+z^2-6z+9\right) \\ &\iff 3x^2+3y^2+3z^2-24z+36=0 \\ &\iff x^2+y^2+z^2-8z+12=0 \end{align*}$$

   b. On a ~z^2-8z=(z-4)^2-16~. L'équation équivaut donc à :

      $$x^2+y^2+(z-4)^2=4$$

      L'ensemble cherché est **la sphère de centre $(0\,;0\,;4)$ et de rayon ~2~**. Par exemple, le point $(0\,;0\,;2)$ convient : il est à la distance ~2~ de $O$ et à la distance ~1~ de $C$.
