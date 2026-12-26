The direction of a plane is known as soon as we have two non-collinear vectors in it. Two intersecting planes therefore cannot share two such vectors.

1.
   a. The lines $d_1$ and $\Delta$ are in $P_1$, so $\vec{u}$ and $\vec{w}$ are in the direction of $P_1$. They are not collinear: they form a basis of it. Similarly, $d_2$ and $\Delta$ are in $P_2$, and $\vec{u}$ is also a direction vector of $d_2$. **So $(\vec{u}\,;\vec{w})$ is a basis of both directions.**
   b. The planes $P_1$ and $P_2$ have the same direction: they are parallel. But they intersect along a line: this is a contradiction. The vectors $\vec{u}$ and $\vec{w}$ are therefore collinear: **$\Delta$ is parallel to $d_1$ and to $d_2$**.

2.
   a. The planes $(SAB)$ and $(SCD)$ have the point $S$ in common. They are distinct: otherwise, $S$ would be in the plane $(ABC)$. **So they intersect along a line**, which passes through $S$.

      The line $(AB)$ is in $(SAB)$, the line $(CD)$ is in $(SCD)$, and they are parallel, because $ABCD$ is a parallelogram. By the roof theorem, **the intersection is the line parallel to $(AB)$ and to $(CD)$ passing through $S$**.
   b. We reason in the same way with $(AD)$ and $(BC)$, which are parallel. **The intersection of the planes $(SAD)$ and $(SBC)$ is the line parallel to $(AD)$ and to $(BC)$ passing through $S$.**

3.
   a. The point $M$ is in both planes. The point $B$ is in $(BCM)$, but not in $(SAD)$: the planes are distinct, so they intersect along a line which passes through $M$. The line $(BC)$ is in $(BCM)$, the line $(AD)$ is in $(SAD)$, and they are parallel. By the roof theorem, **the intersection is the line parallel to $(AD)$ passing through $M$**.
   b. By vector addition:

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{SN}-\overrightarrow{SM} \\ &= \dfrac{1}{3}\overrightarrow{SD}-\dfrac{1}{3}\overrightarrow{SA} \\ &= \dfrac{1}{3}\overrightarrow{AD} \end{align*}$$

      So $N$ is on the line parallel to $(AD)$ passing through $M$. It is also on $[SD]$, by definition. Now $M$ is not on $(SD)$: this parallel line and $(SD)$ are distinct and have only one common point. **So the line of question 3) a) cuts $[SD]$ at $N$.**
   c. The plane $(BCM)$ cuts the base along $[BC]$, the face $SCD$ along $[CN]$, the face $SAD$ along $[NM]$ and the face $SAB$ along $[MB]$. The cross-section is the quadrilateral $BCNM$.

      Since $\overrightarrow{AD}=\overrightarrow{BC}$, we have $\overrightarrow{MN}=\dfrac{1}{3}\overrightarrow{BC}$. The sides $[MN]$ and $[BC]$ are parallel, but do not have the same length: **the cross-section is a trapezium**. For $BC=6$ cm, **$MN=2$ cm**.

      ```figure
      fenetre: -1.9 ; 5.15 ; -1.75 ; 4.93
      taille: moyenne
      description: The same pyramid. The cross-section BCNM, a trapezium, is orange: [MN] is parallel to [BC] and shorter. Two blue dashed lines pass through S, one parallel to (AD), the other parallel to (AB).
      ---
      polygone(point(0, 0, visible=faux), point(4.6, 0, visible=faux), point(1.797, 2.16, visible=faux), point(0.263, 2.16, visible=faux), couleur="orange", epaisseur=0, remplissage="orange", opacite_fond=0.18)
      segment(point(1.07, 3.84, visible=faux), point(-1.35, -1.2, visible=faux), couleur="gris")
      segment(point(1.07, 3.84, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(1.07, 3.84, visible=faux), point(4.6, 0, visible=faux), couleur="gris")
      segment(point(1.07, 3.84, visible=faux), point(3.25, -1.2, visible=faux), couleur="gris")
      segment(point(-1.35, -1.2, visible=faux), point(0, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(-1.35, -1.2, visible=faux), point(3.25, -1.2, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(4.6, 0, visible=faux), couleur="gris", trait="tirets")
      segment(point(4.6, 0, visible=faux), point(3.25, -1.2, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(4.6, 0, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(4.6, 0, visible=faux), point(1.797, 2.16, visible=faux), couleur="orange", epaisseur=3)
      segment(point(1.797, 2.16, visible=faux), point(0.263, 2.16, visible=faux), couleur="orange", epaisseur=3)
      segment(point(0.263, 2.16, visible=faux), point(0, 0, visible=faux), couleur="orange", epaisseur=3, trait="tirets")
      segment(point(3.14, 3.84, visible=faux), point(-1, 3.84, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      segment(point(1.677, 4.38, visible=faux), point(0.462, 3.3, visible=faux), couleur="bleu", epaisseur=2, trait="tirets")
      S = point(1.07, 3.84, couleur="noir", etiquette="haut-gauche")
      A = point(-1.35, -1.2, couleur="noir", etiquette="bas-gauche")
      B = point(0, 0, couleur="noir", etiquette="haut-gauche")
      C = point(4.6, 0, couleur="noir", etiquette="bas-droite")
      D = point(3.25, -1.2, couleur="noir", etiquette="bas-droite")
      M = point(0.263, 2.16, couleur="noir", etiquette="haut-gauche")
      N = point(1.797, 2.16, couleur="noir", etiquette="bas-gauche")
      ```

      The two blue dashed lines passing through $S$ are those of question 2).

4.
   a. The point $O$ is on $a_2$, so it is in $Q_1$ and in $Q_3$. It is also on $a_3$, so it is in $Q_1$ and in $Q_2$. Thus $O$ is both in $Q_2$ and in $Q_3$: it is on their intersection $a_1$. **The three lines are concurrent at $O$.**
   b. The lines $a_2$ and $a_3$ are both in the plane $Q_1$. Two lines of the same plane which do not meet are parallel.

      The planes $Q_2$ and $Q_3$ intersect along $a_1$. The line $a_3$ is in $Q_2$, the line $a_2$ is in $Q_3$, and they are parallel. By the roof theorem, **$a_1$ is parallel to $a_2$ and to $a_3$**.
   c. In a tetrahedron, the planes of the three faces sharing a vertex intersect in pairs along three edges which are **concurrent** at this vertex. In a right prism with a triangular base, the planes of the three lateral faces intersect in pairs along three **parallel** edges.
