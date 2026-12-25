On cherche l'équation de chaque section dans un repère orthonormé du plan de coupe : c'est elle qui donne la vraie forme de la courbe.

1.
   a. L'angle entre deux droites a pour cosinus la valeur absolue du produit scalaire de deux vecteurs directeurs, divisée par le produit de leurs normes. Comme $\overrightarrow{OM}\cdot\vec{k}=z$ et $\|\vec{k}\|=1$, ce cosinus est $\dfrac{|z|}{OM}$. Le point $M$ est sur $\mathcal{C}$ si et seulement si ce cosinus vaut $\cos(45^\circ)=\dfrac{1}{\sqrt{2}}$, c'est-à-dire **$|z|=\dfrac{OM}{\sqrt{2}}$**.

      Les deux membres sont positifs, donc l'égalité équivaut à $z^2=\dfrac{OM^2}{2}$, c'est-à-dire à $2z^2=x^2+y^2+z^2$. On obtient $x^2+y^2=z^2$. Le point $O$ vérifie aussi cette équation. **C'est une équation de $\mathcal{C}$.**

   b. Un point de la droite $(OM)$ a pour coordonnées $(tx\,;ty\,;tz)$, où $t$ est un réel. Comme $x^2+y^2=z^2$ :

      $$(tx)^2+(ty)^2=t^2z^2=(tz)^2$$

      Tous les points de $(OM)$ sont donc sur $\mathcal{C}$ : **c'est une génératrice**.

   c. Un point du plan est sur $\mathcal{C}$ si et seulement si $x^2+y^2=h^2$, c'est-à-dire si sa distance au point $(0\,;0\,;h)$ est $|h|$. **L'intersection est le cercle du plan $z=h$, de centre $(0\,;0\,;h)$ et de rayon $|h|$.**

2.
   a. Un point $M(1\,;y\,;z)$ du plan vérifie $\overrightarrow{JM}=z\,\vec{k}+y\,\vec{e}\,'$, donc $X=z$ et $Y=y$. Il est sur $\mathcal{C}$ si et seulement si $1+y^2=z^2$, c'est-à-dire :

      $$X^2-Y^2=1$$

      **C'est une hyperbole**, avec $a=b=1$. De plus $z^2=1+y^2\geqslant1$, donc **$z\geqslant1$ ou $z\leqslant-1$** : il y a une branche sur chaque nappe.

   b. On multiplie et on divise par $\sqrt{1+y^2}+y$, qui est strictement positif :

      $$\begin{align*} \sqrt{1+y^2}-y &= \dfrac{(1+y^2)-y^2}{\sqrt{1+y^2}+y} \\ &= \dfrac{1}{\sqrt{1+y^2}+y} \end{align*}$$

      Le dénominateur tend vers $+\infty$. **La limite est $0$.** Dans le plan de coupe, l'hyperbole se rapproche donc autant qu'on veut de la droite d'équation $z=y$ : c'est une **asymptote**. L'équation $z^2-y^2=1$ ne change pas quand on remplace $y$ par $-y$ ou $z$ par $-z$ : la droite d'équation $z=-y$ est aussi une asymptote.

3.
   a. Le point $(1\,;0\,;1)$ est sur $\mathcal{C}$, car $1^2+0^2=1^2$. D'après la question 1) b), la droite passant par $O$ et dirigée par $\vec{w}$ est une génératrice.

      Le plan $P$ a pour équation $x-z+1=0$ et pour vecteur normal $\begin{pmatrix}1\\0\\-1\end{pmatrix}$. Le produit scalaire de ce vecteur et de $\vec{w}$ est $1+0-1=0$ : la droite est parallèle à $P$. Le point $O$ n'est pas dans $P$, car $0-0+1\neq0$. **La droite est donc strictement parallèle à $P$.**

   b. On remplace $z$ par $x+1$ dans l'équation du cône : $x^2+y^2=(x+1)^2=x^2+2x+1$. **Cette égalité équivaut à $y^2=2x+1$.**

   c. Le point $J$ est dans $P$, car $-\dfrac{1}{2}+1=\dfrac{1}{2}$. Les vecteurs $\vec{e}$ et $\vec{e}\,'$ dirigent $P$, sont orthogonaux et ont pour norme $1$. L'égalité $\overrightarrow{JM}=X\,\vec{e}+Y\,\vec{e}\,'$ donne :

      $$\begin{align*} x &= -\dfrac{1}{2}+\dfrac{X}{\sqrt{2}} \\ y &= Y \end{align*}$$

      On remplace dans $y^2=2x+1$ :

      $$\begin{align*} Y^2 &= -1+\dfrac{2X}{\sqrt{2}}+1 \\ &= \sqrt{2}\,X \end{align*}$$

      **La section est une parabole**, avec $2p=\sqrt{2}$.

4.
   a. Dans $\Pi$, on a $z=\dfrac{3x+7}{4}$. Un point de $\Pi$ est sur $\mathcal{C}$ si et seulement si $16(x^2+y^2)=(3x+7)^2$. On transforme cette équation :

      $$\begin{align*} 16x^2+16y^2 &= 9x^2+42x+49 \\ 7x^2-42x+16y^2 &= 49 \\ 7(x-3)^2-63+16y^2 &= 49 \\ 7(x-3)^2+16y^2 &= 112 \end{align*}$$

   b. Le point $J$ est dans $\Pi$, car $9-16+7=0$. Le vecteur $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ est normal à $\Pi$, et son produit scalaire avec $\vec{e}$ est $\dfrac{12}{5}-\dfrac{12}{5}=0$ : $\vec{e}$ est un vecteur de $\Pi$. Sa norme est $\sqrt{\dfrac{16}{25}+\dfrac{9}{25}}=1$. De même, $\vec{e}\,'$ est un vecteur de $\Pi$, orthogonal à $\vec{e}$ et de norme $1$. **On a bien un repère orthonormé de $\Pi$.**

      On a alors $x=3+\dfrac{4X}{5}$ et $y=Y$. On remplace, puis on divise par $112$ :

      $$\begin{align*} 7\times\dfrac{16X^2}{25}+16Y^2 &= 112 \\ \dfrac{X^2}{25}+\dfrac{Y^2}{7} &= 1 \end{align*}$$

      **C'est une ellipse**, avec $a=5$ et $b=\sqrt{7}$.

   c. L'équation $\dfrac{(x-3)^2}{16}+\dfrac{y^2}{7}=1$ porte sur l'abscisse et l'ordonnée dans l'espace. Le plan $\Pi$ est incliné : quand on avance de $1$ dans la direction de $\vec{e}$, l'abscisse n'augmente que de $\dfrac{4}{5}$. Cette équation décrit donc la section vue de dessus, projetée sur le plan $z=0$. **La projection est une ellipse raccourcie, avec $a=4$ au lieu de $5$.** Pour mesurer de vraies distances, il faut un repère orthonormé du plan de coupe.

5.
   a. On remplace $z$ par $mx+1$ dans l'équation du cône :

      $$x^2+y^2=m^2x^2+2mx+1$$

      **Cette égalité équivaut à $(1-m^2)x^2-2mx+y^2=1$.**

   b. On note $x_J=\dfrac{m}{1-m^2}$, donc $2m=2(1-m^2)x_J$. L'équation s'écrit :

      $$\begin{align*} (1-m^2)(x^2-2x_Jx)+y^2 &= 1 \\ (1-m^2)(x-x_J)^2+y^2 &= 1+(1-m^2)x_J^2 \end{align*}$$

      Le second membre est égal à :

      $$1+\dfrac{m^2}{1-m^2}=\dfrac{1}{1-m^2}$$

      Dans le repère choisi, $x-x_J=\dfrac{X}{\sqrt{1+m^2}}$ et $y=Y$. On remplace, puis on multiplie par $1-m^2$, qui n'est pas nul :

      $$\begin{align*} \dfrac{1-m^2}{1+m^2}X^2+Y^2 &= \dfrac{1}{1-m^2} \\ \dfrac{(1-m^2)^2}{1+m^2}X^2+(1-m^2)Y^2 &= 1 \end{align*}$$

   c. Le coefficient de $X^2$ est strictement positif. Tout dépend du signe de $1-m^2$, le coefficient de $Y^2$.

      - Si $m=0$, l'équation est $X^2+Y^2=1$ : **un cercle**.
      - Si $0<m<1$, les deux coefficients sont strictement positifs et différents : **une ellipse**.
      - Si $m=1$, c'est le plan $P$ de la question 3) : **une parabole**.
      - Si $m>1$, le coefficient de $Y^2$ est strictement négatif : **une hyperbole**.

      Dans le plan d'équation $y=0$, le cône a pour équation $x^2=z^2$ : ses génératrices ont pour équations $z=x$ et $z=-x$, de pentes $1$ et $-1$. **Le plan donne une ellipse ou un cercle s'il est moins pentu que les génératrices, une parabole s'il a la même pente, une hyperbole s'il est plus pentu.**

      (Pour $0<m<1$, si les deux coefficients étaient égaux, on aurait $1-m^2=1+m^2$, donc $m=0$.)

6.
   a. Soit $\vec{d}$ le vecteur directeur de la génératrice qui a pour norme $1$ et une cote positive. L'angle entre la génératrice et l'axe mesure $45^\circ$, donc $\vec{d}\cdot\vec{k}=\dfrac{\sqrt{2}}{2}$. C'est la cote de $\vec{d}$. Le projeté orthogonal $T$ de $\Omega$ vérifie :

      $$\begin{align*} \overrightarrow{OT} &= \left(\overrightarrow{O\Omega}\cdot\vec{d}\right)\vec{d} \\ &= \dfrac{s\sqrt{2}}{2}\,\vec{d} \end{align*}$$

      La cote de $T$ est donc $\dfrac{s\sqrt{2}}{2}\times\dfrac{\sqrt{2}}{2}=\dfrac{s}{2}$, et $OT=\dfrac{s\sqrt{2}}{2}=\dfrac{s}{\sqrt{2}}$. Le triangle $OT\Omega$ est rectangle en $T$, donc :

      $$\Omega T^2=s^2-\dfrac{s^2}{2}=\dfrac{s^2}{2}$$

      **Donc $\Omega T=\dfrac{s}{\sqrt{2}}$, la même valeur pour toutes les génératrices.**

   b. La droite passant par $\Omega$ et orthogonale à $\Pi$ est l'ensemble des points $(3t\,;0\,;s-4t)$, avec $t$ réel. Elle coupe $\Pi$ quand :

      $$\begin{align*} 9t-4(s-4t)+7 &= 0 \\ 25t &= 4s-7 \end{align*}$$

      Le vecteur $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ a pour norme $5$. La distance de $\Omega$ à $\Pi$ est donc $5|t|$, c'est-à-dire **$\dfrac{|4s-7|}{5}$**.

      D'après la question a), la sphère de centre $\Omega$ qui touche le cône a pour rayon $\dfrac{s}{\sqrt{2}}$. Elle touche aussi $\Pi$ si et seulement si $\dfrac{|4s-7|}{5}=\dfrac{s}{\sqrt{2}}$, c'est-à-dire $\sqrt{2}\,|4s-7|=5s$. Il y a deux cas.

      Si $4s-7<0$ : $7\sqrt{2}-4\sqrt{2}\,s=5s$, donc $s=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}\approx0.93$.

      Si $4s-7\geqslant0$ : $4\sqrt{2}\,s-7\sqrt{2}=5s$, donc $s=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}\approx15.07$.

      Comme $\dfrac{7}{4}=1.75$, chaque valeur vérifie la condition de son cas. **On obtient $s_1=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}$ et $s_2=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}$.**

   c. Soit $R_1$ le rayon de la première sphère. Le point $T_1$ est le projeté orthogonal de $\Omega_1$ sur $(OM)$, et $F_1$ est son projeté orthogonal sur $\Pi$, qui contient $M$. Le théorème de Pythagore donne :

      $$\begin{align*} \Omega_1M^2 &= R_1^2+MT_1^2 \\ \Omega_1M^2 &= R_1^2+MF_1^2 \end{align*}$$

      Donc $MT_1^2=MF_1^2$, et **$MF_1=MT_1$**. Le même raisonnement avec la seconde sphère donne **$MF_2=MT_2$**.

   d. Avec le repère de la question 4) b), la cote de $M$ est $z=4+\dfrac{3X}{5}$. Comme $\dfrac{X^2}{25}\leqslant1$, on a $-5\leqslant X\leqslant5$. **Donc $1\leqslant z\leqslant7$.**

      D'après la question a), les cotes de $T_1$ et de $T_2$ sont $\dfrac{s_1}{2}\approx0.46$ et $\dfrac{s_2}{2}\approx7.54$. Les trois points sont sur une même génératrice, et la cote de $M$ est comprise entre celles de $T_1$ et de $T_2$ : **$M$ est sur le segment $[T_1T_2]$**.

      Donc $MF_1+MF_2=MT_1+MT_2=T_1T_2$. Or $T_1$ et $T_2$ sont sur la même demi-droite d'origine $O$, avec $OT_1=\dfrac{s_1}{\sqrt{2}}$ et $OT_2=\dfrac{s_2}{\sqrt{2}}$. Ainsi :

      $$\begin{align*} T_1T_2 &= \dfrac{s_2-s_1}{\sqrt{2}} \\ &= \dfrac{7}{4\sqrt{2}-5}-\dfrac{7}{4\sqrt{2}+5} \\ &= \dfrac{7\times10}{(4\sqrt{2})^2-5^2} \\ &= \dfrac{70}{7}=10 \end{align*}$$

      **Pour tout point $M$ de l'ellipse, la somme $MF_1+MF_2$ des distances aux deux foyers est la même : elle vaut $10$.** C'est aussi la longueur $2a$ de l'ellipse, de $X=-5$ à $X=5$.
