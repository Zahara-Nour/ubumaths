Chaque milieu donne une égalité de vecteurs. On compare ensuite ces vecteurs aux deux diagonales $\overrightarrow{AC}$ et $\overrightarrow{BD}$.

1.
   a. $I$ est le milieu de $[AB]$ et $J$ celui de $[BC]$, donc :

      $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ} \\ &= \dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC} \\ &= \dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

      De même, dans le triangle $ACD$, $\overrightarrow{LK}=\overrightarrow{LD}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{AC}$. Donc $\overrightarrow{IJ}=\overrightarrow{LK}$ : **$IJKL$ est un parallélogramme**.
   b. Dans le triangle $ABD$, on obtient de même **$\overrightarrow{IL}=\overrightarrow{IA}+\overrightarrow{AL}=\dfrac{1}{2}\overrightarrow{BD}$**.

      Si $\overrightarrow{IJ}$ et $\overrightarrow{IL}$ étaient colinéaires, $\overrightarrow{AC}$ et $\overrightarrow{BD}$ le seraient aussi. Les droites $(AC)$ et $(BD)$ seraient parallèles, donc $A$, $B$, $C$ et $D$ seraient coplanaires : c'est faux. **$\overrightarrow{IJ}$ et $\overrightarrow{IL}$ ne sont pas colinéaires** : le parallélogramme n'est pas aplati.
   c. **Oui** : les quatre sommets d'un parallélogramme sont dans un même plan, alors que $A$, $B$, $C$ et $D$ n'y sont pas.

      ```figure
      fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
      taille: moyenne
      description: La même figure, où le parallélogramme IJKL est tracé en orange : [IJ] et [LK] sont parallèles à [AC], [JK] et [IL] sont parallèles à [BD].
      ---
      polygone(point(2.2, 1.95, visible=faux), point(0.85, -0.55, visible=faux), point(3.85, -0.7, visible=faux), point(5.2, 1.8, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.18)
      segment(point(4.4, 3.9, visible=faux), point(0, 0, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(0, 0, visible=faux), point(1.7, -1.1, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(1.7, -1.1, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(4.4, 3.9, visible=faux), point(6, -0.3, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(4.4, 3.9, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(6, -0.3, visible=faux), couleur="gris", trait="tirets")
      segment(point(2.2, 1.95, visible=faux), point(0.85, -0.55, visible=faux), couleur="orange", epaisseur=3)
      segment(point(0.85, -0.55, visible=faux), point(3.85, -0.7, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(3.85, -0.7, visible=faux), point(5.2, 1.8, visible=faux), couleur="orange", epaisseur=3)
      segment(point(5.2, 1.8, visible=faux), point(2.2, 1.95, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      A = point(4.4, 3.9, couleur="noir", etiquette="haut-droite")
      B = point(0, 0, couleur="noir", etiquette="haut-gauche")
      C = point(1.7, -1.1, couleur="noir", etiquette="bas-gauche")
      D = point(6, -0.3, couleur="noir", etiquette="bas-droite")
      I = point(2.2, 1.95, couleur="noir", etiquette="haut-gauche")
      J = point(0.85, -0.55, couleur="noir", etiquette="bas-gauche")
      K = point(3.85, -0.7, couleur="noir", etiquette="bas-droite")
      L = point(5.2, 1.8, couleur="noir", etiquette="haut-droite")
      ```

2.
   a. Le plan $(IJK)$ contient aussi $L$. Les vecteurs $\overrightarrow{IJ}$ et $\overrightarrow{IL}$ sont donc dans sa direction, et leurs doubles $\overrightarrow{AC}$ et $\overrightarrow{BD}$ aussi. Ces derniers ne sont pas colinéaires : **ils forment une base de la direction du plan $(IJK)$**.

      Le vecteur $\overrightarrow{AC}$ dirige la droite $(AC)$ et il est dans la direction du plan : la droite est parallèle au plan. De même pour $(BD)$. **Le plan $(IJK)$ est parallèle à $(AC)$ et à $(BD)$.**
   b. Supposons que $A$ soit dans le plan $(IJK)$. La droite $(AI)$ est alors dans ce plan, et $B$ aussi, car $B$ est sur $(AI)$. De même, $C$ est sur $(BJ)$, donc dans le plan, puis $D$ est sur $(CK)$, donc dans le plan. Les quatre points seraient coplanaires : c'est faux.

      Si l'on suppose que $B$, $C$ ou $D$ est dans le plan, on fait le tour de la même façon, de sommet en sommet, et on arrive à la même contradiction. **Aucun des quatre points n'est dans le plan $(IJK)$.**
   c. **Non** : $A$ est sur $(AC)$ et $B$ sur $(BD)$, mais ni l'un ni l'autre n'est dans le plan. Le plan $(IJK)$ est donc strictement parallèle aux deux droites.

3.
   a. Dans le triangle $ABC$, $I$ et $M$ sont les milieux de $[AB]$ et $[AC]$, donc **$\overrightarrow{IM}=\dfrac{1}{2}\overrightarrow{BC}$**. Dans le triangle $BCD$, $N$ et $K$ sont les milieux de $[BD]$ et $[CD]$ : $\overrightarrow{NK}=\overrightarrow{ND}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{BD}+\dfrac{1}{2}\overrightarrow{DC}$, donc **$\overrightarrow{NK}=\dfrac{1}{2}\overrightarrow{BC}$**.
   b. On a $\overrightarrow{IM}=\overrightarrow{NK}$, donc $IMKN$ est un parallélogramme. Ses diagonales $[IK]$ et $[MN]$ ont le même milieu.

      De plus, $[IK]$ et $[JL]$ sont les diagonales du parallélogramme $IJKL$ : elles ont aussi le même milieu.

      **Les trois segments ont donc le même milieu $O$, celui de $[IK]$.** Ce sont les segments qui joignent les milieux de deux arêtes opposées du tétraèdre $ABCD$.

      ```figure
      fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
      taille: moyenne
      description: Le tétraèdre ABCD, en gris, avec les milieux de ses six arêtes. Les segments [IK], [JL] et [MN], en tirets orange, se coupent au même point O, à l'intérieur du solide.
      ---
      segment(point(4.4, 3.9, visible=faux), point(0, 0, visible=faux), couleur="gris")
      segment(point(4.4, 3.9, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
      segment(point(4.4, 3.9, visible=faux), point(6, -0.3, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(1.7, -1.1, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(6, -0.3, visible=faux), couleur="gris", trait="tirets")
      segment(point(1.7, -1.1, visible=faux), point(6, -0.3, visible=faux), couleur="gris")
      segment(point(2.2, 1.95, visible=faux), point(3.85, -0.7, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
      segment(point(0.85, -0.55, visible=faux), point(5.2, 1.8, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
      segment(point(3.05, 1.4, visible=faux), point(3, -0.15, visible=faux), couleur="orange", epaisseur=2, trait="tirets")
      A = point(4.4, 3.9, couleur="noir", etiquette="haut-droite")
      B = point(0, 0, couleur="noir", etiquette="haut-gauche")
      C = point(1.7, -1.1, couleur="noir", etiquette="bas-gauche")
      D = point(6, -0.3, couleur="noir", etiquette="bas-droite")
      I = point(2.2, 1.95, couleur="noir", etiquette="haut-gauche")
      J = point(0.85, -0.55, couleur="noir", etiquette="bas-gauche")
      K = point(3.85, -0.7, couleur="noir", etiquette="bas-droite")
      L = point(5.2, 1.8, couleur="noir", etiquette="haut-droite")
      M = point(3.05, 1.4, couleur="noir", etiquette="haut-gauche")
      N = point(3, -0.15, couleur="noir", etiquette="bas")
      O = point(3.025, 0.625, couleur="noir", etiquette="droite")
      ```

4.
   a. Un parallélogramme est un losange si et seulement si deux côtés consécutifs ont la même longueur, ici $IJ=IL$. Or $IJ=\dfrac{1}{2}AC$ et $IL=\dfrac{1}{2}BD$. **$IJKL$ est un losange si et seulement si $AC=BD$.**
   b. Un parallélogramme est un rectangle si et seulement si ses diagonales ont la même longueur : **la condition est $IK=JL$**.

5.
   a. Le triangle $ACD$ est équilatéral, de côté $a$, et $K$ est le milieu de $[CD]$. La médiane $[AK]$ est aussi une hauteur. D'après le théorème de Pythagore :

      $$AK^2=a^2-\left(\dfrac{a}{2}\right)^2=\dfrac{3a^2}{4}$$

      De même dans le triangle équilatéral $BCD$. **Donc $AK=BK=\dfrac{a\sqrt{3}}{2}$.**
   b. Le triangle $ABK$ est isocèle en $K$, et $I$ est le milieu de $[AB]$ : $(KI)$ est aussi une hauteur. Le triangle $AIK$ est rectangle en $I$ :

      $$IK^2=AK^2-AI^2=\dfrac{3a^2}{4}-\dfrac{a^2}{4}$$

      Donc **$IK^2=\dfrac{a^2}{2}$**.
   c. On a $AC=BD=a$, donc $IJKL$ est un losange. On a aussi $IK^2=JL^2$, donc $IK=JL$ et $IJKL$ est un rectangle. **C'est un carré**, de côté $IJ=\dfrac{1}{2}AC=\dfrac{a}{2}$.

      **Son aire est $\dfrac{a^2}{4}$.** Pour $a=6$ cm, elle vaut $9$ cm². On peut donc couper un tétraèdre régulier, dont toutes les faces sont des triangles, et obtenir une tranche carrée.
