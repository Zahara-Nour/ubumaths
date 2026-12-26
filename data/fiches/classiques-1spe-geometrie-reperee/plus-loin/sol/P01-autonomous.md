On traduit chaque condition de distance par une équation, en élevant au carré : la troisième coordonnée ajoute seulement un terme.

1. Deux longueurs sont égales si et seulement si leurs carrés sont égaux. On développe d'abord ces carrés :

   $$\begin{align*} MA^2 &= (x-1)^2+(y-2)^2+z^2 \\ &= x^2+y^2+z^2-2x-4y+5 \end{align*}$$

   $$\begin{align*} MB^2 &= (x-3)^2+y^2+(z-4)^2 \\ &= x^2+y^2+z^2-6x-8z+25 \end{align*}$$

   Les termes ~x^2~, ~y^2~ et ~z^2~ se simplifient :

   $$\begin{align*} &MA=MB \\ &\iff -2x-4y+5=-6x-8z+25 \\ &\iff 4x-4y+8z-20=0 \\ &\iff x-y+2z-5=0 \end{align*}$$

   L'équation s'écrit aussi ~x-y+2z=5~ : l'ensemble cherché est **un plan**, d'après l'outil 3.

   Le milieu de $[AB]$ est $I(2\,;1\,;2)$, et ~2-1+2*2-5=0~ : il appartient bien au plan.

   Le vecteur $\overrightarrow{AB}$ a pour coordonnées $(2\,;-2\,;4)$ : c'est le double de $(1\,;-1\,;2)$, formé par les coefficients de l'équation. Les deux vecteurs sont **colinéaires**. Dans le plan, de même, la droite d'équation ~ax+by+c=0~ a pour vecteur normal $(a\,;b)$, et la médiatrice de $[AB]$ a pour vecteur normal $\overrightarrow{AB}$. Le plan médiateur est le plan perpendiculaire à $(AB)$ passant par le milieu de $[AB]$.

2. Le rayon est $\Omega O=\sqrt{1^2+2^2+2^2}=\sqrt{9}=3$. Un point $M(x\,;y\,;z)$ est sur $\mathcal{S}$ si et seulement si $\Omega M^2=9$, donc une équation de $\mathcal{S}$ est :

   $$(x-1)^2+(y-2)^2+(z-2)^2=9$$

   On développe ; les constantes ont pour somme ~1+4+4=9~ :

   $$\begin{align*} &x^2+y^2+z^2-2x-4y-4z+9=9 \\ &\iff x^2+y^2+z^2-2x-4y-4z=0 \end{align*}$$

3. Un point $M(x\,;y\,;k)$ du plan est sur $\mathcal{S}$ si et seulement si :

   $$(x-1)^2+(y-2)^2=9-(k-2)^2$$

   Tout dépend du signe du second membre. On a :

   $$\begin{align*} &9-(k-2)^2>0 \\ &\iff (k-2)^2<9 \\ &\iff -3<k-2<3 \\ &\iff -1<k<5 \end{align*}$$

   - Si ~-1<k<5~, la coupe est **un cercle** de centre $(1\,;2\,;k)$ et de rayon $\sqrt{9-(k-2)^2}$.
   - Si ~k=-1~ ou ~k=5~, l'équation devient ~(x-1)^2+(y-2)^2=0~. Une somme de deux carrés est nulle si et seulement si les deux carrés sont nuls : la coupe est **un seul point**, $(1\,;2\,;-1)$ ou $(1\,;2\,;5)$.
   - Si ~k< -1~ ou ~k>5~, une somme de carrés serait strictement négative, ce qui est impossible : la coupe est **vide**.

   Pour ~k=0~, on obtient ~(x-1)^2+(y-2)^2=5~ : c'est le cercle de centre $(1\,;2\,;0)$ et de rayon $\sqrt{5}$. Pour ~k=5~, c'est le point $(1\,;2\,;5)$. Pour ~k=6~, le second membre vaut ~-7~ : la coupe est vide.

4. Les nombres $MO$ et $2MC$ sont positifs : ils sont égaux si et seulement si leurs carrés le sont. Soit $M(x\,;y\,;z)$.

   $$\begin{align*} &MO=2MC \\ &\iff MO^2=4MC^2 \\ &\iff x^2+y^2+z^2=4\left(x^2+y^2+(z-3)^2\right) \\ &\iff 3x^2+3y^2+3z^2-24z+36=0 \\ &\iff x^2+y^2+z^2-8z+12=0 \end{align*}$$

   Or ~z^2-8z=(z-4)^2-16~. L'équation équivaut donc à :

   $$x^2+y^2+(z-4)^2=4$$

   L'ensemble cherché est **la sphère de centre $(0\,;0\,;4)$ et de rayon ~2~**.
