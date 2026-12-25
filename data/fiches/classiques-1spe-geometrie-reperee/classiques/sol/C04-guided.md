Le projeté orthogonal s'obtient en suivant un vecteur normal à la droite. La formule trouvée ramène ensuite les questions de tangence et d'égale distance à des équations.

1.
   a. Une droite d'équation ~ax+by+c=0~ a pour vecteur normal $\begin{pmatrix}a\\b\end{pmatrix}$. Ici, **$\vec{n}\begin{pmatrix}3\\4\end{pmatrix}$** convient. La droite ~(AH)~ est perpendiculaire à ~d~, donc le vecteur $\overrightarrow{HA}$ est colinéaire à $\vec{n}$ : il existe un nombre réel ~k~ tel que $\overrightarrow{HA}=k\vec{n}$. Donc $5-x_H=3k$ et $5-y_H=4k$, c'est-à-dire $H(5-3k\,;5-4k)$.
   b. Les coordonnées de ~H~ vérifient l'équation de ~d~ :

      $$\begin{align*} 3(5-3k)+4(5-4k)-10 &= 0 \\ 25-25k &= 0 \\ k &= 1 \end{align*}$$

      Donc **~k=1~ et $H(2\,;1)$**.

   c. $AH=\sqrt{(2-5)^2+(1-5)^2}=\sqrt{25}$, donc **~AH=5~**.

2.
   a. Si ~M~ est différent de ~H~, la droite ~(AH)~ est perpendiculaire à ~d~, donc le triangle ~AHM~ est rectangle en ~H~. D'après le théorème de Pythagore, ~AM^2=AH^2+HM^2~. Si ~M~ est le point ~H~, alors ~HM=0~ et l'égalité est encore vraie.
   b. Un carré est positif ou nul, donc $AM^2\geqslant AH^2$, avec égalité seulement si ~HM=0~. Les longueurs sont positives, donc $AM\geqslant AH$, avec égalité seulement si ~M~ est le point ~H~ : **~H~ est le point de ~d~ le plus proche de ~A~**.

3.
   a. Le point ~H~ appartient à ~d~, donc :

      $$\begin{align*} a(x_0-ka)+b(y_0-kb)+c &= 0 \\ ax_0+by_0+c &= k(a^2+b^2) \end{align*}$$

      Comme ~a~ et ~b~ ne sont pas tous les deux nuls, ~a^2+b^2>0~. On peut diviser : **$k=\dfrac{ax_0+by_0+c}{a^2+b^2}$**.

   b. Le vecteur $\overrightarrow{HA}$ a pour coordonnées ~ka~ et ~kb~, donc ~AH^2=k^2 a^2+k^2 b^2=k^2 (a^2+b^2)~. On remplace ~k~ :

      $$\begin{align*} AH^2 &= \dfrac{(ax_0+by_0+c)^2}{(a^2+b^2)^2}\times(a^2+b^2) \\ &= \dfrac{(ax_0+by_0+c)^2}{a^2+b^2} \end{align*}$$

      On prend la racine carrée. Celle du numérateur est $|ax_0+by_0+c|$, donc :

      $$AH=\dfrac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}$$

   c. Avec $A(5\,;5)$ et ~3x+4y-10=0~ :

      $$AH=\dfrac{|15+20-10|}{\sqrt{3^2+4^2}}=\dfrac{25}{5}=5$$

      **On retrouve ~AH=5~.**

4.
   a. D'après la question 2) a), appliquée au point $\Omega$, on a $\Omega M^2=h^2+HM^2$ (si $\Omega$ est sur ~d~, c'est le point ~H~, et l'égalité est immédiate car ~h=0~). Le point ~M~ est sur $\mathcal{C}$ si et seulement si $\Omega M^2=R^2$, c'est-à-dire ~h^2+HM^2=R^2~, soit **~HM^2=R^2-h^2~**.
   b. Les nombres ~h~ et ~R~ sont positifs ou nuls : ~R^2-h^2~ a le même signe que ~R-h~.

      Si ~h>R~, alors ~R^2-h^2<0~. Un carré n'est jamais strictement négatif : **aucun point commun**.

      Si ~h=R~, alors ~HM^2=0~ : ~M~ est le point ~H~. Il y a **un seul point commun**.

      Si ~h<R~, alors $HM=\sqrt{R^2-h^2}$, qui est strictement positif. Il y a deux points de ~d~ à cette distance de ~H~, un de chaque côté : **deux points communs**.

      La droite est tangente au cercle quand elle le touche en un seul point : **~d~ est tangente à $\mathcal{C}$ si et seulement si ~h=R~**.

5.
   a. La droite d'équation ~x=0~ passe par le centre ~O~ : sa distance à ~O~ est ~0~, et non ~3~. **Elle n'est pas tangente au cercle.**
   b. L'équation ~y=mx+5~ s'écrit ~mx-y+5=0~. La distance de $O(0\,;0)$ à cette droite est :

      $$\dfrac{|m\times0-0+5|}{\sqrt{m^2+(-1)^2}}=\dfrac{5}{\sqrt{m^2+1}}$$

   c. Une droite passant par ~P~ est la droite d'équation ~x=0~, qui ne convient pas, ou une droite d'équation ~y=mx+5~. Celle-ci est tangente au cercle si et seulement si $\dfrac{5}{\sqrt{m^2+1}}=3$. Les deux membres sont positifs, donc on obtient des équations équivalentes en élevant au carré :

      $$\begin{align*} \dfrac{25}{m^2+1} &= 9 \\ m^2+1 &= \dfrac{25}{9} \\ m^2 &= \dfrac{16}{9} \end{align*}$$

      Donc $m=\dfrac{4}{3}$ ou $m=-\dfrac{4}{3}$. Il y a deux tangentes, d'équations **$y=\dfrac{4}{3}x+5$ et $y=-\dfrac{4}{3}x+5$**.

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

6.
   a. La distance de ~M~ à ~d~ est $\dfrac{|3x+4y-10|}{5}$. L'axe des abscisses a pour équation ~y=0~ : la distance de ~M~ à cet axe est $|y|$. Le point ~M~ convient si et seulement si ces distances sont égales, c'est-à-dire, en multipliant par ~5~, **$|3x+4y-10|=5|y|$**.
   b. On a $5|y|=|5y|$. L'égalité équivaut donc à ~3x+4y-10=5y~ ou ~3x+4y-10=-5y~. L'ensemble cherché est formé des deux droites d'équations **~3x-y-10=0~ et ~3x+9y-10=0~**.
   c. Ces droites ont pour vecteurs normaux $\begin{pmatrix}3\\-1\end{pmatrix}$ et $\begin{pmatrix}3\\9\end{pmatrix}$. Leur produit scalaire est $3\times3+(-1)\times9=0$ : **les deux droites sont perpendiculaires**.

      Au point d'intersection, ~3x-10=y~ et ~3x-10=-9y~, donc ~y=-9y~. On obtient ~y=0~, puis $x=\dfrac{10}{3}$ : **$I\left(\dfrac{10}{3}\,;0\right)$**. Ce point est sur l'axe des abscisses, et $3\times\dfrac{10}{3}+4\times0-10=0$ : il est aussi sur ~d~.

      Ces deux droites, en orange sur la figure, sont les **bissectrices** des angles formés par ~d~ et l'axe des abscisses.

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
