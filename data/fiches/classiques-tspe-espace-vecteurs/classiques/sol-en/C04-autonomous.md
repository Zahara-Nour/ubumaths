We express everything with the three edges from $A$: the vectors $\overrightarrow{AB}$, $\overrightarrow{AD}$ and $\overrightarrow{AE}$ form a basis of space.

1. We have $\overrightarrow{AG}=\overrightarrow{AC}+\overrightarrow{CG}$, with $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$ and $\overrightarrow{CG}=\overrightarrow{AE}$: $\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}$. The point $P$ satisfies $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$. Going through $A$:

   $$\begin{align*} \vec{0} &= 3\overrightarrow{PA}+\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE} \\ &= -3\overrightarrow{AP}+\overrightarrow{AG} \end{align*}$$

   **So $\overrightarrow{AP}=\dfrac{1}{3}\overrightarrow{AG}$.** The point $P$ is therefore on the line $(AG)$. As the centroid of $BDE$, it is also in the plane $(BDE)$. Finally, $\overrightarrow{AB}$, $\overrightarrow{AD}$ and $\overrightarrow{AE}$ are not coplanar, so $A$ is not in $(BDE)$: the line $(AG)$ is not contained in this plane. **$P$ is the only point common to $(AG)$ and $(BDE)$.**

2.
   a. We read on the cube $\overrightarrow{GC}=-\overrightarrow{AE}$, $\overrightarrow{GF}=-\overrightarrow{AD}$ and $\overrightarrow{GH}=-\overrightarrow{AB}$: their sum is $\overrightarrow{GA}$. The point $Q$ satisfies $\overrightarrow{QC}+\overrightarrow{QF}+\overrightarrow{QH}=\vec{0}$. Going through $G$, we obtain $3\overrightarrow{QG}+\overrightarrow{GA}=\vec{0}$, so $\overrightarrow{GQ}=\dfrac{1}{3}\overrightarrow{GA}$.

      The point $Q$ is therefore on $(AG)$ and in $(CFH)$. Since $\overrightarrow{GC}$, $\overrightarrow{GF}$ and $\overrightarrow{GH}$ are not coplanar, $G$ is not in $(CFH)$, and $Q$ is the only point common to $(AG)$ and $(CFH)$. Finally:

      $$\begin{align*} \overrightarrow{PQ} &= \overrightarrow{PA}+\overrightarrow{AG}+\overrightarrow{GQ} \\ &= -\dfrac{1}{3}\overrightarrow{AG}+\overrightarrow{AG}-\dfrac{1}{3}\overrightarrow{AG} \\ &= \dfrac{1}{3}\overrightarrow{AG} \end{align*}$$

      The vectors $\overrightarrow{AP}$, $\overrightarrow{PQ}$ and $\overrightarrow{QG}$ are equal. **So $AP=PQ=QG$: the diagonal is cut into three segments of the same length.**

      ```figure
      fenetre: -2.23 ; 4.55 ; -1.99 ; 4.55
      taille: moyenne
      description: The same cube, where the triangles BDE and CFH are shaded. The diagonal [AG] passes through the blue triangle at P and through the orange triangle at Q. These two points cut it into three equal parts.
      ---
      polygone(point(2.32, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.15)
      polygone(point(-1.68, -1.44, visible=faux), point(4, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=0, remplissage="bleu", opacite_fond=0.15)
      segment(point(0, 0, visible=faux), point(-1.68, -1.44, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(4, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(0, 0, visible=faux), point(0, 4, visible=faux), couleur="gris", trait="tirets")
      segment(point(-1.68, -1.44, visible=faux), point(2.32, -1.44, visible=faux), couleur="gris")
      segment(point(-1.68, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(4, 0, visible=faux), couleur="gris")
      segment(point(2.32, -1.44, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(4, 0, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(-1.68, 2.56, visible=faux), couleur="gris")
      segment(point(0, 4, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(-1.68, 2.56, visible=faux), point(2.32, 2.56, visible=faux), couleur="gris")
      segment(point(2.32, 2.56, visible=faux), point(4, 4, visible=faux), couleur="gris")
      segment(point(-1.68, -1.44, visible=faux), point(4, 0, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      segment(point(4, 0, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      segment(point(-1.68, -1.44, visible=faux), point(0, 4, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      segment(point(2.32, -1.44, visible=faux), point(-1.68, 2.56, visible=faux), couleur="orange", epaisseur=2)
      segment(point(-1.68, 2.56, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
      segment(point(2.32, -1.44, visible=faux), point(4, 4, visible=faux), couleur="orange", epaisseur=2)
      segment(point(0, 0, visible=faux), point(2.32, 2.56, visible=faux), couleur="noir", epaisseur=2, trait="tirets")
      A = point(0, 0, couleur="noir", etiquette="haut-gauche")
      B = point(-1.68, -1.44, couleur="noir", etiquette="bas-gauche")
      C = point(2.32, -1.44, couleur="noir", etiquette="bas-droite")
      D = point(4, 0, couleur="noir", etiquette="bas-droite")
      E = point(0, 4, couleur="noir", etiquette="haut-gauche")
      F = point(-1.68, 2.56, couleur="noir", etiquette="haut-gauche")
      G = point(2.32, 2.56, couleur="noir", etiquette="haut-gauche")
      H = point(4, 4, couleur="noir", etiquette="haut-droite")
      P = point(0.773, 0.853, couleur="noir", etiquette="haut-gauche")
      Q = point(1.547, 1.707, couleur="noir", etiquette="haut-gauche")
      ```

   b. $BDHF$ and $CDEF$ are parallelograms, so $\overrightarrow{FH}=\overrightarrow{BD}$ and $\overrightarrow{CF}=\overrightarrow{DE}$. The vectors $\overrightarrow{BD}$ and $\overrightarrow{DE}$ are not collinear: they form a basis of the direction of each of the two planes, which are therefore parallel. If they were the same plane, they would cut $(AG)$ at the same point. Now $P\neq Q$. **The two planes are strictly parallel.**

3. **Yes**: we only used equalities of vectors and non-coplanar vectors, never the fact that the edges have the same length. All this remains true in a cuboid.

   The triangle $ABC$ is right-angled at $B$: $AC^2=3^2+4^2=25$. The edge $[CG]$ is perpendicular to the face $ABCD$, so the triangle $ACG$ is right-angled at $C$: $AG^2=25+12^2=169$. **So $AG=13$ cm and $AP=\dfrac{13}{3}$ cm, that is, about $4.3$ cm.**

4.
   a. Similarly, in the cube, $AG^2=2a^2+a^2=3a^2$, so **$AP=\dfrac{1}{3}AG=\dfrac{a\sqrt{3}}{3}$**.

      The sides of $BDE$ are diagonals of faces, with length $a\sqrt{2}$: this triangle is equilateral. Its medians are also heights, with length $\dfrac{\sqrt{3}}{2}\times a\sqrt{2}=\dfrac{a\sqrt{6}}{2}$. The point $P$ is at two thirds of the median from $B$, so **$BP=\dfrac{a\sqrt{6}}{3}$**. Thus:

      $$\begin{align*} AP^2+BP^2 &= \dfrac{3a^2}{9}+\dfrac{6a^2}{9} \\ &= a^2=AB^2 \end{align*}$$

      By the converse of Pythagoras' theorem, **the lines $(AP)$ and $(BP)$ are perpendicular**.
   b. The plane $(BDE)$ cuts off the tetrahedron $ABDE$, with base $ABD$, of area $\dfrac{a^2}{2}$, and height $AE=a$. Its volume is:

      $$\dfrac{1}{3}\times\dfrac{a^2}{2}\times a=\dfrac{a^3}{6}$$

      Similarly, the plane $(CFH)$ cuts off the tetrahedron $GCFH$, with volume $\dfrac{a^3}{6}$. There remains $a^3-2\times\dfrac{a^3}{6}=\dfrac{2a^3}{3}$ between the two planes. **The three pieces have volumes $\dfrac{a^3}{6}$, $\dfrac{2a^3}{3}$ and $\dfrac{a^3}{6}$.**
