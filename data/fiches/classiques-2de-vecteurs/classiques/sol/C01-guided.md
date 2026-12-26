L'idée est d'exprimer les côtés de $IJKL$ avec les diagonales de $ABCD$.

1.
   a. On calcule des moyennes : $I\left(\dfrac{0+8}{2}\,;\dfrac{0+2}{2}\right)$, et de même pour les autres. **On trouve $I(4\,;1)$, $J(7\,;5)$, $K(4\,;7)$ et $L(1\,;3)$.**
   b. On a $\overrightarrow{IJ}(7-4\,;5-1)$ et $\overrightarrow{LK}(4-1\,;7-3)$, donc **$\overrightarrow{IJ}(3\,;4)$ et $\overrightarrow{LK}(3\,;4)$**. Ces deux vecteurs sont égaux : **$IJKL$ est un parallélogramme**.

2.
   a. $I$ est le milieu de $[AB]$, donc $\overrightarrow{IB}=\dfrac{1}{2}\overrightarrow{AB}$. $J$ est le milieu de $[BC]$, donc $\overrightarrow{BJ}=\dfrac{1}{2}\overrightarrow{BC}$. Avec la relation de Chasles :

      $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ} \\ &= \dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC} \\ &= \dfrac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{BC}\right) \\ &= \dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

   b. $L$ est le milieu de $[DA]$ et $K$ celui de $[CD]$ :

      $$\begin{align*} \overrightarrow{LK} &= \overrightarrow{LD}+\overrightarrow{DK} \\ &= \dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC} \\ &= \dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

      Donc $\overrightarrow{IJ}=\overrightarrow{LK}$ : **$IJKL$ est toujours un parallélogramme. C'est le théorème de Varignon.**

   c. **Oui, le résultat est encore vrai.** Le calcul utilise seulement les quatre milieux et la relation de Chasles, jamais la forme de $ABCD$. Il reste valable même si deux côtés se croisent.

      ```figure
      fenetre: -1 ; 11 ; -1 ; 9
      taille: moyenne
      description: Un quadrilatère ABCD avec un creux en D, en bleu. Les milieux de ses côtés forment le parallélogramme IJKL, en orange. La diagonale AC, en tirets, est parallèle à IJ et à LK.
      ---
      polygone(point(5, 1, visible=faux), point(7, 5, visible=faux), point(4, 5, visible=faux), point(2, 1, visible=faux), couleur="orange", epaisseur=2, remplissage="orange", opacite_fond=0.2)
      polygone(point(0, 0, visible=faux), point(10, 2, visible=faux), point(4, 8, visible=faux), point(4, 2, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
      segment(point(0, 0, visible=faux), point(4, 8, visible=faux), couleur="gris", trait="tirets")
      A = point(0, 0, couleur="noir", etiquette="bas-gauche")
      B = point(10, 2, couleur="noir", etiquette="droite")
      C = point(4, 8, couleur="noir", etiquette="haut")
      D = point(4, 2, couleur="noir", etiquette="bas-droite")
      I = point(5, 1, couleur="orange", etiquette="bas")
      J = point(7, 5, couleur="orange", etiquette="haut-droite")
      K = point(4, 5, couleur="orange", etiquette="gauche")
      L = point(2, 1, couleur="orange", etiquette="haut-gauche")
      ```

      Remarque : si les droites $(AC)$ et $(BD)$ sont parallèles, le parallélogramme est aplati. Cela n'arrive jamais quand $ABCD$ est convexe, car ses diagonales se coupent.

3.
   a. D'après la question 2), $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{AC}$, donc $IJ=\dfrac{1}{2}AC$ pour les longueurs. De même :

      $$\begin{align*} \overrightarrow{JK} &= \overrightarrow{JC}+\overrightarrow{CK} \\ &= \dfrac{1}{2}\overrightarrow{BC}+\dfrac{1}{2}\overrightarrow{CD} \\ &= \dfrac{1}{2}\overrightarrow{BD} \end{align*}$$

      Donc $JK=\dfrac{1}{2}BD$. Les côtés opposés d'un parallélogramme ont la même longueur. **Le périmètre est donc $2IJ+2JK=AC+BD$.**

      Dans l'exemple, $\overrightarrow{AC}(6\,;8)$ et $\overrightarrow{BD}(-6\,;4)$. Donc $AC=\sqrt{36+64}=10$ et $BD=\sqrt{36+16}=\sqrt{52}=2\sqrt{13}$. **Le périmètre est $10+2\sqrt{13}\approx17.2$.**

   b. Les diagonales de $ABCD$ se coupent, donc $IJKL$ n'est pas aplati.

      - Un parallélogramme est un losange quand deux côtés consécutifs ont la même longueur, ici $IJ=JK$. **$IJKL$ est un losange si et seulement si $AC=BD$.**
      - Un parallélogramme est un rectangle quand deux côtés consécutifs sont perpendiculaires. Or $(IJ)$ est parallèle à $(AC)$, et $(JK)$ est parallèle à $(BD)$. **$IJKL$ est un rectangle si et seulement si $(AC)$ et $(BD)$ sont perpendiculaires.**
      - **$IJKL$ est un carré si et seulement si les diagonales de $ABCD$ ont la même longueur et sont perpendiculaires.**

   c. Les diagonales d'un losange sont perpendiculaires : **si $ABCD$ est un losange, $IJKL$ est un rectangle**. Les diagonales d'un rectangle ont la même longueur : **si $ABCD$ est un rectangle, $IJKL$ est un losange**.

4.
   a. On a $BI=\dfrac{1}{2}BA$, $BJ=\dfrac{1}{2}BC$ et $IJ=\dfrac{1}{2}AC$. Le triangle $BIJ$ est donc une réduction de $BAC$, de rapport $\dfrac{1}{2}$. Son aire est multipliée par $\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$. **L'aire de $BIJ$ est le quart de celle de $BAC$.**

   b. De même, l'aire de $DKL$ est le quart de celle de $DCA$. Or la diagonale $[AC]$ partage $ABCD$ en deux triangles, $BAC$ et $DCA$, d'aire totale ~S~. **Les triangles $BIJ$ et $DKL$ ont donc ensemble pour aire $\dfrac{1}{4}S$.**

      Avec l'autre diagonale $[BD]$, **les triangles $AIL$ et $CJK$ ont aussi ensemble pour aire $\dfrac{1}{4}S$**.

      ```figure
      fenetre: -1 ; 9 ; -1 ; 9
      taille: moyenne
      description: Le quadrilatère ABCD et ses deux diagonales, en tirets. Les triangles BIJ et DKL sont bleus, les triangles AIL et CJK sont orange. Il reste au milieu le parallélogramme IJKL.
      ---
      polygone(point(8, 2, visible=faux), point(4, 1, visible=faux), point(7, 5, visible=faux), couleur="bleu", epaisseur=1, remplissage="bleu", opacite_fond=0.3)
      polygone(point(2, 6, visible=faux), point(4, 7, visible=faux), point(1, 3, visible=faux), couleur="bleu", epaisseur=1, remplissage="bleu", opacite_fond=0.3)
      polygone(point(0, 0, visible=faux), point(4, 1, visible=faux), point(1, 3, visible=faux), couleur="orange", epaisseur=1, remplissage="orange", opacite_fond=0.3)
      polygone(point(6, 8, visible=faux), point(7, 5, visible=faux), point(4, 7, visible=faux), couleur="orange", epaisseur=1, remplissage="orange", opacite_fond=0.3)
      polygone(point(0, 0, visible=faux), point(8, 2, visible=faux), point(6, 8, visible=faux), point(2, 6, visible=faux), couleur="noir", epaisseur=2, opacite_fond=0)
      segment(point(0, 0, visible=faux), point(6, 8, visible=faux), couleur="gris", trait="tirets")
      segment(point(8, 2, visible=faux), point(2, 6, visible=faux), couleur="gris", trait="tirets")
      A = point(0, 0, couleur="noir", etiquette="bas-gauche")
      B = point(8, 2, couleur="noir", etiquette="droite")
      C = point(6, 8, couleur="noir", etiquette="haut")
      D = point(2, 6, couleur="noir", etiquette="haut-gauche")
      I = point(4, 1, couleur="noir", etiquette="bas")
      J = point(7, 5, couleur="noir", etiquette="droite")
      K = point(4, 7, couleur="noir", etiquette="haut")
      L = point(1, 3, couleur="noir", etiquette="gauche")
      ```

   c. On obtient $IJKL$ en enlevant ces quatre triangles à $ABCD$ : il reste $S-\dfrac{1}{4}S-\dfrac{1}{4}S$. **L'aire de $IJKL$ est $\dfrac{1}{2}S$.**

      Dans l'exemple, on place $ABCD$ dans le carré de sommets $A(0\,;0)$, $E(8\,;0)$, $F(8\,;8)$ et $G(0\,;8)$, d'aire ~64~. On enlève quatre triangles :

      - $AEB$, d'aire $\dfrac{8\times2}{2}=8$ ;
      - $BFC$, d'aire $\dfrac{6\times2}{2}=6$ ;
      - $CGD$, de base $CG=6$ et de hauteur ~2~, d'aire ~6~ ;
      - $AGD$, de base $AG=8$ et de hauteur ~2~, d'aire ~8~.

      Donc ~S=64-28=36~. **L'aire de $ABCD$ est ~36~ et celle de $IJKL$ est ~18~.**

5.
   a. $I$ est le milieu de $[AB]$, donc $\overrightarrow{IB}=\overrightarrow{AI}$. Comme $\overrightarrow{AI}(3\,;1)$, on obtient $B(4+3\,;1+1)$, soit $B(7\,;2)$. De même, $\overrightarrow{BJ}(0\,;3)$ donne $C(7\,;8)$, puis $\overrightarrow{CK}(-3\,;-1)$ donne $D(1\,;6)$. **On a $B(7\,;2)$, $C(7\,;8)$ et $D(1\,;6)$.**

      Le milieu de $[DA]$ a pour coordonnées $\left(\dfrac{1+1}{2}\,;\dfrac{6+0}{2}\right)$, soit $(1\,;3)$. **C'est bien $L$.**

   b. $I$, $J$, $K$ et $L'$ sont les milieux de $[AB]$, $[BC]$, $[CD]$ et $[DA]$. D'après la question 2), $\overrightarrow{L'K}=\overrightarrow{IJ}$. Or $IJKL$ est un parallélogramme, donc $\overrightarrow{LK}=\overrightarrow{IJ}$. On en déduit $\overrightarrow{L'K}=\overrightarrow{LK}$. **Donc $L'=L$ : le point $L$ est le milieu de $[DA]$.**

   c. À chaque point $A$ du plan correspond un quadrilatère $ABCD$, parfois croisé ou aplati, et un seul. **Il y en a une infinité.**
