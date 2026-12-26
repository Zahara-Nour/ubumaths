The idea is to check whether the "diagonal" of the rectangle is really a straight line, by comparing gradients.

1.
   a. The area of the square is ~8*8=64~. The area of the rectangle is ~13*5=65~.
   b. A triangle has area $\dfrac{3\times8}{2}=12$. A trapezium has area $\dfrac{(3+5)\times5}{2}=20$. **The total is ~12+12+20+20=64~.**
   c. The area of the pieces is the area of the square. With a total area of ~64~, they cannot cover a rectangle of area ~65~. **There must be a hole somewhere.**

2.
   a. Subtract the coordinates: $\overrightarrow{AB}\begin{pmatrix}5\\2\end{pmatrix}$ and $\overrightarrow{BC}\begin{pmatrix}8\\3\end{pmatrix}$.
   b. The determinant is ~5*3-2*8=-1~. It is not zero: the vectors are not parallel. **The points $A$, $B$ and $C$ are not collinear.** The "diagonal" through $B$ is not a straight line.

3.
   a. The gradient is the difference of the y-coordinates divided by the difference of the x-coordinates.

      - $(AB)$: $\dfrac{2}{5}=0.4$.
      - $(BC)$: $\dfrac{3}{8}=0.375$.
      - $(AC)$: $\dfrac{5}{13}\approx0.385$.

      These gradients are different, but very close.

   b. The lines $(AB)$ and $(AC)$ pass through the origin. Their equations are **$y=\dfrac{2}{5}x$** and **$y=\dfrac{5}{13}x$**.

      For $(BC)$, write $y=\dfrac{3}{8}x+p$. The point $B(5\,;2)$ gives $p=2-\dfrac{15}{8}=\dfrac{1}{8}$. The equation of $(BC)$ is **$y=\dfrac{3}{8}x+\dfrac{1}{8}$**.

   c. For ~x=5~, the point of $(AC)$ has y-coordinate $\dfrac{25}{13}\approx1.92$. But $B$ has y-coordinate ~2~, and $2-\dfrac{25}{13}=\dfrac{1}{13}\approx0.08$.

      **The point $B$ is above $(AC)$, by only $\dfrac{1}{13}$ of a unit.** The eye cannot see such a small gap, and the thick line in the drawing hides it.

4.
   a. For ~x=8~, the point of $(AC)$ has y-coordinate $\dfrac{40}{13}\approx3.08$. But $D$ has y-coordinate ~3~, and $\dfrac{40}{13}-3=\dfrac{1}{13}$. **The point $D$ is below $(AC)$, by $\dfrac{1}{13}$ of a unit.**
   b. We have $\overrightarrow{AB}\begin{pmatrix}5\\2\end{pmatrix}$ and $\overrightarrow{DC}\begin{pmatrix}13-8\\5-3\end{pmatrix}$, that is $\overrightarrow{DC}\begin{pmatrix}5\\2\end{pmatrix}$. So $\overrightarrow{AB}=\overrightarrow{DC}$: **$ABCD$ is a parallelogram.**
   c. The top pieces stop at the line $ABC$, which passes above $(AC)$. The bottom pieces stop at the line $ADC$, which passes below it. **The parallelogram $ABCD$ is the gap left between the two.**

      ```figure
      fenetre: -0.8 ; 13.8 ; -0.8 ; 5.8
      taille: moyenne
      description: The rectangle, with a greatly exaggerated gap between the top pieces and the bottom pieces. The gap is the parallelogram ABCD, left in white. The segment AC is dashed: B is above it, D is below it.
      ---
      polygone(point(0, 0, visible=faux), point(8, 0, visible=faux), point(8, 2.3, visible=faux), couleur="noir", epaisseur=1, remplissage="bleu", opacite_fond=0.35)
      polygone(point(5, 2.7, visible=faux), point(13, 5, visible=faux), point(5, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="orange", opacite_fond=0.35)
      polygone(point(8, 0, visible=faux), point(13, 0, visible=faux), point(13, 5, visible=faux), point(8, 2.3, visible=faux), couleur="noir", epaisseur=1, remplissage="jaune", opacite_fond=0.35)
      polygone(point(0, 0, visible=faux), point(5, 2.7, visible=faux), point(5, 5, visible=faux), point(0, 5, visible=faux), couleur="noir", epaisseur=1, remplissage="vert", opacite_fond=0.35)
      segment(point(0, 0, visible=faux), point(13, 5, visible=faux), couleur="noir", epaisseur=1, trait="tirets")
      A = point(0, 0, etiquette="bas-gauche")
      B = point(5, 2.7, etiquette="haut-gauche")
      C = point(13, 5, etiquette="haut-droite")
      D = point(8, 2.3, etiquette="bas-droite")
      texte(5.5, 0.75, "1")
      texte(7.5, 4.25, "2")
      texte(11, 2, "3")
      texte(2.2, 3, "4")
      ```

      This figure is not to scale: the gap is greatly exaggerated.

      The pieces do not overlap. So the area of the gap is ~65-64=1~. **No, ~64~ is not equal to ~65~: the extra square is this long and very thin gap, of area ~1~.**

5.
   a. The area of the square is ~13*13=169~. The area of the rectangle is ~21*8=168~. **This time, one square is missing.**
   b. We have $\overrightarrow{AB}\begin{pmatrix}8\\3\end{pmatrix}$ and $\overrightarrow{BC}\begin{pmatrix}13\\5\end{pmatrix}$. The determinant is ~8*5-3*13=1~. It is not zero: **$A$, $B$ and $C$ are not collinear.**

      The line $(AC)$ has equation $y=\dfrac{8}{21}x$.

      - For ~x=8~, it passes at height $\dfrac{64}{21}\approx3.05$. **The point $B$, at height ~3~, is below.**
      - For ~x=13~, it passes at height $\dfrac{104}{21}\approx4.95$. **The point $D$, at height ~5~, is above.**

   c. The top pieces now go lower than $(AC)$, and the bottom pieces go higher. **The pieces overlap on the parallelogram $ABCD$.** They cover the whole rectangle, and the common part is counted twice. So its area is ~169-168=1~.

6.
   a. The area of the square is ~c^2~. The area of the rectangle is ~u(c+u)~. **The two areas are equal when ~c^2=u(c+u)~.** For example, for ~c=8~ and ~u=5~, we find ~64~ and ~65~: the equality is false.
   b. The number ~u~ is not zero. Divide both sides by ~u^2~:

      $$\begin{align*} \dfrac{c^2}{u^2} &= \dfrac{u(c+u)}{u^2} \\ \left(\dfrac{c}{u}\right)^2 &= \dfrac{c}{u}+1 \end{align*}$$

      **So the condition can be written ~r^2=r+1~.**

   c. Work out the two sides separately for $r=\dfrac{1+\sqrt{5}}{2}$:

      $$\begin{align*} r^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ r+1 &= \dfrac{1+\sqrt{5}+2}{2} \\ &= \dfrac{3+\sqrt{5}}{2} \end{align*}$$

      We find the same number: **the golden ratio works.** It is about ~1.618~.

      In the two puzzles, ~r~ is $\dfrac{8}{5}=1.6$ and $\dfrac{13}{8}=1.625$. **These values are very close to the golden ratio, but not equal to it: the puzzle is almost honest.** That is why the mistake is so hard to see.
