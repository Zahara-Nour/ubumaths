Each midpoint gives an equality of vectors. We then compare these vectors with the two diagonals $\overrightarrow{AC}$ and $\overrightarrow{BD}$.

1. In the triangles $ABC$ and $ACD$, we use the midpoints:

   $$\begin{align*} \overrightarrow{IJ} &= \overrightarrow{IB}+\overrightarrow{BJ}=\dfrac{1}{2}\overrightarrow{AB}+\dfrac{1}{2}\overrightarrow{BC}=\dfrac{1}{2}\overrightarrow{AC} \\ \overrightarrow{LK} &= \overrightarrow{LD}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{AD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{AC} \end{align*}$$

   So $\overrightarrow{IJ}=\overrightarrow{LK}$: $IJKL$ is a parallelogram. Similarly, in the triangle $ABD$, $\overrightarrow{IL}=\dfrac{1}{2}\overrightarrow{BD}$.

   If $\overrightarrow{IJ}$ and $\overrightarrow{IL}$ were collinear, $\overrightarrow{AC}$ and $\overrightarrow{BD}$ would be too. The lines $(AC)$ and $(BD)$ would be parallel, so $A$, $B$, $C$ and $D$ would be coplanar: this is false. **$IJKL$ is a non-degenerate parallelogram.** Its vertices are in the same plane, whereas $A$, $B$, $C$ and $D$ are not.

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

2. The vectors $\overrightarrow{AC}=2\overrightarrow{IJ}$ and $\overrightarrow{BD}=2\overrightarrow{IL}$ are in the direction of the plane $(IJK)$, which also contains $L$. **This plane is therefore parallel to the lines $(AC)$ and $(BD)$.**

   Suppose that one of the points $A$, $B$, $C$ and $D$ is in this plane, for example $A$. The line $(AI)$ is then in the plane, so $B$ is too. Similarly, $C$ is on $(BJ)$, then $D$ is on $(CK)$: the four points would be in the plane. This is false, because they are not coplanar. Starting from $B$, $C$ or $D$, we go round in the same way. **The plane $(IJK)$ contains none of the four points**: it is strictly parallel to the two lines.

3. In the triangles $ABC$ and $BCD$:

   $$\begin{align*} \overrightarrow{IM} &= \overrightarrow{IA}+\overrightarrow{AM}=\dfrac{1}{2}\overrightarrow{BA}+\dfrac{1}{2}\overrightarrow{AC}=\dfrac{1}{2}\overrightarrow{BC} \\ \overrightarrow{NK} &= \overrightarrow{ND}+\overrightarrow{DK}=\dfrac{1}{2}\overrightarrow{BD}+\dfrac{1}{2}\overrightarrow{DC}=\dfrac{1}{2}\overrightarrow{BC} \end{align*}$$

   So $\overrightarrow{IM}=\overrightarrow{NK}$: $IMKN$ is a parallelogram, and its diagonals $[IK]$ and $[MN]$ have the same midpoint. Now $[IK]$ and $[JL]$ are the diagonals of the parallelogram $IJKL$: they also have the same midpoint. **The three segments have the same midpoint $O$.**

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
   a. The triangles $ACD$ and $BCD$ are equilateral, with side $a$. Their medians $[AK]$ and $[BK]$ are also heights. By Pythagoras' theorem, $AK^2=BK^2=a^2-\dfrac{a^2}{4}=\dfrac{3a^2}{4}$.

      The triangle $ABK$ is isosceles at $K$ and $I$ is the midpoint of $[AB]$: the triangle $AIK$ is right-angled at $I$. So:

      $$IK^2=AK^2-AI^2=\dfrac{3a^2}{4}-\dfrac{a^2}{4}=\dfrac{a^2}{2}$$

      The same reasoning in the triangle $BCL$, isosceles at $L$, gives $JL^2=\dfrac{a^2}{2}$. **$IK=JL=\dfrac{a\sqrt{2}}{2}$.**
   b. The sides of $IJKL$ measure $\dfrac{1}{2}AC$ or $\dfrac{1}{2}BD$, that is, $\dfrac{a}{2}$: it is a rhombus. Its diagonals $[IK]$ and $[JL]$ have the same length: it is a rectangle. **The cross-section is a square with side $\dfrac{a}{2}$.**

      Its area is $\dfrac{a^2}{4}$. **For $a=6$ cm, it is $9$ cm².** The slice is a square, whereas all the faces of the tetrahedron are triangles.
