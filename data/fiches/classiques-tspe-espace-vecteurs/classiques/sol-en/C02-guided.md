Each midpoint gives an equality of vectors. We then compare these vectors with the two diagonals $\overrightarrow{AC}$ and $\overrightarrow{BD}$.

1.
   a. $I$ is the midpoint of $[AB]$ and $J$ that of $[BC]$, so:

      $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ} \\ &= \dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC} \\ &= \dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

      Similarly, in the triangle $ACD$, $\overrightarrow{LK}=\overrightarrow{LD}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{AC}$. So $\overrightarrow{IJ}=\overrightarrow{LK}$: **$IJKL$ is a parallelogram**.
   b. In the triangle $ABD$, we obtain similarly **$\overrightarrow{IL}=\overrightarrow{IA}+\overrightarrow{AL}=\dfrac{1}{2}\overrightarrow{BD}$**.

      If $\overrightarrow{IJ}$ and $\overrightarrow{IL}$ were collinear, $\overrightarrow{AC}$ and $\overrightarrow{BD}$ would be too. The lines $(AC)$ and $(BD)$ would be parallel, so $A$, $B$, $C$ and $D$ would be coplanar: this is false. **$\overrightarrow{IJ}$ and $\overrightarrow{IL}$ are not collinear**: the parallelogram is not degenerate.
   c. **Yes**: the four vertices of a parallelogram are in the same plane, whereas $A$, $B$, $C$ and $D$ are not.

      ```figure
      fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
      taille: moyenne
      description: The same figure, where the parallelogram IJKL is drawn in orange: [IJ] and [LK] are parallel to [AC], [JK] and [IL] are parallel to [BD].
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
   a. The plane $(IJK)$ also contains $L$. The vectors $\overrightarrow{IJ}$ and $\overrightarrow{IL}$ are therefore in its direction, and so are their doubles $\overrightarrow{AC}$ and $\overrightarrow{BD}$. These are not collinear: **they form a basis of the direction of the plane $(IJK)$**.

      The vector $\overrightarrow{AC}$ is a direction vector of the line $(AC)$ and it is in the direction of the plane: the line is parallel to the plane. The same goes for $(BD)$. **The plane $(IJK)$ is parallel to $(AC)$ and to $(BD)$.**
   b. Suppose that $A$ is in the plane $(IJK)$. The line $(AI)$ is then in this plane, and so is $B$, because $B$ is on $(AI)$. Similarly, $C$ is on $(BJ)$, so it is in the plane, then $D$ is on $(CK)$, so it is in the plane. The four points would be coplanar: this is false.

      If we suppose that $B$, $C$ or $D$ is in the plane, we go round in the same way, from vertex to vertex, and we reach the same contradiction. **None of the four points is in the plane $(IJK)$.**
   c. **No**: $A$ is on $(AC)$ and $B$ on $(BD)$, but neither of them is in the plane. The plane $(IJK)$ is therefore strictly parallel to the two lines.

3.
   a. In the triangle $ABC$, $I$ and $M$ are the midpoints of $[AB]$ and $[AC]$, so **$\overrightarrow{IM}=\dfrac{1}{2}\overrightarrow{BC}$**. In the triangle $BCD$, $N$ and $K$ are the midpoints of $[BD]$ and $[CD]$: $\overrightarrow{NK}=\overrightarrow{ND}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{BD}+\dfrac{1}{2}\overrightarrow{DC}$, so **$\overrightarrow{NK}=\dfrac{1}{2}\overrightarrow{BC}$**.
   b. We have $\overrightarrow{IM}=\overrightarrow{NK}$, so $IMKN$ is a parallelogram. Its diagonals $[IK]$ and $[MN]$ have the same midpoint.

      Moreover, $[IK]$ and $[JL]$ are the diagonals of the parallelogram $IJKL$: they also have the same midpoint.

      **So the three segments have the same midpoint $O$, that of $[IK]$.** These are the segments joining the midpoints of two opposite edges of the tetrahedron $ABCD$.

      ```figure
      fenetre: -0.55 ; 6.55 ; -1.65 ; 4.45
      taille: moyenne
      description: The tetrahedron ABCD, in grey, with the midpoints of its six edges. The segments [IK], [JL] and [MN], in orange dashes, meet at the same point O, inside the solid.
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
   a. A parallelogram is a rhombus if and only if two consecutive sides have the same length, here $IJ=IL$. Now $IJ=\dfrac{1}{2}AC$ and $IL=\dfrac{1}{2}BD$. **$IJKL$ is a rhombus if and only if $AC=BD$.**
   b. A parallelogram is a rectangle if and only if its diagonals have the same length: **the condition is $IK=JL$**.

5.
   a. The triangle $ACD$ is equilateral, with side $a$, and $K$ is the midpoint of $[CD]$. The median $[AK]$ is also a height. By Pythagoras' theorem:

      $$AK^2=a^2-\left(\dfrac{a}{2}\right)^2=\dfrac{3a^2}{4}$$

      The same goes for the equilateral triangle $BCD$. **So $AK=BK=\dfrac{a\sqrt{3}}{2}$.**
   b. The triangle $ABK$ is isosceles at $K$, and $I$ is the midpoint of $[AB]$: $(KI)$ is also a height. The triangle $AIK$ is right-angled at $I$:

      $$IK^2=AK^2-AI^2=\dfrac{3a^2}{4}-\dfrac{a^2}{4}$$

      So **$IK^2=\dfrac{a^2}{2}$**.
   c. We have $AC=BD=a$, so $IJKL$ is a rhombus. We also have $IK^2=JL^2$, so $IK=JL$ and $IJKL$ is a rectangle. **It is a square**, with side $IJ=\dfrac{1}{2}AC=\dfrac{a}{2}$.

      **Its area is $\dfrac{a^2}{4}$.** For $a=6$ cm, it is $9$ cm². So we can cut a regular tetrahedron, whose faces are all triangles, and obtain a square slice.
