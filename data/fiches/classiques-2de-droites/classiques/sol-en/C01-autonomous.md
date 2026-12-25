The idea is to check whether the "diagonal" of the rectangle is really a straight line.

1. **The areas.** The square has area ~8*8=64~ and the rectangle ~13*5=65~. A triangle has area $\dfrac{3\times8}{2}=12$ and a trapezium $\dfrac{(3+5)\times5}{2}=20$. The total for the pieces is ~12+12+20+20=64~. So they cannot cover the whole rectangle.

   **The points of the "diagonal".** The origin is the bottom left corner. Let $A(0\,;0)$ and $C(13\,;5)$ be two corners of the rectangle, $B(5\,;2)$ the vertex shared by pieces 2 and 4, and $D(8\,;3)$ the vertex shared by pieces 1 and 3.

   We have $\overrightarrow{AB}\begin{pmatrix}5\\2\end{pmatrix}$ and $\overrightarrow{BC}\begin{pmatrix}8\\3\end{pmatrix}$. Their determinant is ~5*3-2*8=-1~. It is not zero: **$A$, $B$ and $C$ are not collinear.**

   **The position of $B$ and $D$.** The line $(AC)$ has equation $y=\dfrac{5}{13}x$.

   - For ~x=5~, it passes at height $\dfrac{25}{13}$. But $2-\dfrac{25}{13}=\dfrac{1}{13}$: $B$ is above $(AC)$, by $\dfrac{1}{13}$ of a unit.
   - For ~x=8~, it passes at height $\dfrac{40}{13}$. But $\dfrac{40}{13}-3=\dfrac{1}{13}$: $D$ is below $(AC)$, by $\dfrac{1}{13}$ of a unit.

   **The gap.** The top pieces stop at the line $ABC$, the bottom ones at the line $ADC$. A gap is left between them, the quadrilateral $ABCD$.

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

   The vector $\overrightarrow{DC}$ has coordinates $\begin{pmatrix}13-8\\5-3\end{pmatrix}$, that is $\begin{pmatrix}5\\2\end{pmatrix}$. So $\overrightarrow{AB}=\overrightarrow{DC}$: the gap is a parallelogram. The pieces do not overlap, so the area of the gap is ~65-64=1~.

   **The extra square is a gap in the shape of a parallelogram, of area ~1~, too thin to be seen.**

2. The square has area ~13*13=169~ and the rectangle ~21*8=168~: this time, one square is missing.

   With the same axes, the points are $A(0\,;0)$, $B(8\,;3)$, $C(21\,;8)$ and $D(13\,;5)$. We have $\overrightarrow{AB}\begin{pmatrix}8\\3\end{pmatrix}$ and $\overrightarrow{BC}\begin{pmatrix}13\\5\end{pmatrix}$. Their determinant is ~8*5-3*13=1~: the points $A$, $B$ and $C$ are still not collinear.

   The line $(AC)$ has equation $y=\dfrac{8}{21}x$.

   - For ~x=8~, it passes at height $\dfrac{64}{21}\approx3.05$: the point $B$, at height ~3~, is below.
   - For ~x=13~, it passes at height $\dfrac{104}{21}\approx4.95$: the point $D$, at height ~5~, is above.

   The top pieces go lower than $(AC)$, and the bottom pieces go higher. They cover the whole rectangle, but one part is covered twice. **The pieces overlap on the quadrilateral $ABCD$, of area ~169-168=1~.** It is again a parallelogram, because $\overrightarrow{AB}$ and $\overrightarrow{DC}$ have the same coordinates $\begin{pmatrix}8\\3\end{pmatrix}$.

3.
   a. The area of the square is ~c^2~ and the area of the rectangle is ~u(c+u)~. They are equal when ~c^2=u(c+u)~. The number ~u~ is not zero. Divide both sides by ~u^2~:

      $$\begin{align*} \dfrac{c^2}{u^2} &= \dfrac{u(c+u)}{u^2} \\ \left(\dfrac{c}{u}\right)^2 &= \dfrac{c}{u}+1 \end{align*}$$

      **The two areas are equal when ~r^2=r+1~.**

   b. Work out the two sides separately for $r=\dfrac{1+\sqrt{5}}{2}$:

      $$\begin{align*} r^2 &= \dfrac{1+2\sqrt{5}+5}{4} \\ &= \dfrac{3+\sqrt{5}}{2} \\ r+1 &= \dfrac{1+\sqrt{5}+2}{2} \\ &= \dfrac{3+\sqrt{5}}{2} \end{align*}$$

      We find the same number: **the golden ratio works.** It is about ~1.618~.

      In the two puzzles, ~r~ is $\dfrac{8}{5}=1.6$ and $\dfrac{13}{8}=1.625$. **These values are very close to the golden ratio: the two areas are almost equal, and the "diagonal" is almost straight.** The eye does not see the difference.
