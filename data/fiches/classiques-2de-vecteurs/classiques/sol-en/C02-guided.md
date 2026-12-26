The idea is to write all the vectors using $\overrightarrow{AB}$ and $\overrightarrow{AC}$, which are not collinear.

1.
   a. Since $\overrightarrow{MA}=-\overrightarrow{AM}$, we have:

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{MA}+\overrightarrow{AN} \\ &= -\dfrac{2}{3}\overrightarrow{AB}+\dfrac{2}{3}\overrightarrow{AC} \\ &= \dfrac{2}{3}\left(\overrightarrow{BA}+\overrightarrow{AC}\right) \\ &= \dfrac{2}{3}\overrightarrow{BC} \end{align*}$$

   b. The vectors $\overrightarrow{MN}$ and $\overrightarrow{BC}$ are collinear: **$(MN)$ and $(BC)$ are parallel**. Taking the lengths in the three vector equalities, **$\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}=\dfrac{2}{3}$**.

2.
   a. If ~p~ is not zero, we can divide by ~p~: $\vec{u}=\dfrac{q}{p}\,\vec{v}$. So the vectors $\vec{u}$ and $\vec{v}$ would be collinear. **This is impossible**, because we supposed the opposite.
   b. We have ~p=0~, so $q\,\vec{v}=\vec{0}$. The vector $\vec{v}$ is not zero, because the zero vector is collinear with every other vector. **So ~q=0~.**
   c. From the tool, ~a-3=0~ and ~b+1=0~. **We find ~a=3~ and ~b=-1~.**

3.
   a. The lines $(MN)$ and $(BC)$ are parallel, so $\overrightarrow{MN}$ and $\overrightarrow{BC}$ are collinear. Since $\overrightarrow{BC}$ is not zero, **there is a number ~k~ such that $\overrightarrow{MN}=k\overrightarrow{BC}$**. We write each side by going through $A$:

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM}=y\overrightarrow{AC}-x\overrightarrow{AB} \\ k\overrightarrow{BC} &= k\left(\overrightarrow{AC}-\overrightarrow{AB}\right) \\ &= k\overrightarrow{AC}-k\overrightarrow{AB} \end{align*}$$

      **So $y\overrightarrow{AC}-x\overrightarrow{AB}=k\overrightarrow{AC}-k\overrightarrow{AB}$.**

   b. We put $\overrightarrow{AC}$ on one side and $\overrightarrow{AB}$ on the other: **$(y-k)\overrightarrow{AC}=(x-k)\overrightarrow{AB}$**. The triangle is not flat, so $\overrightarrow{AB}$ and $\overrightarrow{AC}$ are not collinear. From the tool, ~y-k=0~ and ~x-k=0~. **So ~x=y=k~.**

   c. We have $\overrightarrow{AM}=x\overrightarrow{AB}$, $\overrightarrow{AN}=x\overrightarrow{AC}$ and $\overrightarrow{MN}=x\overrightarrow{BC}$. For the lengths, $AM=|x|\,AB$, $AN=|x|\,AC$ and $MN=|x|\,BC$. All three ratios are equal to $|x|$: **$\dfrac{AM}{AB}=\dfrac{AN}{AC}=\dfrac{MN}{BC}$. This is Thales' theorem.**

4.
   a. We do the calculation of question 1) again with ~x~:

      $$\begin{align*} \overrightarrow{MN} &= \overrightarrow{AN}-\overrightarrow{AM} \\ &= x\overrightarrow{AC}-x\overrightarrow{AB} \\ &= x\overrightarrow{BC} \end{align*}$$

      The vectors $\overrightarrow{MN}$ and $\overrightarrow{BC}$ are collinear. **If ~x=y~, then $(MN)$ is parallel to $(BC)$: this is the converse.**

   b. Here, $\overrightarrow{AM}=-\dfrac{1}{2}\overrightarrow{AB}$ and $\overrightarrow{MN}=-\dfrac{1}{2}\overrightarrow{BC}$. **The point $A$ is between $M$ and $B$.** The two triangles form a "butterfly".

      ```figure
      fenetre: -1 ; 9 ; -1 ; 7
      taille: moyenne
      description: The butterfly: the lines BM and CN meet at A. The point A is between B and M, and between C and N. The segments BC and MN are parallel, and MN is half as long.
      ---
      polygone(point(3, 4, visible=faux), point(0, 0, visible=faux), point(8, 0, visible=faux), couleur="bleu", epaisseur=2, opacite_fond=0)
      segment(point(3, 4, visible=faux), point(4.5, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(3, 4, visible=faux), point(0.5, 6, visible=faux), couleur="bleu", epaisseur=2)
      segment(point(4.5, 6, visible=faux), point(0.5, 6, visible=faux), couleur="orange", epaisseur=2)
      A = point(3, 4, couleur="noir", etiquette="droite")
      B = point(0, 0, couleur="noir", etiquette="bas-gauche")
      C = point(8, 0, couleur="noir", etiquette="bas-droite")
      M = point(4.5, 6, couleur="orange", etiquette="haut-droite")
      N = point(0.5, 6, couleur="orange", etiquette="haut-gauche")
      ```

      **If ~x~ is positive, $M$ and $B$ are on the same side of $A$: the triangles are nested. If ~x~ is negative, $A$ is between $M$ and $B$: this is the butterfly.**

5.
   a. We have $\overrightarrow{AM}=\dfrac{1}{2}\overrightarrow{AB}$ and $\overrightarrow{AN}=-\dfrac{1}{2}\overrightarrow{AC}$. For the lengths, $AM=\dfrac{1}{2}AB$ and $AN=\dfrac{1}{2}AC$. **Both ratios are equal to $\dfrac{1}{2}$.**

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

      **In the figure, $(MN)$ and $(BC)$ do not seem to be parallel.**

   b. We have $\overrightarrow{MN}=\overrightarrow{AN}-\overrightarrow{AM}=-\dfrac{1}{2}\overrightarrow{AC}-\dfrac{1}{2}\overrightarrow{AB}$. The equality $\overrightarrow{MN}=k\overrightarrow{BC}$ becomes:

      $$-\dfrac{1}{2}\overrightarrow{AC}-\dfrac{1}{2}\overrightarrow{AB}=k\overrightarrow{AC}-k\overrightarrow{AB}$$

      So $\left(-\dfrac{1}{2}-k\right)\overrightarrow{AC}=\left(\dfrac{1}{2}-k\right)\overrightarrow{AB}$. From the tool, we would have both $k=-\dfrac{1}{2}$ and $k=\dfrac{1}{2}$: this is impossible. **The lines $(MN)$ and $(BC)$ are not parallel.** Equal ratios of lengths are not enough.

   c. The equality of the ratios of lengths only says that $|x|=|y|$. "In the same order" says that $M$ and $N$ are both on the same side of $A$ as $B$ and $C$, or both on the other side. **The condition becomes: ~x~ and ~y~ have the same sign.** Then ~x=y~, and the converse applies.

6.
   a. Here is the construction.

      ```figure
      fenetre: -1 ; 10 ; -1 ; 6
      taille: moyenne
      description: The segment AB, in blue, and a ray starting at A that carries E, F and G, evenly spaced. The line GB is orange. The parallels to it through E and F, dashed, meet AB at R and T.
      ---
      segment(point(0, 0, visible=faux), point(6.9, 5.175, visible=faux), couleur="gris")
      segment(point(0, 0, visible=faux), point(9, 0, visible=faux), couleur="bleu", epaisseur=3)
      segment(point(6, 4.5, visible=faux), point(9, 0, visible=faux), couleur="orange", epaisseur=2)
      segment(point(2, 1.5, visible=faux), point(3, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      segment(point(4, 3, visible=faux), point(6, 0, visible=faux), couleur="orange", trait="tirets", epaisseur=2)
      A = point(0, 0, couleur="noir", etiquette="bas-gauche")
      B = point(9, 0, couleur="noir", etiquette="bas-droite")
      E = point(2, 1.5, couleur="noir", etiquette="haut-gauche")
      F = point(4, 3, couleur="noir", etiquette="haut-gauche")
      G = point(6, 4.5, couleur="noir", etiquette="haut-gauche")
      R = point(3, 0, couleur="orange", etiquette="bas")
      T = point(6, 0, couleur="orange", etiquette="bas")
      ```

   b. We have $\overrightarrow{AG}=3\overrightarrow{AE}$, so $\overrightarrow{AE}=\dfrac{1}{3}\overrightarrow{AG}$. In the same way, $\overrightarrow{AF}=\dfrac{2}{3}\overrightarrow{AG}$.

      We apply question 3) to the triangle $ABG$: $R$ is on $(AB)$, $E$ is on $(AG)$, and $(RE)$ is parallel to $(BG)$. The two numbers are equal, so **$\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$**. In the same way, with $T$ and $F$, **$\overrightarrow{AT}=\dfrac{2}{3}\overrightarrow{AB}$**.

      So $\overrightarrow{RT}=\overrightarrow{AT}-\overrightarrow{AR}=\dfrac{1}{3}\overrightarrow{AB}$ and $\overrightarrow{TB}=\overrightarrow{AB}-\overrightarrow{AT}=\dfrac{1}{3}\overrightarrow{AB}$. **The points $R$ and $T$ divide $[AB]$ into three equal parts.**
