The direction of a plane is known as soon as we have two non-collinear vectors in it. Two intersecting planes therefore cannot share two such vectors.

1. Suppose that $\vec{u}$ and $\vec{w}$ are not collinear. The lines $d_1$ and $\Delta$ are in $P_1$, so $\vec{u}$ and $\vec{w}$ are in the direction of $P_1$: they form a basis of it. Similarly, $d_2$ and $\Delta$ are in $P_2$: $\vec{u}$ and $\vec{w}$ also form a basis of the direction of $P_2$. The two planes therefore have the same direction: they are parallel. But they intersect along a line: this is a contradiction.

   So $\vec{u}$ and $\vec{w}$ are collinear: **$\Delta$ is parallel to $d_1$ and to $d_2$**.

2. The planes $(SAB)$ and $(SCD)$ have the point $S$ in common. They are distinct: otherwise, $S$ would be in the plane $(ABC)$. So they intersect along a line which passes through $S$. Moreover, $(AB)$ is in $(SAB)$, $(CD)$ is in $(SCD)$, and these lines are parallel, because $ABCD$ is a parallelogram. By the roof theorem, **the intersection of $(SAB)$ and $(SCD)$ is the line parallel to $(AB)$ passing through $S$**.

   We reason in the same way with $(AD)$ and $(BC)$: **the intersection of $(SAD)$ and $(SBC)$ is the line parallel to $(AD)$ passing through $S$**.

3. The point $M$ is in the planes $(BCM)$ and $(SAD)$. The point $B$ is not in $(SAD)$: the two planes are distinct, so they intersect along a line which passes through $M$. Since $(BC)$ and $(AD)$ are parallel, the roof theorem shows that this line is the line parallel to $(AD)$ passing through $M$.

   Let $N$ be the point of $[SD]$ such that $\overrightarrow{SN}=\dfrac{1}{3}\overrightarrow{SD}$. Then:

   $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{SN}-\overrightarrow{SM} \\ &= \dfrac{1}{3}\overrightarrow{SD}-\dfrac{1}{3}\overrightarrow{SA} \\ &= \dfrac{1}{3}\overrightarrow{AD} \end{align*}$$

   So $N$ is on this parallel line. Since $M$ is not on $(SD)$, it is the only point common to the parallel line and $(SD)$. **The fourth vertex of the cross-section is $N$, at one third of $[SD]$ starting from $S$.**

   The sides of the cross-section are $[BC]$ in the base, $[CN]$ in the face $SCD$, $[NM]$ in the face $SAD$ and $[MB]$ in the face $SAB$. Since $\overrightarrow{AD}=\overrightarrow{BC}$, we have $\overrightarrow{MN}=\dfrac{1}{3}\overrightarrow{BC}$. **The cross-section $BCNM$ is a trapezium, and $MN=\dfrac{1}{3}BC$.**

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

4. Let $Q_1$, $Q_2$ and $Q_3$ be the three planes, $a_1$ the intersection of $Q_2$ and $Q_3$, $a_2$ that of $Q_1$ and $Q_3$, $a_3$ that of $Q_1$ and $Q_2$. The lines $a_2$ and $a_3$ are both in $Q_1$: they meet or they are parallel.

   If they meet at a point $O$, this point is in $Q_3$, because it is on $a_2$, and in $Q_2$, because it is on $a_3$. It is therefore on $a_1$: **the three lines are concurrent**.

   If they are parallel, we apply the roof theorem to the planes $Q_2$ and $Q_3$, which intersect along $a_1$: $a_3$ is in $Q_2$, $a_2$ is in $Q_3$, and they are parallel. So $a_1$ is parallel to them: **the three lines are parallel**.

   First case: the three faces of a tetrahedron which share a vertex. Second case: the three lateral faces of a right prism with a triangular base.
