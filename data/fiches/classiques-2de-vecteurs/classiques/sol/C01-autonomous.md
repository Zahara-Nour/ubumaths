L'idée est d'exprimer les côtés de $IJKL$ avec les diagonales de $ABCD$.

1. On utilise les milieux et la relation de Chasles :

   $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ} \\ &= \dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC}=\dfrac{1}{2}\overrightarrow{AC} \\ \overrightarrow{LK} &= \overrightarrow{LD}+\overrightarrow{DK} \\ &= \dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

   Donc $\overrightarrow{IJ}=\overrightarrow{LK}$. **$IJKL$ est un parallélogramme : c'est le théorème de Varignon.**

   Le calcul n'utilise jamais la forme de $ABCD$. **Le résultat est encore vrai avec un creux**, et même si deux côtés se croisent.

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

2. On calcule un deuxième côté :

   $$\begin{align*} \overrightarrow{JK} &= \overrightarrow{JC}+\overrightarrow{CK} \\ &= \dfrac{1}{2}\overrightarrow{BC}+\dfrac{1}{2}\overrightarrow{CD} \\ &= \dfrac{1}{2}\overrightarrow{BD} \end{align*}$$

   Pour les longueurs, on a donc $IJ=\dfrac{1}{2}AC$ et $JK=\dfrac{1}{2}BD$. De plus, $(IJ)$ est parallèle à $(AC)$, et $(JK)$ est parallèle à $(BD)$. Comme les diagonales se coupent, $IJKL$ n'est pas aplati.

   - Un parallélogramme est un losange quand deux côtés consécutifs ont la même longueur. **$IJKL$ est un losange si et seulement si $AC=BD$.**
   - Un parallélogramme est un rectangle quand deux côtés consécutifs sont perpendiculaires. **$IJKL$ est un rectangle si et seulement si $(AC)$ et $(BD)$ sont perpendiculaires.**
   - **$IJKL$ est un carré si et seulement si les diagonales de $ABCD$ ont la même longueur et sont perpendiculaires.**

3. On a $BI=\dfrac{1}{2}BA$, $BJ=\dfrac{1}{2}BC$ et $IJ=\dfrac{1}{2}AC$. Le triangle $BIJ$ est une réduction de $BAC$, de rapport $\dfrac{1}{2}$. Son aire est donc le quart de celle de $BAC$. De même, l'aire de $DKL$ est le quart de celle de $DCA$.

   La diagonale $[AC]$ partage $ABCD$ en deux triangles, $BAC$ et $DCA$. Donc $BIJ$ et $DKL$ ont ensemble pour aire $\dfrac{1}{4}S$. Avec l'autre diagonale, $AIL$ et $CJK$ ont aussi ensemble pour aire $\dfrac{1}{4}S$.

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

   On obtient $IJKL$ en enlevant ces quatre triangles : il reste $S-\dfrac{1}{4}S-\dfrac{1}{4}S$. **L'aire de $IJKL$ est $\dfrac{1}{2}S$.**

4. Soit $L'$ le milieu de $[DA]$. Les points $I$, $J$, $K$ et $L'$ sont les milieux de $[AB]$, $[BC]$, $[CD]$ et $[DA]$. D'après la question 1), $\overrightarrow{L'K}=\overrightarrow{IJ}$.

   Or $IJKL$ est un parallélogramme, donc $\overrightarrow{LK}=\overrightarrow{IJ}$. On en déduit $\overrightarrow{L'K}=\overrightarrow{LK}$, donc $L'=L$. **Le point $L$ est le milieu de $[DA]$.**

   À chaque point $A$ du plan correspond un quadrilatère, parfois croisé ou aplati, et un seul. **Il y en a une infinité.**
