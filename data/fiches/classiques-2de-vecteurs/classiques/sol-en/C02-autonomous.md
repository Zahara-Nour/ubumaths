The idea is to write all the vectors using $\overrightarrow{AB}$ and $\overrightarrow{AC}$, which are not collinear.

1. Suppose that ~p~ is not zero. We can divide by ~p~: $\vec{u}=\dfrac{q}{p}\,\vec{v}$. The vectors $\vec{u}$ and $\vec{v}$ would be collinear, which is false. **So ~p=0~.**

   What is left is $q\,\vec{v}=\vec{0}$. The vector $\vec{v}$ is not zero, because the zero vector is collinear with every other vector. **So ~q=0~.**

2.
   a. We write $\overrightarrow{MN}$ and $k\overrightarrow{BC}$ by going through $A$:

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM}=y\overrightarrow{AC}-x\overrightarrow{AB} \\ k\overrightarrow{BC} &= k\overrightarrow{AC}-k\overrightarrow{AB} \end{align*}$$

      These vectors are equal, so $(y-k)\overrightarrow{AC}=(x-k)\overrightarrow{AB}$. The triangle is not flat: $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are not collinear. From the tool, ~y-k=0~ and ~x-k=0~. **So ~x=y=k~.**

      Then $\overrightarrow{AM}=x\overrightarrow{AB}$, $\overrightarrow{AN}=x\overrightarrow{AC}$ and $\overrightarrow{MN}=x\overrightarrow{BC}$. For the lengths, $AM=|x|\,AB$, $AN=|x|\,AC$ and $MN=|x|\,BC$. **All three ratios are equal to $|x|$: this is Thales' theorem.**

   b. If ~x=y~, then:

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM} \\ &= x\overrightarrow{AC}-x\overrightarrow{AB} \\ &= x\overrightarrow{BC} \end{align*}$$

      The vectors $\overrightarrow{MN}$ and $\overrightarrow{BC}$ are collinear. **So $(MN)$ is parallel to $(BC)$.**

3. The equality $AM=\dfrac{1}{2}AB$ gives $|x|=\dfrac{1}{2}$, so $x=\dfrac{1}{2}$ or $x=-\dfrac{1}{2}$. The same goes for ~y~.

   - If ~x~ and ~y~ have the same sign, then ~x=y~. From question 2) b), the lines are parallel. For $x=\dfrac{1}{2}$, the triangles are nested. For $x=-\dfrac{1}{2}$, the point $A$ is between $M$ and $B$: this is the "butterfly".
   - If ~x~ and ~y~ have opposite signs, then ~x~ and ~y~ are different. From question 2) a), the lines cannot be parallel, because we would have ~x=y~.

   **No, they are not necessarily parallel.** Here is the case $x=\dfrac{1}{2}$ and $y=-\dfrac{1}{2}$.

   ```figure
   fenetre: -1 ; 9 ; -1 ; 7
   taille: moyenne
   description: The triangle ABC, in blue. M is the midpoint of AB. N is on the line AC, on the other side of A. The line MN, in orange, is not parallel to BC.
   ---
   polygone(point(3, 4, visible=faux), point(0, 0, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
   segment(point(3, 4, visible=faux), point(0.5, 6, visible=faux), couleur="bleu", epaisseur=2)
   segment(point(1.5, 2, visible=faux), point(0.5, 6, visible=faux), couleur="orange", epaisseur=2)
   A = point(3, 4, couleur="noir", etiquette="haut-droite")
   B = point(0, 0, couleur="noir", etiquette="bas-gauche")
   C = point(8, 0, couleur="noir", etiquette="bas-droite")
   M = point(1.5, 2, couleur="orange", etiquette="droite")
   N = point(0.5, 6, couleur="orange", etiquette="haut-gauche")
   ```

   This is why the converse learnt in lower secondary school requires the points to be "in the same order": ~x~ and ~y~ must have the same sign.

4. **Construction.** We draw a ray starting at $A$ that does not pass through $B$. With a pair of compasses, we mark off the same length on it five times, starting from $A$. Let $E$ be the first point and $H$ the fifth. We draw $(HB)$, then the parallel to it through $E$, with the ruler and the set square. **It meets $[AB]$ at $R$.**

   ```figure
   fenetre: -1 ; 11 ; -1 ; 6.2
   taille: moyenne
   description: The segment AB, in blue, and a ray starting at A that carries five evenly spaced points; the first one is E, the fifth one is H. The line HB is orange. The parallel to it through E, dashed, meets AB at R.
   ---
   segment(point(0, 0, visible=faux), point(8.05, 5.75, visible=faux), couleur="gris")
   segment(point(0, 0, visible=faux), point(10, 0, visible=faux), couleur="bleu", epaisseur=3)
   segment(point(7, 5, visible=faux), point(10, 0, visible=faux), couleur="orange", epaisseur=2)
   segment(point(1.4, 1, visible=faux), point(2, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
   A = point(0, 0, couleur="noir", etiquette="bas-gauche")
   B = point(10, 0, couleur="noir", etiquette="bas-droite")
   E = point(1.4, 1, couleur="noir", etiquette="haut-gauche")
   point(2.8, 2, couleur="noir")
   point(4.2, 3, couleur="noir")
   point(5.6, 4, couleur="noir")
   H = point(7, 5, couleur="noir", etiquette="haut-gauche")
   R = point(2, 0, couleur="orange", etiquette="bas")
   ```

   **Justification.** By construction, $\overrightarrow{AH}=5\overrightarrow{AE}$, so $\overrightarrow{AE}=\dfrac{1}{5}\overrightarrow{AH}$. We apply question 2) a) to the triangle $ABH$: $R$ is on $(AB)$, $E$ is on $(AH)$, and $(RE)$ is parallel to $(BH)$. The two numbers are equal. **So $\overrightarrow{AR}=\dfrac{1}{5}\overrightarrow{AB}$.**

   If we then mark off the length $AR$ along $[AB]$ with the compasses, we divide the segment into five equal parts.
