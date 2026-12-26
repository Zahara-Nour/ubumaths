Le projeté orthogonal s'obtient en suivant un vecteur normal à la droite. La formule trouvée ramène ensuite les questions de tangence et d'égale distance à des équations.

1. Le vecteur $\vec{n}\begin{pmatrix}3\\4\end{pmatrix}$ est normal à ~d~, et ~(AH)~ est perpendiculaire à ~d~. Il existe donc un nombre réel ~k~ tel que $\overrightarrow{HA}=k\vec{n}$, c'est-à-dire $H(5-3k\,;5-4k)$. Le point ~H~ appartient à ~d~, donc :

   $$\begin{align*} 3(5-3k)+4(5-4k)-10 &= 0 \\ 25-25k &= 0 \\ k &= 1 \end{align*}$$

   Ainsi **$H(2\,;1)$**, et $AH=\sqrt{(2-5)^2+(1-5)^2}=\sqrt{25}$, donc **~AH=5~**.

   Soit ~M~ un point de ~d~ différent de ~H~. Le triangle ~AHM~ est rectangle en ~H~. D'après le théorème de Pythagore, ~AM^2=AH^2+HM^2~. Comme ~HM^2>0~, on a ~AM^2>AH^2~, donc ~AM>AH~ : **~H~ est le point de ~d~ le plus proche de ~A~**.

2. Le point ~H~ appartient à ~d~, donc :

   $$\begin{align*} a(x_0-ka)+b(y_0-kb)+c &= 0 \\ ax_0+by_0+c &= k(a^2+b^2) \end{align*}$$

   Comme ~a~ et ~b~ ne sont pas tous les deux nuls, ~a^2+b^2>0~ et $k=\dfrac{ax_0+by_0+c}{a^2+b^2}$.

   Le vecteur $\overrightarrow{HA}$ a pour coordonnées ~ka~ et ~kb~, donc :

   $$\begin{align*} AH^2 &= k^2(a^2+b^2) \\ &= \dfrac{(ax_0+by_0+c)^2}{a^2+b^2} \end{align*}$$

   On prend la racine carrée. Celle du numérateur est $|ax_0+by_0+c|$, donc :

   $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

   Contrôle sur l'exemple : $\dfrac{|15+20-10|}{\sqrt{9+16}}=\dfrac{25}{5}=5$.

3. Soit un cercle de centre $\Omega$ et de rayon ~R~, ~d~ une droite, ~h~ la distance de $\Omega$ à ~d~ et ~H~ le projeté orthogonal de $\Omega$ sur ~d~. Pour tout point ~M~ de ~d~, $\Omega M^2=h^2+HM^2$, par le théorème de Pythagore ou, si deux des points sont confondus, immédiatement. Donc ~M~ est sur le cercle si et seulement si ~HM^2=R^2-h^2~.

   Si ~h>R~, alors ~R^2-h^2<0~ : il n'y a aucun point commun. Si ~h<R~, alors $HM=\sqrt{R^2-h^2}$, strictement positif : il y a deux points communs, un de chaque côté de ~H~. Si ~h=R~, alors ~HM=0~ : le seul point commun est ~H~.

   **La droite touche le cercle en un seul point, c'est-à-dire lui est tangente, si et seulement si ~h=R~.**

   On cherche maintenant les tangentes passant par $P(0\,;5)$. La droite d'équation ~x=0~ passe par le centre ~O~ : elle n'est pas tangente. Toute autre droite passant par ~P~ a une équation de la forme ~y=mx+5~, soit ~mx-y+5=0~. Sa distance à ~O~ est $\dfrac{5}{\sqrt{m^2+1}}$. Elle est tangente si et seulement si cette distance vaut ~3~. Les nombres sont positifs, donc on peut élever au carré :

   $$\begin{align*} \dfrac{25}{m^2+1} &= 9 \\ m^2+1 &= \dfrac{25}{9} \\ m^2 &= \dfrac{16}{9} \end{align*}$$

   Donc $m=\dfrac{4}{3}$ ou $m=-\dfrac{4}{3}$. Les deux tangentes ont pour équations **$y=\dfrac{4}{3}x+5$ et $y=-\dfrac{4}{3}x+5$**.

   ```figure
   fenetre: -6 ; 6 ; -3.6 ; 5.8
   axes: oui
   graduations: non
   taille: moyenne
   description: Le cercle de centre O et de rayon 3 et les deux tangentes issues du point P(0 ; 5).
   ---
   O = point(0, 0, etiquette="bas-gauche")
   cercle(O, 3, couleur="bleu", epaisseur=2)
   P = point(0, 5, etiquette="droite")
   droite(P, point(3, 1, visible=faux), couleur="orange", epaisseur=2)
   droite(P, point(-3, 1, visible=faux), couleur="orange", epaisseur=2)
   segment(O, point(2.4, 1.8, etiquette="aucune"), couleur="noir", trait="tirets")
   segment(O, point(-2.4, 1.8, etiquette="aucune"), couleur="noir", trait="tirets")
   ```

4. La distance de $M(x\,;y)$ à la droite est $\dfrac{|3x+4y-10|}{5}$, et sa distance à l'axe des abscisses est $|y|$. Ces distances sont égales si et seulement si $|3x+4y-10|=|5y|$, c'est-à-dire ~3x+4y-10=5y~ ou ~3x+4y-10=-5y~. L'ensemble cherché est formé des deux droites d'équations **~3x-y-10=0~ et ~3x+9y-10=0~**.

   Elles ont pour vecteurs normaux $\begin{pmatrix}3\\-1\end{pmatrix}$ et $\begin{pmatrix}3\\9\end{pmatrix}$. Leur produit scalaire est $3\times3+(-1)\times9=0$ : **ces deux droites sont perpendiculaires**.

   Elles se coupent au point $I\left(\dfrac{10}{3}\,;0\right)$, où la droite ~d~ coupe l'axe des abscisses. Ce sont les **bissectrices** des angles formés par ~d~ et cet axe, en orange sur la figure.

   ```figure
   fenetre: -3 ; 9 ; -4 ; 5
   axes: oui
   graduations: non
   taille: moyenne
   description: La droite d, l'axe des abscisses et les deux droites perpendiculaires formées des points à égale distance de d et de l'axe. Les quatre droites passent par I.
   ---
   I = point(10/3, 0, etiquette="aucune")
   droite(I, point(-2, 4, visible=faux), couleur="bleu", epaisseur=2)
   droite(I, point(13/3, 3, visible=faux), couleur="orange", epaisseur=2)
   droite(I, point(-5/3, 5/3, visible=faux), couleur="orange", epaisseur=2)
   texte(4.1, 0.55, "I")
   texte(-1.4, 4.2, "d")
   ```
