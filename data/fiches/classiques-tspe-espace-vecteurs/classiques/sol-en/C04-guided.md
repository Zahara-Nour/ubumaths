We express everything with the three edges from $A$: the vectors $\overrightarrow{AB}$, $\overrightarrow{AD}$ and $\overrightarrow{AE}$ form a basis of space.

1. $ABCD$ is a square, so $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$. Moreover, $\overrightarrow{CG}=\overrightarrow{AE}$. By vector addition, $\overrightarrow{AG}=\overrightarrow{AC}+\overrightarrow{CG}$: **$\overrightarrow{AG}=\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}$**.

2.
   a. We split each vector by going through $A$:

      $$\begin{align*} \overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE} &= 3\overrightarrow{PA}+\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE} \\ &= -3\overrightarrow{AP}+\overrightarrow{AG} \end{align*}$$

      Now $3\overrightarrow{AP}=\overrightarrow{AG}$, so $\overrightarrow{PB}+\overrightarrow{PD}+\overrightarrow{PE}=\vec{0}$. **$P$ is the centroid of the triangle $BDE$.**
   b. In the previous equality, we go through $B$: $3\overrightarrow{PB}+\overrightarrow{BD}+\overrightarrow{BE}=\vec{0}$, so **$\overrightarrow{BP}=\dfrac{1}{3}\left(\overrightarrow{BD}+\overrightarrow{BE}\right)$**. The vector $\overrightarrow{BP}$ is a linear combination of $\overrightarrow{BD}$ and $\overrightarrow{BE}$, which are not collinear: **$P$ is in the plane $(BDE)$**.
   c. The vectors $\overrightarrow{AB}$, $\overrightarrow{AD}$ and $\overrightarrow{AE}$ are not coplanar, so $A$ is not in the plane $(BDE)$. The line $(AG)$ is not contained in this plane: it has at most one point in common with it. Now $P$ is on $(AG)$ and in $(BDE)$. **So $P$ is the only common point.**

3.
   a. We read on the cube **$\overrightarrow{GC}=-\overrightarrow{AE}$, $\overrightarrow{GF}=-\overrightarrow{AD}$ and $\overrightarrow{GH}=-\overrightarrow{AB}$**. Their sum is:

      $$\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH}=-\left(\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}\right)$$

      This is $-\overrightarrow{AG}$, so **$\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH}=\overrightarrow{GA}$**.
   b. Going through $G$, we obtain:

      $$\begin{align*} \overrightarrow{QC}+\overrightarrow{QF}+\overrightarrow{QH} &= 3\overrightarrow{QG}+\overrightarrow{GC}+\overrightarrow{GF}+\overrightarrow{GH} \\ &= -3\overrightarrow{GQ}+\overrightarrow{GA}=\vec{0} \end{align*}$$

      So **$Q$ is the centroid of the triangle $CFH$**, and it is in the plane $(CFH)$. It is also on $(AG)$. Finally, $\overrightarrow{GC}$, $\overrightarrow{GF}$ and $\overrightarrow{GH}$ are not coplanar, so $G$ is not in $(CFH)$: the line $(AG)$ is not contained in this plane. **$Q$ is the only point common to $(AG)$ and $(CFH)$.**
   c. We calculate $\overrightarrow{PQ}$:

      $$\begin{align*} \overrightarrow{PQ} &= \overrightarrow{PA}+\overrightarrow{AG}+\overrightarrow{GQ} \\ &= -\dfrac{1}{3}\overrightarrow{AG}+\overrightarrow{AG}-\dfrac{1}{3}\overrightarrow{AG} \\ &= \dfrac{1}{3}\overrightarrow{AG} \end{align*}$$

      The vectors $\overrightarrow{AP}$, $\overrightarrow{PQ}$ and $\overrightarrow{QG}$ are all equal to $\dfrac{1}{3}\overrightarrow{AG}$. **So $AP=PQ=QG$: the two planes cut the diagonal into three segments of the same length.**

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

   d. $BDHF$ and $CDEF$ are parallelograms, so $\overrightarrow{FH}=\overrightarrow{BD}$ and $\overrightarrow{CF}=\overrightarrow{DE}$. The vectors $\overrightarrow{BD}$ and $\overrightarrow{DE}$ are not collinear: they form a basis of the direction of each of the two planes. The planes $(BDE)$ and $(CFH)$ are therefore parallel.

      If they were the same plane, they would cut $(AG)$ at the same point. Now $P\neq Q$. **They are strictly parallel.**

4.
   a. **No.** We only used equalities of vectors, such as $\overrightarrow{CG}=\overrightarrow{AE}$ or $\overrightarrow{FH}=\overrightarrow{BD}$, and non-coplanar vectors. All this remains true in a cuboid. **In any cuboid, the planes $(BDE)$ and $(CFH)$ cut the diagonal $[AG]$ into three segments of the same length.**
   b. The triangle $ABC$ is right-angled at $B$: $AC^2=3^2+4^2=25$. The edge $[CG]$ is perpendicular to the face $ABCD$, so the triangle $ACG$ is right-angled at $C$: $AG^2=25+12^2=169$. **So $AG=13$ cm and $AP=\dfrac{13}{3}$ cm, that is, about $4.3$ cm.**

5.
   a. Similarly, $AC^2=2a^2$ and $AG^2=2a^2+a^2=3a^2$, so $AG=a\sqrt{3}$. Since $AP=\dfrac{1}{3}AG$, **$AP=\dfrac{a\sqrt{3}}{3}$**.
   b. The sides of $BDE$ are diagonals of faces: they all measure $a\sqrt{2}$. **$BDE$ is equilateral.** Its medians are also heights, with length:

      $$\dfrac{\sqrt{3}}{2}\times a\sqrt{2}=\dfrac{a\sqrt{6}}{2}$$

      The centroid $P$ is at two thirds of the median from $B$: $BP=\dfrac{2}{3}\times\dfrac{a\sqrt{6}}{2}$, so **$BP=\dfrac{a\sqrt{6}}{3}$**.
   c. We calculate $AP^2+BP^2$:

      $$\begin{align*} AP^2+BP^2 &= \dfrac{3a^2}{9}+\dfrac{6a^2}{9} \\ &= a^2=AB^2 \end{align*}$$

      By the converse of Pythagoras' theorem, the triangle $ABP$ is right-angled at $P$: **the lines $(AP)$ and $(BP)$ are perpendicular**. Since $DP=EP=BP$ and $AD=AE=a$, the same calculation shows that **$(AP)$ is also perpendicular to $(DP)$ and to $(EP)$**.

      Remark: when we look at the cube along the diagonal $[AG]$, its outline appears hexagonal.

6. The plane $(BDE)$ cuts off the tetrahedron $ABDE$. Its base $ABD$ is a right-angled triangle with area $\dfrac{a^2}{2}$ and its height is $AE=a$. Its volume is:

   $$\dfrac{1}{3}\times\dfrac{a^2}{2}\times a=\dfrac{a^3}{6}$$

   Similarly, the plane $(CFH)$ cuts off the tetrahedron $GCFH$, with base $GFH$ and height $GC=a$: its volume is also $\dfrac{a^3}{6}$. Between the two planes, there remains:

   $$a^3-2\times\dfrac{a^3}{6}=\dfrac{2a^3}{3}$$

   **The three pieces have volumes $\dfrac{a^3}{6}$, $\dfrac{2a^3}{3}$ and $\dfrac{a^3}{6}$.** The diagonal is divided into three equal parts, but the cube is not.
