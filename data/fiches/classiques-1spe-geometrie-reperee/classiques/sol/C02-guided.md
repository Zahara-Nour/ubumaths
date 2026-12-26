La longueur de l'échelle donne une relation entre ~a~ et ~b~. On la traduit en une relation entre les coordonnées du chat, puis on vérifie que tous les points trouvés sont bien atteints.

1.
   a. Le repère est orthonormé, donc ~AB^2=(0-a)^2+(b-0)^2=a^2+b^2~. L'échelle mesure ~5~ m, donc **~a^2+b^2=25~**.
   b. Pour ~a=3~, ~b^2=25-9=16~ et ~b>=0~, donc ~b=4~. Pour ~a=4~, ~b^2=25-16=9~, donc ~b=3~. Le sommet passe de ~4~ m à ~3~ m de hauteur : **il descend de ~1~ m**.
   c. Pour ~a=5~, ~b^2=0~, donc ~b=0~. Le sommet passe de ~3~ m à ~0~ m : **il descend de ~3~ m**. Pour un même déplacement du pied, le sommet descend bien plus à la fin.

2.
   a. Le milieu de $[AB]$ est $M\left(\dfrac{a}{2}\,;\dfrac{b}{2}\right)$.
   b. On calcule :

      $$\begin{align*} OM^2 &= \dfrac{a^2}{4}+\dfrac{b^2}{4} \\ &= \dfrac{a^2+b^2}{4}=\dfrac{25}{4} \end{align*}$$

      Donc $OM=\dfrac{5}{2}$ : ~M~ se déplace sur **le cercle de centre ~O~ et de rayon $\dfrac{5}{2}$**.

   c. Le triangle ~OAB~ est rectangle en ~O~. Le milieu de l'hypoténuse d'un triangle rectangle est à la même distance des trois sommets, donc $OM=\dfrac{AB}{2}=\dfrac{5}{2}$.
   d. Comme ~x>=0~ et ~y>=0~, le point $A(2x\,;0)$ est bien sur le sol et le point $B(0\,;2y)$ sur le mur. De plus ~M~ est sur le cercle, donc $x^2+y^2=\dfrac{25}{4}$ et :

      $$AB^2=4x^2+4y^2=4\times\dfrac{25}{4}=25$$

      Donc ~AB=5~ : c'est une position de l'échelle. Le milieu de $[AB]$ a pour coordonnées $\left(\dfrac{2x}{2}\,;\dfrac{2y}{2}\right)$, c'est-à-dire $(x\,;y)$ : **c'est le point ~M~**.

   e. D'après les questions b) et d), le chat passe par tous les points du cercle tels que ~x>=0~ et ~y>=0~, et seulement par ceux-là. **Il parcourt un quart de cercle**, du point $\left(0\,;\dfrac{5}{2}\right)$ (échelle verticale) au point $\left(\dfrac{5}{2}\,;0\right)$ (échelle posée sur le sol).

3.
   a. Le point ~P~ est sur le segment $[AB]$, avec ~AP=1~ et ~AB=5~. Les vecteurs $\overrightarrow{AP}$ et $\overrightarrow{AB}$ ont la même direction et le même sens, donc $\overrightarrow{AP}=\dfrac{1}{5}\overrightarrow{AB}$. Or $\overrightarrow{AB}\begin{pmatrix}-a\\b\end{pmatrix}$, donc ~P~ a pour coordonnées :

      $$\left(a-\dfrac{a}{5}\,;0+\dfrac{b}{5}\right)$$

      On obtient bien **$P\left(\dfrac{4a}{5}\,;\dfrac{b}{5}\right)$**.

   b. Avec $x=\dfrac{4a}{5}$ et $y=\dfrac{b}{5}$ :

      $$\begin{align*} \dfrac{x^2}{16}+y^2 &= \dfrac{16a^2}{25\times16}+\dfrac{b^2}{25} \\ &= \dfrac{a^2+b^2}{25}=1 \end{align*}$$

   c. On veut $x=\dfrac{4a}{5}$ et $y=\dfrac{b}{5}$, c'est-à-dire $a=\dfrac{5x}{4}$ et ~b=5y~. Ces deux nombres sont positifs ou nuls, et :

      $$\begin{align*} a^2+b^2 &= \dfrac{25x^2}{16}+25y^2 \\ &= 25\left(\dfrac{x^2}{16}+y^2\right)=25 \end{align*}$$

      C'est donc une position de l'échelle : **celle où le pied est $A\left(\dfrac{5x}{4}\,;0\right)$ et le sommet $B(0\,;5y)$**. Ainsi, ~P~ parcourt tous les points tels que ~x>=0~, ~y>=0~ et $\dfrac{x^2}{16}+y^2=1$, et seulement ceux-là.

   d. Échelle verticale : ~a=0~ et ~b=5~, donc $P(0\,;1)$. Échelle posée sur le sol : ~a=5~ et ~b=0~, donc $P(4\,;0)$. Ces deux points sont à ~1~ m et à ~4~ m de ~O~ : **~P~ ne se déplace pas sur un cercle de centre ~O~**.

4.
   a. On calcule :

      $$OS^2=\left(\dfrac{x}{4}\right)^2+y^2=\dfrac{x^2}{16}+y^2=1$$

      Donc ~OS=1~ : **~S~ est sur le cercle de centre ~O~ et de rayon ~1~**.

   b. Les points ~S~ et ~P~ ont la même ordonnée, et l'abscisse de ~P~ est ~4~ fois celle de ~S~. **On obtient le chemin de ~P~ en étirant ~4~ fois, dans le sens horizontal, le quart de cercle de centre ~O~ et de rayon ~1~** situé dans la zone ~x>=0~, ~y>=0~. Cette courbe est un quart d'**ellipse**.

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
