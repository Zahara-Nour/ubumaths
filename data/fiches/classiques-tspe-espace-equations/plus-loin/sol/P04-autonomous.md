On cherche l'équation de chaque section dans un repère orthonormé du plan de coupe : c'est elle qui donne la vraie forme de la courbe.

1. **L'équation du cône.** Soit $M(x\,;y\,;z)$ un point différent de $O$. Comme $\overrightarrow{OM}\cdot\vec{k}=z$ et $\|\vec{k}\|=1$, le cosinus de l'angle entre les droites $(OM)$ et $(Oz)$ est $\dfrac{|z|}{OM}$. Le point $M$ est sur $\mathcal{C}$ si et seulement si $\dfrac{|z|}{OM}=\cos(45^\circ)=\dfrac{1}{\sqrt{2}}$. Les nombres sont positifs, donc cela équivaut à $2z^2=OM^2=x^2+y^2+z^2$, c'est-à-dire à $x^2+y^2=z^2$. Le point $O$ vérifie aussi cette équation. **C'est une équation de $\mathcal{C}$.**

   **La section.** Dans le plan $x=1$, on choisit $J(1\,;0\,;0)$ et $\vec{e}=\vec{k}$. Un point $M(1\,;y\,;z)$ vérifie $\overrightarrow{JM}=z\,\vec{k}+y\,\vec{e}\,'$, donc $X=z$ et $Y=y$. Il est sur $\mathcal{C}$ si et seulement si $1+y^2=z^2$, c'est-à-dire :

   $$X^2-Y^2=1$$

   **C'est une hyperbole**, avec $a=b=1$. Comme $z^2\geqslant1$, elle a une branche sur chaque nappe.

   **La limite.** On multiplie et on divise par $\sqrt{1+y^2}+y$, qui est strictement positif :

   $$\begin{align*} \sqrt{1+y^2}-y &= \dfrac{(1+y^2)-y^2}{\sqrt{1+y^2}+y} \\ &= \dfrac{1}{\sqrt{1+y^2}+y} \end{align*}$$

   Le dénominateur tend vers $+\infty$ : **la limite est $0$**. Or $\sqrt{1+y^2}$ est la cote du point d'ordonnée $y$ sur la branche du haut. Dans le plan de coupe, l'hyperbole se rapproche donc autant qu'on veut de la droite d'équation $z=y$ : c'est une **asymptote**. L'équation $z^2-y^2=1$ ne change pas quand on remplace $y$ par $-y$ : la droite d'équation $z=-y$ est aussi une asymptote.

2. **La génératrice.** Un point de la droite a pour coordonnées $(t\,;0\,;t)$, où $t$ est un réel. Il vérifie $t^2+0^2=t^2$ : la droite est contenue dans $\mathcal{C}$ et passe par $O$, **c'est une génératrice**. Le plan $P$ a pour équation $x-z+1=0$ et pour vecteur normal $\begin{pmatrix}1\\0\\-1\end{pmatrix}$. Le produit scalaire de ce vecteur et de $\vec{w}$ est $1+0-1=0$, donc la droite est parallèle à $P$. Le point $O$ n'est pas dans $P$, car $0-0+1\neq0$. **Elle est donc strictement parallèle à $P$.**

   **Le repère.** Le point $J$ est dans $P$, car $-\dfrac{1}{2}+1=\dfrac{1}{2}$. Les vecteurs $\vec{w}$ et $\vec{e}\,'$ sont orthogonaux au vecteur normal, et orthogonaux entre eux. Comme $\|\vec{w}\|=\sqrt{2}$, on choisit $\vec{e}=\dfrac{1}{\sqrt{2}}\vec{w}$. Alors :

   $$\begin{align*} x &= -\dfrac{1}{2}+\dfrac{X}{\sqrt{2}} \\ y &= Y \end{align*}$$

   **La section.** On remplace $z$ par $x+1$ dans l'équation du cône : $x^2+y^2=x^2+2x+1$, c'est-à-dire $y^2=2x+1$. Dans le repère de $P$ :

   $$\begin{align*} Y^2 &= -1+\dfrac{2X}{\sqrt{2}}+1 \\ &= \sqrt{2}\,X \end{align*}$$

   **La section est une parabole**, avec $2p=\sqrt{2}$.

3. **Le repère.** Le point $J$ est dans $\Pi$, car $9-16+7=0$. Le vecteur $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ est normal à $\Pi$. Le vecteur $\begin{pmatrix}4\\0\\3\end{pmatrix}$ lui est orthogonal, car $12-12=0$, et sa norme est $5$. On choisit donc $\vec{e}$ de coordonnées $\dfrac{4}{5}$, $0$ et $\dfrac{3}{5}$. Le vecteur $\vec{e}\,'$ est aussi un vecteur de $\Pi$, orthogonal à $\vec{e}$. On obtient :

   $$\begin{align*} x &= 3+\dfrac{4X}{5} \\ y &= Y \\ z &= 4+\dfrac{3X}{5} \end{align*}$$

   **La section.** Dans $\Pi$, on a $z=\dfrac{3x+7}{4}$. Un point de $\Pi$ est sur $\mathcal{C}$ si et seulement si $16(x^2+y^2)=(3x+7)^2$. On transforme cette équation :

   $$\begin{align*} 16x^2+16y^2 &= 9x^2+42x+49 \\ 7x^2-42x+16y^2 &= 49 \\ 7(x-3)^2+16y^2 &= 112 \end{align*}$$

   On remplace $x-3$ par $\dfrac{4X}{5}$ et $y$ par $Y$, puis on divise par $112$ :

   $$\begin{align*} 7\times\dfrac{16X^2}{25}+16Y^2 &= 112 \\ \dfrac{X^2}{25}+\dfrac{Y^2}{7} &= 1 \end{align*}$$

   **La section est bien cette ellipse**, avec $a=5$ et $b=\sqrt{7}$.

4.
   a. **La distance aux génératrices.** Soit $\Omega(0\,;0\,;s)$, avec $s>0$, et $T$ son projeté orthogonal sur une génératrice. Soit $\vec{d}$ le vecteur directeur de cette génératrice qui a pour norme $1$ et une cote positive. L'angle entre la génératrice et l'axe mesure $45^\circ$, donc la cote de $\vec{d}$ est $\vec{d}\cdot\vec{k}=\dfrac{\sqrt{2}}{2}$. Alors :

      $$\begin{align*} \overrightarrow{OT} &= \left(\overrightarrow{O\Omega}\cdot\vec{d}\right)\vec{d} \\ &= \dfrac{s\sqrt{2}}{2}\,\vec{d} \end{align*}$$

      Donc $OT=\dfrac{s}{\sqrt{2}}$, et la cote de $T$ est $\dfrac{s\sqrt{2}}{2}\times\dfrac{\sqrt{2}}{2}=\dfrac{s}{2}$. Le triangle $OT\Omega$ est rectangle en $T$ :

      $$\Omega T^2=s^2-\dfrac{s^2}{2}=\dfrac{s^2}{2}$$

      La distance de $\Omega$ à chaque génératrice est donc $\dfrac{s}{\sqrt{2}}$ : c'est le rayon de la sphère de centre $\Omega$ qui touche le cône.

      **La distance au plan.** La droite passant par $\Omega$ et orthogonale à $\Pi$ est l'ensemble des points $(3t\,;0\,;s-4t)$, avec $t$ réel. Elle coupe $\Pi$ quand $9t-4(s-4t)+7=0$, donc quand $25t=4s-7$. Le vecteur $\begin{pmatrix}3\\0\\-4\end{pmatrix}$ a pour norme $5$ : la distance de $\Omega$ à $\Pi$ est $5|t|=\dfrac{|4s-7|}{5}$.

      **L'équation.** La sphère qui touche le cône touche aussi $\Pi$ si et seulement si ces deux distances sont égales : $\dfrac{s}{\sqrt{2}}=\dfrac{|4s-7|}{5}$, c'est-à-dire $5s=\sqrt{2}\,|4s-7|$. Il y a deux cas.

      Si $4s-7<0$ : $5s=7\sqrt{2}-4\sqrt{2}\,s$, donc $s=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}\approx0.93$.

      Si $4s-7\geqslant0$ : $5s=4\sqrt{2}\,s-7\sqrt{2}$, donc $s=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}\approx15.07$.

      Comme $\dfrac{7}{4}=1.75$, chaque valeur vérifie la condition de son cas. **On obtient $s_1=\dfrac{7\sqrt{2}}{4\sqrt{2}+5}$ et $s_2=\dfrac{7\sqrt{2}}{4\sqrt{2}-5}$.**

   b. **Des longueurs égales.** Soit $R_1$ le rayon de la première sphère. Le point $T_1$ est le projeté orthogonal de $\Omega_1$ sur $(OM)$, et $F_1$ est son projeté orthogonal sur $\Pi$, qui contient $M$. Le théorème de Pythagore donne :

      $$\begin{align*} \Omega_1M^2 &= R_1^2+MT_1^2 \\ \Omega_1M^2 &= R_1^2+MF_1^2 \end{align*}$$

      Donc **$MF_1=MT_1$**. Le même raisonnement avec la seconde sphère donne **$MF_2=MT_2$**.

      **La position de $M$.** D'après la question 3), la cote de $M$ est $z=4+\dfrac{3X}{5}$, avec $\dfrac{X^2}{25}\leqslant1$, donc $-5\leqslant X\leqslant5$. Ainsi $1\leqslant z\leqslant7$. D'après la question a), les cotes de $T_1$ et de $T_2$ sont $\dfrac{s_1}{2}\approx0.46$ et $\dfrac{s_2}{2}\approx7.54$. Les trois points sont sur une même génératrice, et la cote de $M$ est comprise entre les deux autres : **$M$ est sur le segment $[T_1T_2]$**.

      **La somme.** Donc $MF_1+MF_2=MT_1+MT_2=T_1T_2$. Or $T_1$ et $T_2$ sont sur la même demi-droite d'origine $O$, avec $OT_1=\dfrac{s_1}{\sqrt{2}}$ et $OT_2=\dfrac{s_2}{\sqrt{2}}$ :

      $$\begin{align*} T_1T_2 &= \dfrac{s_2-s_1}{\sqrt{2}} \\ &= \dfrac{7}{4\sqrt{2}-5}-\dfrac{7}{4\sqrt{2}+5} \\ &= \dfrac{7\times10}{(4\sqrt{2})^2-5^2} \\ &= \dfrac{70}{7}=10 \end{align*}$$

      **Pour tout point $M$ de l'ellipse, $MF_1+MF_2=10$.** C'est aussi la longueur $2a$ de l'ellipse, de $X=-5$ à $X=5$.
