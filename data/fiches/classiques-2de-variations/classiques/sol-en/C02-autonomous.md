The idea is to unfold the box: on a flat drawing, the shortest path is a line segment.

1. The point $M$ is on $[EF]$, so ~x~ is in $[0\,;6]$. The triangle $AEM$ has a right angle at $E$, with ~AE=3~. The triangle $MFG$ has a right angle at $F$, with ~MF=6-x~ and ~FG=BC=4~. By Pythagoras' theorem:

   $$AM=\sqrt{x^2+9} \text{ and } MG=\sqrt{(6-x)^2+16}$$

   **So $f(x)=\sqrt{x^2+9}+\sqrt{(6-x)^2+16}$.** Here is the graph of ~f~.

   ```courbe
   x: 0 ; 7
   y: 9 ; 11
   grille: 1 ; 0.5
   axes: x = x (dm) ; y = f(x) (dm)
   f(x) = sqrt(x^2+9)+sqrt((6-x)^2+16) sur [0 ; 6]   bleu
   taille: moyenne
   description: Graph of f on the interval from 0 to 6. It goes down from about 10.2 to about 9.2, reached between x = 2 and x = 3, then goes back up to about 10.7.
   ```

   We read that ~f~ seems to be decreasing, then increasing, with a minimum between ~2~ and ~3~. This program scans the interval $[0\,;6]$ with a step of ~0.01~.

   ```python
   from math import sqrt

   def f(x):
       am = sqrt(x**2 + 9)
       mg = sqrt((6 - x)**2 + 16)
       return am + mg

   x_min = 0
   m = f(0)
   for k in range(601):
       x = k * 0.01
       if f(x) < m:
           m = f(x)
           x_min = x
   print(x_min, m)
   ```

   **The minimum seems to be about ~9.22~ dm, reached for $x\approx2.57$.** This is not a proof: the program only tried ~601~ values.

2. Laid flat, the two faces form a rectangle of ~6~ dm by ~3+4=7~ dm. One possible path is shown as a grey dashed line, the shortest one is in orange.

   ```figure
   fenetre: -1.6 ; 7.2 ; -0.9 ; 7.9
   taille: moyenne
   description: The faces ABFE and EFGH laid flat, one above the other, attached along the edge EF. They form a rectangle of 6 dm by 7 dm. A grey dashed path goes from A to some point of EF, then to G. The orange segment joins A to G and meets EF at M.
   ---
   polygone(point(0, 0, visible=faux), point(6, 0, visible=faux), point(6, 3, visible=faux), point(0, 3, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
   polygone(point(0, 3, visible=faux), point(6, 3, visible=faux), point(6, 7, visible=faux), point(0, 7, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
   segment(point(0, 0, visible=faux), point(4.6, 3, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
   segment(point(4.6, 3, visible=faux), point(6, 7, visible=faux), couleur="gris", epaisseur=2, trait="tirets")
   segment(point(0, 0, visible=faux), point(6, 7, visible=faux), couleur="orange", epaisseur=2)
   A = point(0, 0, etiquette="bas-gauche")
   B = point(6, 0, etiquette="bas-droite")
   E = point(0, 3, etiquette="gauche")
   F = point(6, 3, etiquette="droite")
   G = point(6, 7, etiquette="haut-droite")
   H = point(0, 7, etiquette="haut-gauche")
   M = point(2.571, 3, etiquette="haut-gauche")
   texte(3, -0.45, "6 dm")
   texte(-0.2, 1.5, "3 dm", ancre="droite")
   texte(-0.2, 5, "4 dm", ancre="droite")
   ```

   Laying the faces flat does not change the lengths $AM$ and $MG$. So the path of the ant is at least as long as the segment joining $A$ to $G$ on the drawing. Let ~d~ be the length of this segment, in dm: it is a diagonal of the rectangle, so ~d^2=6^2+7^2=85~. Therefore $f(x)\geqslant\sqrt{85}$.

   The lengths are equal when $M$ is on this segment. In the triangle $AHG$ of the drawing, $E$ is on $[AH]$, and the lines $(EM)$ and $(HG)$ are parallel. Similar triangles give:

   $$\dfrac{EM}{HG}=\dfrac{AE}{AH} \text{ so } \dfrac{x}{6}=\dfrac{3}{7}$$

   We find $x=\dfrac{18}{7}$, which is indeed in $[0\,;6]$. **The minimum of ~f~ is $\sqrt{85}\approx9.22$ dm, reached for $x=\dfrac{18}{7}\approx2.57$.**

3. Three faces contain $A$: front, left and bottom. Three faces contain $G$: top, right and back. We need two faces that share an edge: this gives six ways across.

   Laid flat, the two faces always form a rectangle. One side is the edge that is crossed, the other is the sum of the two other lengths of the box. The shortest path is the diagonal of this rectangle.

   - Edge crossed of ~6~ dm: front then top across $[EF]$, or bottom then back across $[CD]$. The length is $\sqrt{6^2+7^2}=\sqrt{85}\approx9.22$ dm.
   - Edge crossed of ~4~ dm: left then top across $[EH]$, or bottom then right across $[BC]$. The length is $\sqrt{4^2+9^2}=\sqrt{97}\approx9.85$ dm.
   - Edge crossed of ~3~ dm: front then right across $[BF]$, or left then back across $[DH]$. The length is $\sqrt{3^2+10^2}=\sqrt{109}\approx10.44$ dm.

   Here are two of these flat drawings.

   ```figure
   fenetre: -1.7 ; 11 ; -1.1 ; 10.2
   taille: moyenne
   description: At the top, the faces ABFE and BCGF laid flat, attached along the edge BF: a rectangle of 10 dm by 3 dm. At the bottom, the faces ADHE and EFGH laid flat, attached along the edge EH: a rectangle of 9 dm by 4 dm. In each rectangle, an orange segment joins A to G.
   ---
   polygone(point(0, 6.2, visible=faux), point(6, 6.2, visible=faux), point(6, 9.2, visible=faux), point(0, 9.2, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
   polygone(point(6, 6.2, visible=faux), point(10, 6.2, visible=faux), point(10, 9.2, visible=faux), point(6, 9.2, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
   segment(point(0, 6.2, visible=faux), point(10, 9.2, visible=faux), couleur="orange", epaisseur=2)
   polygone(point(0, 0, visible=faux), point(3, 0, visible=faux), point(3, 4, visible=faux), point(0, 4, visible=faux), couleur="bleu", remplissage="bleu", opacite_fond=0.12, epaisseur=2)
   polygone(point(3, 0, visible=faux), point(9, 0, visible=faux), point(9, 4, visible=faux), point(3, 4, visible=faux), couleur="bleu", remplissage="jaune", opacite_fond=0.2, epaisseur=2)
   segment(point(0, 0, visible=faux), point(9, 4, visible=faux), couleur="orange", epaisseur=2)
   texte(-0.45, 5.8, "A")
   texte(6, 5.6, "B")
   texte(10.45, 5.8, "C")
   texte(10.45, 9.6, "G")
   texte(6, 9.75, "F")
   texte(-0.45, 9.6, "E")
   texte(-0.45, -0.4, "A")
   texte(3, -0.6, "E")
   texte(9.45, -0.4, "F")
   texte(9.45, 4.4, "G")
   texte(3, 4.55, "H")
   texte(-0.45, 4.4, "D")
   texte(3, 5.6, "6 dm")
   texte(8, 5.6, "4 dm")
   texte(-0.95, 7.7, "3 dm")
   texte(1.5, -0.6, "3 dm")
   texte(6, -0.6, "6 dm")
   texte(-0.95, 2, "4 dm")
   ```

   **The length of the shortest path from $A$ to $G$ is $\sqrt{85}\approx9.22$ dm.** It crosses the edge $[EF]$ or the edge $[CD]$.

4. Two faces are unfolded around an edge of length ~a~. We get a rectangle with sides ~a~ and ~b+c~. The square of the length of the shortest path is:

   $$\begin{align*} &a^2+(b+c)^2 \\ &= a^2+b^2+2bc+c^2 \\ &= a^2+b^2+c^2+2bc \end{align*}$$

   Around an edge of length ~b~, we find ~a^2+b^2+c^2+2ac~ in the same way, and around an edge of length ~c~, we find ~a^2+b^2+c^2+2ab~. Only the last term changes. It is the smallest when the two smallest lengths are multiplied.

   **Rule: add the two smallest edges together, and cross an edge of the greatest length.** The shortest path is the diagonal of the rectangle obtained.

   For the cube, the rectangle is ~10~ cm by ~20~ cm. **The length of the shortest path is $\sqrt{10^2+20^2}=\sqrt{500}=10\sqrt{5}\approx22.4$ cm.** It passes through the midpoint of an edge.
