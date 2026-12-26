Une lampe torche éclaire un mur : son faisceau a la forme d'un cône. Selon l'inclinaison de la lampe, le bord de la tache de lumière change de forme. On va étudier ces courbes, appelées **coniques**. L'espace est muni d'un repère orthonormé d'origine $O$, et l'axe $(Oz)$ est dirigé par $\vec{k}\begin{pmatrix}0\\0\\1\end{pmatrix}$.

**Le cône.** Soit $\mathcal{C}$ l'ensemble formé de $O$ et des points $M$ tels que l'angle entre les droites $(OM)$ et $(Oz)$ mesure $45^\circ$. C'est un **cône** de sommet $O$ et d'axe $(Oz)$. Il a deux parties, ses **nappes** : l'une au-dessus de $O$ ($z>0$), l'autre au-dessous ($z<0$). Une **génératrice** est une droite passant par $O$ et contenue dans $\mathcal{C}$.

**Trois courbes.** Dans un plan muni d'un repère orthonormé, on note $(X\,;Y)$ les coordonnées d'un point. Soit $a$, $b$ et $p$ des nombres strictement positifs.

- La courbe d'équation $\dfrac{X^2}{a^2}+\dfrac{Y^2}{b^2}=1$ est une **ellipse** (un cercle si $a=b$).
- La courbe d'équation $Y^2=2pX$ est une **parabole**.
- La courbe d'équation $\dfrac{X^2}{a^2}-\dfrac{Y^2}{b^2}=1$ est une **hyperbole** ; elle a deux branches.

**Un repère dans un plan de l'espace.** On choisit un point $J$ du plan et deux vecteurs $\vec{e}$ et $\vec{e}\,'$ de ce plan, orthogonaux et de norme $1$. Un point $M$ du plan a pour coordonnées $(X\,;Y)$ dans ce repère orthonormé quand $\overrightarrow{JM}=X\,\vec{e}+Y\,\vec{e}\,'$. Dans tout l'exercice, $\vec{e}\,'\begin{pmatrix}0\\1\\0\end{pmatrix}$.

1. **Un plan parallèle à l'axe.** Démontrer que $\mathcal{C}$ a pour équation $x^2+y^2=z^2$. En déduire que la section de $\mathcal{C}$ par le plan d'équation $x=1$ est une hyperbole. On pourra choisir $\vec{e}=\vec{k}$. Soit $y$ un réel positif. Étudier la limite de $\sqrt{1+y^2}-y$ quand $y$ tend vers $+\infty$, puis interpréter le résultat.
2. **Un plan parallèle à une génératrice.** Démontrer que la droite passant par $O$ et dirigée par $\vec{w}\begin{pmatrix}1\\0\\1\end{pmatrix}$ est une génératrice, strictement parallèle au plan $P$ d'équation $z=x+1$. Déterminer la nature de la section de $\mathcal{C}$ par $P$. On pourra choisir $J\left(-\dfrac{1}{2}\,;0\,;\dfrac{1}{2}\right)$.
3. **Un plan moins incliné.** Soit $\Pi$ le plan d'équation $3x-4z+7=0$. En choisissant $J(3\,;0\,;4)$, démontrer que la section de $\mathcal{C}$ par $\Pi$ est l'ellipse d'équation $\dfrac{X^2}{25}+\dfrac{Y^2}{7}=1$.
4. **Les boules de Dandelin.** En 1822, Dandelin place dans le cône deux boules qui touchent à la fois le cône et le plan $\Pi$. Leurs centres sont $\Omega_1(0\,;0\,;s_1)$ et $\Omega_2(0\,;0\,;s_2)$, avec $0<s_1<s_2$. Elles touchent $\Pi$ en $F_1$ et en $F_2$. La figure montre la coupe par le plan d'équation $y=0$.

   ```figure
   fenetre: -7.6 ; 10.4 ; -0.9 ; 9.6
   taille: grande
   description: Coupe par le plan y = 0 : deux demi-droites issues de O forment le cône, une droite inclinée est la trace du plan. Un petit cercle, au-dessus de O et sous la droite inclinée, la touche en F1 ; un grand cercle, dont seul le bas est tracé, est au-dessus de la droite inclinée et la touche en F2. Les deux cercles touchent les deux demi-droites.
   ---
   segment(point(0, 0, visible=faux), point(-7.4, 7.4, visible=faux), couleur="noir", epaisseur=2)
   segment(point(0, 0, visible=faux), point(9.4, 9.4, visible=faux), couleur="noir", epaisseur=2)
   cercle(point(0, 0.929, visible=faux), rayon=0.657, couleur="bleu", epaisseur=2)
   arc(point(-9.023, 9.4, visible=faux), point(0, 15.071, visible=faux), point(9.023, 9.4, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(-3.1, -0.575, visible=faux), point(9.8, 9.1, visible=faux), couleur="orange", epaisseur=2)
   O = point(0, 0, couleur="noir", etiquette="aucune")
   texte(-0.601, -0.601, "O")
   F1 = point(-0.394, 1.454, couleur="noir", etiquette="aucune")
   texte(-0.882, 2.151, "F₁")
   F2 = point(6.394, 6.546, couleur="noir", etiquette="aucune")
   texte(5.907, 7.242, "F₂")
   texte(9.9, 8, "Π")
   ```

   **Ce que veut dire « toucher ».** La sphère de centre $\Omega$ et de rayon $R$ est l'ensemble des points situés à la distance $R$ de $\Omega$. Soit $T$ le projeté orthogonal de $\Omega$ sur une droite ou sur un plan. Tout autre point $M$ de cette droite ou de ce plan vérifie $\Omega M^2=\Omega T^2+TM^2$, donc $\Omega M>\Omega T$. Si $\Omega T=R$, le point $T$ est donc le seul point commun avec la sphère : la sphère **touche** la droite ou le plan en $T$. Une boule touche le cône quand elle touche toutes ses génératrices.

   a. Démontrer que $s_1$ et $s_2$ sont les solutions strictement positives de l'équation $\dfrac{s}{\sqrt{2}}=\dfrac{|4s-7|}{5}$, puis les calculer.
   b. Soit $M$ un point de l'ellipse. La génératrice $(OM)$ touche les deux sphères en $T_1$ et en $T_2$. Démontrer que $MF_1=MT_1$ et $MF_2=MT_2$, puis que $M$ est sur le segment $[T_1T_2]$. On pourra comparer les cotes de $M$, $T_1$ et $T_2$. En déduire que la somme $MF_1+MF_2$ est la même pour tous les points de l'ellipse, et la calculer. Les points $F_1$ et $F_2$ sont les **foyers** de l'ellipse.
