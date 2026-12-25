La longueur de l'échelle donne ~a^2+b^2=25~. On traduit cette relation avec les coordonnées du chat, puis on vérifie que tous les points trouvés sont bien atteints.

1. Le repère est orthonormé et ~AB=5~, donc ~a^2+b^2=25~. Le milieu de $[AB]$ est $M\left(\dfrac{a}{2}\,;\dfrac{b}{2}\right)$, donc :

   $$OM^2=\dfrac{a^2}{4}+\dfrac{b^2}{4}=\dfrac{25}{4}$$

   Ainsi **$OM=\dfrac{5}{2}$** : ~M~ est sur le cercle de centre ~O~ et de rayon $\dfrac{5}{2}$, avec une abscisse et une ordonnée positives ou nulles.

   Réciproquement, soit $M(x\,;y)$ un point de ce cercle avec ~x>=0~ et ~y>=0~. On pose $A(2x\,;0)$ et $B(0\,;2y)$. Alors :

   $$AB^2=4(x^2+y^2)=4\times\dfrac{25}{4}=25$$

   Donc ~AB=5~ : c'est une position de l'échelle, et son milieu est $(x\,;y)$, c'est-à-dire ~M~. **Le chat parcourt exactement le quart de cercle de centre ~O~ et de rayon $\dfrac{5}{2}$ situé dans la zone ~x>=0~, ~y>=0~.**

2. Le point ~P~ est sur $[AB]$ avec ~AP=1~ et ~AB=5~, donc $\overrightarrow{AP}=\dfrac{1}{5}\overrightarrow{AB}$. Comme $\overrightarrow{AB}\begin{pmatrix}-a\\b\end{pmatrix}$, on obtient $P\left(a-\dfrac{a}{5}\,;\dfrac{b}{5}\right)$, soit **$P\left(\dfrac{4a}{5}\,;\dfrac{b}{5}\right)$**.

   Avec $x=\dfrac{4a}{5}$ et $y=\dfrac{b}{5}$, on a ~x>=0~, ~y>=0~ et :

   $$\begin{align*} \dfrac{x^2}{16}+y^2 &= \dfrac{16a^2}{25\times16}+\dfrac{b^2}{25} \\ &= \dfrac{a^2+b^2}{25}=1 \end{align*}$$

   Réciproquement, soit ~x>=0~ et ~y>=0~ tels que $\dfrac{x^2}{16}+y^2=1$. On pose $a=\dfrac{5x}{4}$ et ~b=5y~. Ces nombres sont positifs ou nuls, et :

   $$\begin{align*} a^2+b^2 &= \dfrac{25x^2}{16}+25y^2 \\ &= 25\left(\dfrac{x^2}{16}+y^2\right)=25 \end{align*}$$

   C'est une position de l'échelle, et ~P~ a alors pour coordonnées $(x\,;y)$. **~P~ parcourt donc exactement l'ensemble de l'énoncé.**

   Cet ensemble contient $(0\,;1)$ (échelle verticale) et $(4\,;0)$ (échelle posée sur le sol), qui sont à ~1~ m et à ~4~ m de ~O~ : **ce n'est pas une partie d'un cercle de centre ~O~**.

3. On note ~S~ le point $\left(\dfrac{x}{4}\,;y\right)$. On a :

   $$OS^2=\left(\dfrac{x}{4}\right)^2+y^2=\dfrac{x^2}{16}+y^2=1$$

   **~S~ est sur le cercle de centre ~O~ et de rayon ~1~.** Les points ~S~ et ~P~ ont la même ordonnée, et l'abscisse de ~P~ est ~4~ fois celle de ~S~. On trace donc le quart de ce cercle situé dans la zone ~x>=0~, ~y>=0~, puis on l'étire ~4~ fois dans le sens horizontal. Cette courbe est un quart d'**ellipse**.

   Sur la figure, le chemin de ~M~ est en bleu et celui de ~P~ en orange.

   ```figure
   fenetre: -0.8 ; 5.6 ; -0.7 ; 5.4
   taille: grande
   description: L'échelle avec son pied à 3 m du mur, le quart de cercle parcouru par M et le quart d'ellipse parcouru par P.
   ---
   O = point(0, 0, etiquette="bas-gauche")
   segment(O, point(0, 5.3, visible=faux), couleur="noir")
   segment(O, point(5.5, 0, visible=faux), couleur="noir")
   A = point(3, 0, etiquette="bas")
   B = point(0, 4, etiquette="gauche")
   segment(A, B, couleur="gris", epaisseur=2)
   arc(O, rayon=2.5, debut=0, fin=90, couleur="bleu", epaisseur=2)
   pour i de 0 a 30:
       E[i] = point(4*sin(3*i), cos(3*i), visible=faux)
   pour i de 0 a 29:
       segment(E[i], E[i+1], couleur="orange", epaisseur=2)
   M = point(1.5, 2, etiquette="haut-droite", couleur="bleu")
   P = point(2.4, 0.8, etiquette="haut-droite", couleur="orange")
   texte(-0.35, 2.5, "2.5")
   texte(2.4, -0.35, "2.5")
   texte(-0.3, 1, "1")
   texte(4, -0.35, "4")
   ```
