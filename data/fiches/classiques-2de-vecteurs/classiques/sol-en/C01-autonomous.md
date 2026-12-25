The idea is to express the sides of $IJKL$ using the diagonals of $ABCD$.

1. We use the midpoints and add the vectors head to tail:

   $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ} \\ &= \dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC}=\dfrac{1}{2}\overrightarrow{AC} \\ \overrightarrow{LK} &= \overrightarrow{LD}+\overrightarrow{DK} \\ &= \dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

   So $\overrightarrow{IJ}=\overrightarrow{LK}$. **$IJKL$ is a parallelogram: this is Varignon's theorem.**

   The calculation never uses the shape of $ABCD$. **The result is still true with a dent**, and even if two sides cross.

   ```figure
   fenetre: -1 ; 11 ; -1 ; 9
   taille: moyenne
   description: A quadrilateral ABCD with a dent at D, in blue. The midpoints of its sides form the parallelogram IJKL, in orange. The diagonal AC, dashed, is parallel to IJ and to LK.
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

   Remark: if the lines $(AC)$ and $(BD)$ are parallel, the parallelogram is flat. This never happens when $ABCD$ is convex, because its diagonals cross.

2. We work out a second side:

   $$\begin{align*} \overrightarrow{JK} &= \overrightarrow{JC}+\overrightarrow{CK} \\ &= \dfrac{1}{2}\overrightarrow{BC}+\dfrac{1}{2}\overrightarrow{CD} \\ &= \dfrac{1}{2}\overrightarrow{BD} \end{align*}$$

   So, for the lengths, $IJ=\dfrac{1}{2}AC$ and $JK=\dfrac{1}{2}BD$. Moreover, $(IJ)$ is parallel to $(AC)$, and $(JK)$ is parallel to $(BD)$. Since the diagonals cross, $IJKL$ is not flat.

   - A parallelogram is a rhombus when two consecutive sides have the same length. **$IJKL$ is a rhombus if and only if $AC=BD$.**
   - A parallelogram is a rectangle when two consecutive sides are perpendicular. **$IJKL$ is a rectangle if and only if $(AC)$ and $(BD)$ are perpendicular.**
   - **$IJKL$ is a square if and only if the diagonals of $ABCD$ have the same length and are perpendicular.**

3. We have $BI=\dfrac{1}{2}BA$, $BJ=\dfrac{1}{2}BC$ and $IJ=\dfrac{1}{2}AC$. The triangle $BIJ$ is a reduction of $BAC$, with scale factor $\dfrac{1}{2}$. So its area is a quarter of that of $BAC$. In the same way, the area of $DKL$ is a quarter of that of $DCA$.

   The diagonal $[AC]$ splits $ABCD$ into two triangles, $BAC$ and $DCA$. So $BIJ$ and $DKL$ together have an area of $\dfrac{1}{4}S$. With the other diagonal, $AIL$ and $CJK$ together also have an area of $\dfrac{1}{4}S$.

   ```figure
   fenetre: -1 ; 9 ; -1 ; 9
   taille: moyenne
   description: The quadrilateral ABCD and its two diagonals, dashed. The triangles BIJ and DKL are blue, the triangles AIL and CJK are orange. The parallelogram IJKL is left in the middle.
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

   We get $IJKL$ by removing these four triangles: what is left is $S-\dfrac{1}{4}S-\dfrac{1}{4}S$. **The area of $IJKL$ is $\dfrac{1}{2}S$.**

4. Let $L'$ be the midpoint of $[DA]$. The points $I$, $J$, $K$ and $L'$ are the midpoints of $[AB]$, $[BC]$, $[CD]$ and $[DA]$. From question 1), $\overrightarrow{L'K}=\overrightarrow{IJ}$.

   Now $IJKL$ is a parallelogram, so $\overrightarrow{LK}=\overrightarrow{IJ}$. We deduce that $\overrightarrow{L'K}=\overrightarrow{LK}$, so $L'=L$. **The point $L$ is the midpoint of $[DA]$.**

   Each point $A$ of the plane gives one quadrilateral, sometimes crossed or flat, and only one. **There are infinitely many.**
