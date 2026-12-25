The idea is to express the sides of $IJKL$ using the diagonals of $ABCD$.

1.
   a. We work out averages: $I\left(\dfrac{0+8}{2}\,;\dfrac{0+2}{2}\right)$, and likewise for the others. **We find $I(4\,;1)$, $J(7\,;5)$, $K(4\,;7)$ and $L(1\,;3)$.**
   b. We have $\overrightarrow{IJ}(7-4\,;5-1)$ and $\overrightarrow{LK}(4-1\,;7-3)$, so **$\overrightarrow{IJ}(3\,;4)$ and $\overrightarrow{LK}(3\,;4)$**. These two vectors are equal: **$IJKL$ is a parallelogram**.

2.
   a. $I$ is the midpoint of $[AB]$, so $\overrightarrow{IB}=\dfrac{1}{2}\overrightarrow{AB}$. $J$ is the midpoint of $[BC]$, so $\overrightarrow{BJ}=\dfrac{1}{2}\overrightarrow{BC}$. Adding the vectors head to tail:

      $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ} \\ &= \dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC} \\ &= \dfrac{1}{2}\left(\overrightarrow{AB}+\overrightarrow{BC}\right) \\ &= \dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

   b. $L$ is the midpoint of $[DA]$ and $K$ that of $[CD]$:

      $$\begin{align*} \overrightarrow{LK} &= \overrightarrow{LD}+\overrightarrow{DK} \\ &= \dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC} \\ &= \dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

      So $\overrightarrow{IJ}=\overrightarrow{LK}$: **$IJKL$ is always a parallelogram. This is Varignon's theorem.**

   c. **Yes, the result is still true.** The calculation only uses the four midpoints and the head-to-tail rule, never the shape of $ABCD$. It still holds even if two sides cross.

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

3.
   a. From question 2), $\overrightarrow{IJ}=\dfrac{1}{2}\overrightarrow{AC}$, so $IJ=\dfrac{1}{2}AC$ for the lengths. In the same way:

      $$\begin{align*} \overrightarrow{JK} &= \overrightarrow{JC}+\overrightarrow{CK} \\ &= \dfrac{1}{2}\overrightarrow{BC}+\dfrac{1}{2}\overrightarrow{CD} \\ &= \dfrac{1}{2}\overrightarrow{BD} \end{align*}$$

      So $JK=\dfrac{1}{2}BD$. Opposite sides of a parallelogram have the same length. **So the perimeter is $2IJ+2JK=AC+BD$.**

      In the example, $\overrightarrow{AC}(6\,;8)$ and $\overrightarrow{BD}(-6\,;4)$. So $AC=\sqrt{36+64}=10$ and $BD=\sqrt{36+16}=\sqrt{52}=2\sqrt{13}$. **The perimeter is $10+2\sqrt{13}\approx17.2$.**

   b. The diagonals of $ABCD$ cross, so $IJKL$ is not flat.

      - A parallelogram is a rhombus when two consecutive sides have the same length, here $IJ=JK$. **$IJKL$ is a rhombus if and only if $AC=BD$.**
      - A parallelogram is a rectangle when two consecutive sides are perpendicular. Now $(IJ)$ is parallel to $(AC)$, and $(JK)$ is parallel to $(BD)$. **$IJKL$ is a rectangle if and only if $(AC)$ and $(BD)$ are perpendicular.**
      - **$IJKL$ is a square if and only if the diagonals of $ABCD$ have the same length and are perpendicular.**

   c. The diagonals of a rhombus are perpendicular: **if $ABCD$ is a rhombus, $IJKL$ is a rectangle**. The diagonals of a rectangle have the same length: **if $ABCD$ is a rectangle, $IJKL$ is a rhombus**.

4.
   a. We have $BI=\dfrac{1}{2}BA$, $BJ=\dfrac{1}{2}BC$ and $IJ=\dfrac{1}{2}AC$. So the triangle $BIJ$ is a reduction of $BAC$, with scale factor $\dfrac{1}{2}$. Its area is multiplied by $\left(\dfrac{1}{2}\right)^2=\dfrac{1}{4}$. **The area of $BIJ$ is a quarter of that of $BAC$.**

   b. In the same way, the area of $DKL$ is a quarter of that of $DCA$. Now the diagonal $[AC]$ splits $ABCD$ into two triangles, $BAC$ and $DCA$, with total area ~S~. **So the triangles $BIJ$ and $DKL$ together have an area of $\dfrac{1}{4}S$.**

      With the other diagonal $[BD]$, **the triangles $AIL$ and $CJK$ together also have an area of $\dfrac{1}{4}S$**.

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

   c. We get $IJKL$ by removing these four triangles from $ABCD$: what is left is $S-\dfrac{1}{4}S-\dfrac{1}{4}S$. **The area of $IJKL$ is $\dfrac{1}{2}S$.**

      In the example, we place $ABCD$ inside the square with vertices $A(0\,;0)$, $E(8\,;0)$, $F(8\,;8)$ and $G(0\,;8)$, of area ~64~. We remove four triangles:

      - $AEB$, with area $\dfrac{8\times2}{2}=8$;
      - $BFC$, with area $\dfrac{6\times2}{2}=6$;
      - $CGD$, with base $CG=6$ and height ~2~, and area ~6~;
      - $AGD$, with base $AG=8$ and height ~2~, and area ~8~.

      So ~S=64-28=36~. **The area of $ABCD$ is ~36~ and that of $IJKL$ is ~18~.**

5.
   a. $I$ is the midpoint of $[AB]$, so $\overrightarrow{IB}=\overrightarrow{AI}$. Since $\overrightarrow{AI}(3\,;1)$, we get $B(4+3\,;1+1)$, that is $B(7\,;2)$. In the same way, $\overrightarrow{BJ}(0\,;3)$ gives $C(7\,;8)$, then $\overrightarrow{CK}(-3\,;-1)$ gives $D(1\,;6)$. **We have $B(7\,;2)$, $C(7\,;8)$ and $D(1\,;6)$.**

      The midpoint of $[DA]$ has coordinates $\left(\dfrac{1+1}{2}\,;\dfrac{6+0}{2}\right)$, that is $(1\,;3)$. **This is indeed $L$.**

   b. $I$, $J$, $K$ and $L'$ are the midpoints of $[AB]$, $[BC]$, $[CD]$ and $[DA]$. From question 2), $\overrightarrow{L'K}=\overrightarrow{IJ}$. Now $IJKL$ is a parallelogram, so $\overrightarrow{LK}=\overrightarrow{IJ}$. We deduce that $\overrightarrow{L'K}=\overrightarrow{LK}$. **So $L'=L$: the point $L$ is the midpoint of $[DA]$.**

   c. Each point $A$ of the plane gives one quadrilateral $ABCD$, sometimes crossed or flat, and only one. **There are infinitely many.**
